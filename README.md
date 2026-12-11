# Clubhouse Hot Yoga · sitio web

Sitio estático bilingüe (español / inglés) de **Clubhouse Hot Yoga**, estudio de hot yoga 26+2 y yin yoga dentro de Flores Surf Camp, Playa Encuentro, Cabarete (República Dominicana). La instructora es Candace.

- Español en `/`, inglés en `/en/` (con `hreflang`, `canonical` y `x-default` en inglés).
- Diseño basado en el template **Villa Marea** (`templates/seaside-hotel`): apertura en forma de arco, títulos grandes en serif con palabra manuscrita, escenas que se quedan fijas al bajar y carruseles de fotos. Los colores son los de la marca Clubhouse, no los del template.
- HTML + CSS + JavaScript propio, sin frameworks ni dependencias externas. El JavaScript solo anima: sin él la página se lee completa, y con "reducir movimiento" activado no hay animaciones.
- Llamada a la acción principal: reservar por WhatsApp.
- Dominio elegido: **clubhousehotyoga.com** (todavía **no está comprado**, ver pendientes).

![Vista previa en móvil](marca/preview-movil.jpg)

## Estructura

```
sitio/      Lo que se publica. Todo el contenido de esta carpeta va a la raíz del hosting.
  index.html, en/index.html, 404.html
  img/      Fotos en WebP (800 px y 1600 px) + imagen OG + capas del logo
  fonts/    Instrument Serif, Archivo y Pinyon Script autoalojadas (woff2)
  js/       clubhouse.js (generado: une los scripts de fuente/js/)
  robots.txt, sitemap.xml, llms.txt, favicons
fuente/     Generador. No se sube al hosting.
  build.py  Textos ES/EN, datos del negocio (CONFIG), fotos por sección (PHOTOS), schema JSON-LD, FAQ
  styles.css  Estilos (build.py los incrusta en cada página)
  js/       Animaciones del template: apertura, revelado de textos, escenas con scroll, carruseles
  img.py    Script que se usó para convertir las fotos originales a WebP (referencia)
marca/
  logo/       Logo final en SVG y PNG sin fondo, versión para fondo oscuro, icono, favicons y capas (espiral + figura)
  fotos-extra/  Foto retocada que no se usa en el sitio (postura silla, grupo)
PENDIENTES.md  Datos que faltan del negocio y lo que ya está incluido
```

## Ver el sitio en local

```bash
cd sitio
python3 -m http.server 8000
```

En Windows usa `python` (o `py`) en lugar de `python3`: ahí `python3` abre la Microsoft Store.

Abre http://localhost:8000 (español) y http://localhost:8000/en/ (inglés). Si abres `index.html` con doble clic no verás fotos, porque las rutas empiezan con `/`, igual que en el hosting real.

## Editar y regenerar

**No edites el HTML a mano**: se sobrescribe. Todo se cambia en `fuente/build.py`:

- Bloque `CONFIG` arriba del archivo: marca, dominio (`site`), WhatsApp, teléfono, email, dirección, enlace de Maps y `sameAs` (redes sociales).
- Diccionario `T`: todos los textos en español (`"es"`) e inglés (`"en"`), clases, precios, horarios y preguntas frecuentes.
- Diccionario `PHOTOS`: qué foto va en cada sección (portada, arco, beneficios, pasos, estudio, llamada final).
- `fuente/styles.css`: colores y estilos.
- `fuente/js/`: animaciones. `build.py` los une en `sitio/js/clubhouse.js` (con `?v=` para que el navegador no use una versión vieja).

Después de editar, desde la raíz del repo:

```bash
python3 fuente/build.py sitio
```

Regenera `index.html`, `en/index.html`, `404.html`, `js/clubhouse.js`, `sitemap.xml`, `robots.txt`, `llms.txt` y `favicon.svg`. Solo necesita Python 3 (sin librerías). Escribe siempre en UTF-8, así que también funciona en Windows sin romper las tildes. Si se cambia el dominio, basta con cambiar `CONFIG["site"]` y regenerar: canonical, hreflang, sitemap y schema se actualizan solos.

Para fotos nuevas: conviértelas a WebP en dos anchos (800 y 1600 px, o 1280 si es más pequeña), ponlas en `sitio/img/` con nombre descriptivo (`hot-yoga-cabarete-....webp`) y regístralas en el diccionario `IMG` de `build.py`.

## Publicar

Es un sitio estático, así que sirve cualquier hosting estático. Opciones sencillas y gratuitas:

