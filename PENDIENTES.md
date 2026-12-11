# Sitio Clubhouse Hot Yoga – borrador v1

## Cómo verlo
Abre una terminal en la carpeta `sitio/` y corre `python3 -m http.server 8000`, luego visita http://localhost:8000 (español) y http://localhost:8000/en/ (inglés).
Abrir index.html con doble clic se verá sin fotos, porque las rutas empiezan con "/" (así funcionan en el hosting real).

## Cómo editar
Los textos y datos (marca, dominio, WhatsApp, FAQ) están en `fuente/build.py` (bloque CONFIG y textos ES/EN).
Después de editar: `python3 fuente/build.py sitio` (desde la raíz del repo) regenera ambas páginas, el sitemap y llms.txt.
Al hosting solo se sube el contenido de `sitio/`.

## Datos pendientes (en gris en la página)
1. Comprar clubhousehotyoga.com (elegido 10 dic 2026; el sitio ya usa ese dominio), decidir dónde se alojará, y renovar floreshotyogaencuentro.com (vence el 30 dic 2026) para redirigirlo con 301 al nuevo
2. ¿Sigue dando yin/restaurativo? ¿En qué horario? (hoy dice "Consulta disponibilidad")
3. Duración de la clase
4. Paquetes o mensualidad (si los hay)
5. Instructora: apellido, certificaciones, años, foto
6. Fechas y precio del próximo retiro (el de marzo 2026 ya pasó)
7. 3–5 reseñas reales
8. Instagram / Facebook / enlace de Google Maps (van en CONFIG["sameAs"])
9. Confirmar que el WhatsApp es +1 760 421 4373 y si hay número dominicano
10. Permiso de los alumnos que salen en las fotos

## Confirmado por Candace (9 dic 2026)
- Horario: lunes a jueves 5:15 pm, viernes 9:00 am (pronto más horarios)
- Reserva obligatoria por WhatsApp; si nadie se inscribe, la clase se cancela
- Precio: RD$600 por clase

## Ya incluido
- Bilingüe ES (/) + EN (/en/) con hreflang, canonical y x-default en inglés
- Schema JSON-LD: ExerciseGym (NAP, servicios, reservar por WhatsApp) + WebPage + FAQPage
- 9 preguntas frecuentes por idioma (incluye horario, reserva y precio)
- 10 fotos en WebP (800 px y 1600 px) con alt descriptivo y carga diferida; imagen OG 1200×630
- Botón de WhatsApp en la barra de arriba, en cada sección y flotante
- robots.txt, sitemap.xml con hreflang, llms.txt (para buscadores con IA), 404.html, favicon
- Diseño con el estilo del template Villa Marea (apertura en arco, escenas fijas al bajar, carruseles) y la paleta de la marca
- Logo Clubhouse original sin fondo (espiral que gira con el scroll + figura): arriba a la izquierda dentro del sello giratorio y en el footer; favicon.ico, favicon-32.png, apple-touch-icon; archivos completos en marca/logo/
- Tipografía Instrument Serif + Archivo + Pinyon Script, autoalojadas (sin fuentes externas)
- Las animaciones respetan "reducir movimiento" y la página se lee completa sin JavaScript
- La foto de vista previa (marca/preview-movil.jpg) es del diseño anterior
