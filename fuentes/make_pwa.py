# Copia index.html a la raíz del repositorio con las líneas de PWA (manifest, iconos y service worker)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
head = '<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#ffd23f"><link rel="apple-touch-icon" href="icons/icon-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="1M Freedom">\n'
s = s.replace('<link rel="preconnect"', head + '<link rel="preconnect"', 1)
s = s.replace('</body>', '<script>if("serviceWorker" in navigator&&location.protocol==="https:")navigator.serviceWorker.register("sw.js").catch(()=>{})</script>\n</body>', 1)
open(dst, "w", encoding="utf-8").write(s)