- **Cloudflare Pages** o **Netlify**: conectar este repo, sin comando de build, directorio de salida `sitio`. Luego añadir el dominio personalizado.
- **GitHub Pages** (ya configurado): `.github/workflows/pages.yml` publica `sitio/` en cada push a `main`, en https://fraimy95.github.io/clubhouse-hot-yoga-web/ (vista previa; el workflow añade el prefijo `/clubhouse-hot-yoga-web` a las rutas). Para usar el dominio propio: crear `sitio/CNAME` con `clubhousehotyoga.com`, configurar el dominio en Settings > Pages y apuntar el DNS a GitHub; con `CNAME` el workflow deja las rutas como están.

Al publicar en el dominio definitivo:

1. Comprar `clubhousehotyoga.com` y apuntar el DNS al hosting (HTTPS activado).
2. Renovar `floreshotyogaencuentro.com` (vence el **30 de diciembre de 2026**) y redirigirlo con **301** a `https://clubhousehotyoga.com`, para no perder el posicionamiento del sitio viejo.
3. Dar de alta el sitio en Google Search Console y enviar `https://clubhousehotyoga.com/sitemap.xml`.
4. Crear o actualizar el perfil de Google Business con el mismo nombre, dirección y WhatsApp que el sitio, y añadir ese enlace a `CONFIG["sameAs"]`.

## Decisiones de marca

- **Nombre**: "Clubhouse Hot Yoga" (una palabra, como en el logo). Candace aparece como instructora.
- **Logo**: el logo original Clubhouse pulido, figura de árbol marrón sobre espiral rosa, texto "CLUBHOUSE / HOT YOGA / ENCUENTRO". Archivos en `marca/logo/`. Se usa en dos capas, igual que en la versión anterior: espiral vectorial (`img/logo-clubhouse-espiral.svg`, gira con el scroll y respeta "reducir movimiento") y figura quieta (`img/logo-clubhouse-figura-*.png`). Aparece arriba a la izquierda, dentro del sello del template (el texto "Clubhouse · Hot Yoga" gira alrededor), y otra vez en el footer. El logo de arriba va fuera del `<nav>` porque el nav usa `mix-blend-mode: difference`, que le invertiría los colores.
- **Paleta** (variables CSS en `styles.css`). Toma el papel de los colores del template Villa Marea:

  | Uso | Variable | Color | En el template |
  |---|---|---|---|
  | Fondo crema | `--bg` / `--cream` | `#f7efe6` | crema |
  | Texto | `--fg` | `#2b1710` | azul marino |
  | Texto secundario (5.9:1 sobre rosa) | `--muted` | `#5f4237` | gris azulado |
  | Paneles claros: arco, clases, instructora | `--rose` | `#efc9c3` | celeste |
  | Marrón profundo: portada, retiro, footer | `--plum` | `#3f1609` | ciruela |
  | Palabras manuscritas sobre fondo claro | `--accent` | `#a63d4f` | (no existe) |

  El botón flotante de WhatsApp se queda en el verde de WhatsApp.
- **Tipografía** (la del template): Instrument Serif (títulos), Archivo (texto) y Pinyon Script (palabras manuscritas como "Encuentro"), autoalojadas en `sitio/fonts/` (licencia SIL Open Font License). No se cargan fuentes de Google.
- **Animaciones**: la apertura se ve una vez por visita (no al cambiar de idioma ni al entrar por un `#enlace`). Ninguna se ve con "reducir movimiento".
- **Textos**: reescritos desde cero (no copiados del sitio viejo), pensados para surfistas, kiters y viajeros.
- **SEO / GEO**: schema JSON-LD `ExerciseGym` (dirección, servicios, oferta RD$600, reservar por WhatsApp) + `WebPage` + `FAQPage`; 9 preguntas frecuentes por idioma; `llms.txt` para buscadores con IA; imágenes con `alt` descriptivo y carga diferida.

## Datos ya confirmados por Candace (9 dic 2026)

- Horario: lunes a jueves 5:15 pm, viernes 9:00 am (habrá más horarios).
- Reserva obligatoria por WhatsApp; si nadie se inscribe, la clase se cancela.
- Precio: RD$600 por clase.

## Pendientes

Lo que falta aparece marcado en gris dentro de la página. Lista completa en [PENDIENTES.md](PENDIENTES.md):

1. Comprar clubhousehotyoga.com, elegir hosting, renovar floreshotyogaencuentro.com y redirigirlo con 301.
2. ¿Sigue el yin/restaurativo? ¿En qué horario?
3. Duración de la clase.
4. Paquetes o mensualidad.
5. Instructora: apellido, certificaciones, años de experiencia, foto.
6. Fechas y precio del próximo retiro (el de marzo 2026 ya pasó).
7. 3 a 5 reseñas reales.
8. Instagram, Facebook y enlace de Google Maps (van en `CONFIG["sameAs"]`).
9. Confirmar que el WhatsApp es +1 760 421 4373 y si hay número dominicano.
10. Permiso de los alumnos que salen en las fotos.
