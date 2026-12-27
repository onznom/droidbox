/*
 * coi-serviceworker.js (minimal COOP/COEP helper for GitHub Pages)
 * Enables window.crossOriginIsolated / SharedArrayBuffer for future
 * multi-threaded WASM engines (e.g., v86, QEMU-wasm).
 *
 * To activate, add the following line inside <head> of index.html:
 * <script src="coi-serviceworker.js"></script>
 */
if (typeof window === 'undefined') {
  self.addEventListener('install', () => self.skipWaiting());
  self.addEventListener('activate', (event) => event.waitUntil(self.clients.claim()));
  self.addEventListener('fetch', (event) => {
    const req = event.request;
    if (req.cache === 'only-if-cached' && req.mode !== 'same-origin') return;
    event.respondWith(
      fetch(req)
        .then((response) => {
          if (response.status === 0) return response;
          const headers = new Headers(response.headers);
          headers.set('Cross-Origin-Embedder-Policy', 'require-corp');
          headers.set('Cross-Origin-Opener-Policy', 'same-origin');
          return new Response(response.body, {
            status: response.status,
            statusText: response.statusText,
            headers,
          });
        })
        .catch((err) => {
          console.error(err);
          throw err;
        })
    );
  });
} else {
  (() => {
    const reloadedKey = 'coi_reloaded';
    if (window.crossOriginIsolated !== false) return;
    if (!window.isSecureContext || !('serviceWorker' in navigator)) return;
    const scriptUrl = document.currentScript ? document.currentScript.src : 'coi-serviceworker.js';
    navigator.serviceWorker.register(scriptUrl).then((reg) => {
      reg.addEventListener('updatefound', () => {
        const w = reg.installing;
        if (w) {
          w.addEventListener('statechange', () => {
            if (w.state === 'activated' && !sessionStorage.getItem(reloadedKey)) {
              sessionStorage.setItem(reloadedKey, '1');
              window.location.reload();
            }
          });
        }
      });
      if (reg.active && !navigator.serviceWorker.controller && !sessionStorage.getItem(reloadedKey)) {
        sessionStorage.setItem(reloadedKey, '1');
        window.location.reload();
      }
    }).catch(() => {});
  })();
}
