import json
from channels.generic.websocket import AsyncWebsocketConsumer

class DetectionConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add('detections', self.channel_name)
        await self.accept()
        print('Cliente WebSocket conectado')

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard('detections', self.channel_name)
        print('Cliente WebSocket desconectado')

    async def receive(self, text_data):
        pass

    async def send_detection(self, event):
        await self.send(text_data=json.dumps(event['data']))