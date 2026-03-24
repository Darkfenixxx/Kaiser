import cv2
import sys
import json
import time
import django
import os
from datetime import datetime

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.conf import settings
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from api.models import Detection, Alert

# Importar ultralytics del Python global
sys.path.insert(0, r'C:\Users\eg121\AppData\Local\Programs\Python\Python310\Lib\site-packages')
from ultralytics import YOLO

# ── Configuración ─────────────────────────────────────────────────────────────
MODEL_PATH = settings.MODEL_PATH
EPP_CLASSES = settings.EPP_CLASSES
CONFIDENCE_THRESHOLD = 0.5

# EPP mínimo requerido para considerar cumplimiento
REQUIRED_EPP = [
    'Safety helmet',
    'Safety vest',
    'safety boots',
]

# ── Risk Score ────────────────────────────────────────────────────────────────
def calculate_risk_score(detected: list, missing: list) -> tuple:
    if not missing:
        return 0.0, 'low'
    ratio = len(missing) / len(REQUIRED_EPP)
    if ratio <= 0.33:
        return round(ratio * 100, 1), 'low'
    elif ratio <= 0.66:
        return round(ratio * 100, 1), 'medium'
    else:
        return round(ratio * 100, 1), 'critical'

# ── Guardar snapshot ──────────────────────────────────────────────────────────
def save_snapshot(frame, detection_id: int) -> str:
    media_dir = os.path.join(settings.MEDIA_ROOT, 'snapshots')
    os.makedirs(media_dir, exist_ok=True)
    filename = f"snapshot_{detection_id}_{int(time.time())}.jpg"
    path = os.path.join(media_dir, filename)
    cv2.imwrite(path, frame)
    return path

# ── Main ──────────────────────────────────────────────────────────────────────
def run_inference():
    print("Cargando modelo YOLOv8...")
    model = YOLO(MODEL_PATH)
    channel_layer = get_channel_layer()

    print("Abriendo cámara...")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: No se pudo abrir la cámara")
        return

    print("Inferencia iniciada. Presiona Q para salir.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error leyendo frame")
            break

        # Inferencia
        results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        detections = results[0]

        detected_classes = []
        boxes_data = []

        for box in detections.boxes:
            class_id = int(box.cls[0])
            class_name = EPP_CLASSES.get(class_id, 'unknown')
            confidence = float(box.conf[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            detected_classes.append(class_name)
            boxes_data.append({
                'class_id': class_id,
                'class_name': class_name,
                'confidence': round(confidence, 2),
                'bbox': [x1, y1, x2, y2]
            })

        # EPP faltante
        missing_classes = [epp for epp in REQUIRED_EPP if epp not in detected_classes]
        risk_score, alert_level = calculate_risk_score(detected_classes, missing_classes)
        is_alert = alert_level in ['medium', 'critical']

        # Guardar en base de datos
        detection = Detection.objects.create(
            detected_classes=detected_classes,
            missing_classes=missing_classes,
            risk_score=risk_score,
            is_alert=is_alert,
            alert_level=alert_level,
        )

        # Snapshot si es alerta crítica
        snapshot_path = None
        if alert_level == 'critical':
            snapshot_path = save_snapshot(frame, detection.id)
            detection.snapshot_path = snapshot_path
            detection.save()

            # Crear alerta
            Alert.objects.create(
                detection=detection,
                message=f"EPP faltante: {', '.join(missing_classes)}",
                level=alert_level,
                snapshot_path=snapshot_path
            )

        # Enviar por WebSocket
        payload = {
            'detection_id': detection.id,
            'boxes': boxes_data,
            'detected': detected_classes,
            'missing': missing_classes,
            'risk_score': risk_score,
            'alert_level': alert_level,
            'is_alert': is_alert,
            'timestamp': datetime.now().isoformat(),
        }

        async_to_sync(channel_layer.group_send)(
            'detections',
            {
                'type': 'send_detection',
                'data': payload
            }
        )

        # Dibujar bboxes en frame local (opcional para debug)
        for box in boxes_data:
            x1, y1, x2, y2 = box['bbox']
            color = (0, 255, 0) if not is_alert else (0, 0, 255)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, f"{box['class_name']} {box['confidence']}",
                       (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        cv2.imshow('SafeWatch - Inferencia', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Inferencia detenida.")

if __name__ == '__main__':
    run_inference()