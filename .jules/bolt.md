## 2024-03-30 - Code Splitting React Routes
**Learning:** The Vite setup initially bundled all route components into a single chunk. By using React `lazy` and `Suspense`, we can split these routes into separate chunks, dramatically reducing the initial bundle load time.
**Action:** Always consider route-based code splitting using `React.lazy` for any new top-level routes added to the application to maintain a small initial JS payload.
