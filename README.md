# A Million for Freedom

Juego para aprender finanzas de cero a experto, por Erik Leon. Tres módulos al estilo Duolingo: **Fundamentos**, **Trading** y **Certificación EFA**.

Se juega en la web (GitHub Pages) y se puede instalar en el móvil como app (PWA): en Android, Chrome → «Instalar app»; en iPhone, Safari → Compartir → «Añadir a pantalla de inicio».

## Estructura
- `index.html`: el juego (página única, sin dependencias salvo Google Fonts).
- `manifest.webmanifest`, `sw.js`, `icons/`: lo necesario para instalarlo y usarlo sin conexión.
- `fuentes/`: los scripts que generan el juego.

## Regenerar el juego
En `fuentes/`: `python3 patch.py && python3 build3.py`. Genera `fuentes/index.html`; después hay que añadirle las líneas de PWA (manifest, iconos y registro de `sw.js`) y copiarlo a la raíz.

Aviso: juego educativo. No es asesoramiento financiero.
