# Clubhouse Hot Yoga · sitio web

Sitio estático bilingüe (español / inglés) de **Clubhouse Hot Yoga**, estudio de hot yoga 26+2 y yin yoga dentro de Flores Surf Camp, Playa Encuentro, Cabarete (República Dominicana). La instructora es Candace.

- Español en `/`, inglés en `/en/` (con `hreflang`, `canonical` y `x-default` en inglés).
- HTML + CSS puro, sin frameworks ni dependencias externas. Solo hay un pequeño script opcional que hace girar la espiral del logo al hacer scroll.
- Llamada a la acción principal: reservar por WhatsApp.
- Dominio elegido: **clubhousehotyoga.com** (todavía **no está comprado**, ver pendientes).

![Vista previa en móvil](marca/preview-movil.jpg)

## Estructura

```
sitio/      Lo que se publica. Todo el contenido de esta carpeta va a la raíz del hosting.
  index.html, en/index.html, 404.html
  img/      Fotos en WebP (800 px y 1600 px) + imagen OG + capas del logo
  fonts/    Inter e Inter Display autoalojadas (woff2)
  robots.txt, sitemap.xml, llms.txt, favicons
fuente/     Generador. No se sube al hosting.
  build.py  Textos ES/EN, datos del negocio (CONFIG), schema JSON-LD, FAQ
  styles.css  Estilos (build.py los incrusta en cada página)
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

Abre http://localhost:8000 (español) y http://localhost:8000/en/ (inglés). Si abres `index.html` con doble clic no verás fotos, porque las rutas empiezan con `/`, igual que en el hosting real.

## Editar y regenerar

**No edites el HTML a mano**: se sobrescribe. Todo se cambia en `fuente/build.py`:

- Bloque `CONFIG` arriba del archivo: marca, dominio (`site`), WhatsApp, teléfono, email, dirección, enlace de Maps y `sameAs` (redes sociales).
- Diccionario `T`: todos los textos en español (`"es"`) e inglés (`"en"`), clases, precios, horarios y preguntas frecuentes.
- `fuente/styles.css`: colores y estilos.

Después de editar, desde la raíz del repo:

```bash
python3 fuente/build.py sitio
```

Regenera `index.html`, `en/index.html`, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt` y `favicon.svg`. Solo necesita Python 3 (sin librerías). Si se cambia el dominio, basta con cambiar `CONFIG["site"]` y regenerar: canonical, hreflang, sitemap y schema se actualizan solos.

Para fotos nuevas: conviértelas a WebP en dos anchos (800 y 1600 px, o 1280 si es más pequeña), ponlas en `sitio/img/` con nombre descriptivo (`hot-yoga-cabarete-....webp`) y regístralas en el diccionario `IMG` de `build.py`.

## Publicar

Es un sitio estático, así que sirve cualquier hosting estático. Opciones sencillas y gratuitas:

- **Cloudflare Pages** o **Netlify**: conectar este repo, sin comando de build, directorio de salida `sitio`. Luego añadir el dominio personalizado.
- **GitHub Pages**: requiere publicar desde una carpeta `/docs` o con una GitHub Action que suba `sitio/`; en planes gratis el repo debe ser público.

Al publicar en el dominio definitivo:

1. Comprar `clubhousehotyoga.com` y apuntar el DNS al hosting (HTTPS activado).
2. Renovar `floreshotyogaencuentro.com` (vence el **30 de diciembre de 2026**) y redirigirlo con **301** a `https://clubhousehotyoga.com`, para no perder el posicionamiento del sitio viejo.
3. Dar de alta el sitio en Google Search Console y enviar `https://clubhousehotyoga.com/sitemap.xml`.
4. Crear o actualizar el perfil de Google Business con el mismo nombre, dirección y WhatsApp que el sitio, y añadir ese enlace a `CONFIG["sameAs"]`.

## Decisiones de marca

- **Nombre**: "Clubhouse Hot Yoga" (una palabra, como en el logo). Candace aparece como instructora.
- **Logo**: el logo original Clubhouse pulido, figura de árbol marrón sobre espiral rosa, texto "CLUBHOUSE / HOT YOGA / ENCUENTRO". Archivos en `marca/logo/`. En la cabecera web se usa en dos capas: espiral vectorial (`img/logo-clubhouse-espiral.svg`, gira con el scroll y respeta "reducir movimiento") y figura quieta (`img/logo-clubhouse-figura-*.png`), más el nombre en texto.
- **Paleta** (variables CSS en `styles.css`):

  | Uso | Variable | Color |
  |---|---|---|
  | Marrón principal (títulos, cabecera) | `--sea` | `#752b15` |
  | Marrón oscuro | `--sea2` | `#561f0e` |
  | Rosa (botones WhatsApp, contraste 4.6:1 con blanco) | `--coral` | `#c24f61` |
  | Rosa oscuro (hover) | `--coral-d` | `#a63d4f` |
  | Fondo crema | `--bg` | `#fcf6ef` |
  | Texto | `--ink` | `#2b1710` |

  El botón flotante de WhatsApp se queda en el verde de WhatsApp.
- **Tipografía**: Inter Display (títulos) + Inter (texto), autoalojadas en `sitio/fonts/` (licencia SIL Open Font License). No se cargan fuentes de Google.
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
