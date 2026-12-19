# Genera el sitio estático bilingüe. Edita CONFIG y vuelve a correr: python3 fuente/build.py sitio
# Diseño basado en el template "Villa Marea" (templates/seaside-hotel) con la paleta de Clubhouse.
# Fuentes: textos aquí, estilos en fuente/styles.css (se incrustan), scripts en fuente/js/ (se unen en /js/clubhouse.js).
import json, os, re, sys, hashlib, urllib.parse, datetime
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))

CONFIG = {
  "brand": "Clubhouse Hot Yoga",          # como en el logo (dic 2026)
  "site": "https://clubhousehotyoga.com",  # elegido 10 dic 2026
  "whatsapp": "17604214373",
  "phone_display": "+1 (760) 421-4373",
  "phone_schema": "+1-760-421-4373",
  "email": "candacecoderre3990@gmail.com",
  "street": "Flores Surf Camp, Playa Encuentro",
  "locality": "Cabarete",
  "region": "Puerto Plata",
  "country": "DO",
  "maps": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote("Flores Surf Camp Encuentro Cabarete"),
  "sameAs": [],  # PENDIENTE: Instagram, Facebook, Google Maps
}
C = CONFIG
TODAY = datetime.date.today().isoformat()
YEAR = datetime.date.today().year

IMG = {  # nombre: (ancho_max, alto_max)
 "hot-yoga-cabarete-clase": (1280, 960),
 "hot-yoga-cabarete-arco-de-pie": (1600, 1200),
 "hot-yoga-encuentro-estudio": (1600, 1200),
 "hot-yoga-26-postura-silla": (1600, 1200),
 "hot-yoga-26-manos-a-pies": (1600, 1200),
 "yin-yoga-cabarete-relajacion": (1600, 1200),
 "hot-yoga-cabarete-camello": (1280, 960),
 "hot-yoga-cabarete-grupo": (1600, 1200),
 "hot-yoga-cabarete-espejos": (1600, 1200),
 "hot-yoga-26-flexion-adelante": (1600, 1200),
 "hot-yoga-cabarete-respiracion": (1600, 1200),
}

# Fotos por sección (las mismas en los dos idiomas; los textos alternativos van en T)
PHOTOS = {
 "hero": "hot-yoga-cabarete-clase",
 "about": ["hot-yoga-cabarete-arco-de-pie", "hot-yoga-cabarete-grupo"],
 "benefits": "hot-yoga-cabarete-camello",
 "steps": ["hot-yoga-cabarete-espejos", "hot-yoga-26-manos-a-pies", "hot-yoga-26-flexion-adelante"],
 "studio": "hot-yoga-encuentro-estudio",
 "cta": "hot-yoga-cabarete-respiracion",
}

def P(text):  # marcador visible de dato pendiente
    return f'<mark class="pendiente">[{text}]</mark>'

def img(name, alt, sizes="100vw", eager=False, cls="", attrs=""):
    w, h = IMG[name]
    srcset = f"/img/{name}-800.webp 800w, /img/{name}-{w}.webp {w}w"
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    a = f" {attrs}" if attrs else ""
    return (f'<img{c}{a} src="/img/{name}-800.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}" {load}>')

T = {
"es": {
 "path": "/", "other": "/en/", "other_lang": "en", "other_label": "English", "other_short": "EN", "locale": "es_DO",
 "title": f"Bikram Yoga en Encuentro, Cabarete · Hot Yoga 26+2 | {C['brand']}",
 "desc": "Bikram yoga en Encuentro: clases grupales de hot yoga 26+2 (26 posturas y 2 respiraciones) en Playa Encuentro, Cabarete. Sala a 40 °C, cupos limitados: reserva tu spot por WhatsApp.",
 "wa_text": "Hola, quiero reservar mi spot en la clase grupal de Bikram / hot yoga en Encuentro. ¿Qué día hay cupo?",
 "skip": "Saltar al contenido", "nav_label": "Principal", "top_label": "volver arriba",
 "book": "Reservar", "book_class": "Reservar mi spot", "wa_btn": "Reservar mi spot por WhatsApp",
 "ids": {"classes": "clases", "prices": "precios", "studio": "estudio", "retreat": "retiro", "faq": "faq", "contact": "contacto"},
 "slide_of": "de", "prev_photo": "Foto anterior", "next_photo": "Foto siguiente", "prev_class": "Clase anterior", "next_class": "Clase siguiente",
 # Hero
 "h1_plain": "Bikram yoga en Encuentro: clases grupales de hot yoga 26+2 en Cabarete, a pasos de las olas",
 "hero_alt": "Clase de hot yoga en grupo en el estudio de madera de Playa Encuentro, Cabarete",
 "hero_sides": ("Bikram yoga", "Clases grupales"),
 "marquee": ["Bikram yoga en Encuentro", "Clases grupales", "Reserva tu spot", "Sala a 40 °C"],
 "loader_foot": "Playa Encuentro · Cabarete",
 # Arco (el estudio)
 "about_curve": "Playa Encuentro",
 "about_h": "El estudio en Playa Encuentro",
 "about_kicker": "Un estudio de madera dentro de Flores Surf Camp",
 "about_place": "Cabarete",
 "about_alts": ["Alumna en postura de arco de pie en una clase de hot yoga en Cabarete",
                "Clase de hot yoga en grupo en Flores Surf Camp, Cabarete"],
 "about_carousel": "Fotos de las clases",
 "hero_p": "Bikram yoga en Encuentro: suda, respira y recupera el cuerpo después del surf. Son clases grupales de hot yoga 26+2 con horario fijo, de lunes a viernes. Los cupos son limitados, así que reserva tu spot por WhatsApp antes de venir.",
 "about_p": [
   "Nuestro estudio está dentro de Flores Surf Camp, en Playa Encuentro, uno de los spots de surf más conocidos del norte de República Dominicana. Es un espacio de madera, con espejos y calefacción, donde practicamos en grupos pequeños para que cada alumno reciba atención.",
   "El hot yoga es un buen complemento para surfistas, kitesurfers y viajeros: trabaja la movilidad de hombros, caderas y espalda, mejora el equilibrio y te enseña a respirar con calma bajo esfuerzo. Muchos alumnos dicen que duermen mejor y se sienten menos rígidos tras unas semanas de práctica.",
 ],
 "facts": [("Sala caliente", "40 °C"), ("Posturas y respiración", "26 + 2"), ("Por clase", "RD$600"), ("Clases", "Grupales")],
 "about_tagline": "Hot yoga y yin yoga a pasos de las olas",
 # Beneficios (sobre foto fija)
 "ben_h": "Lo que el calor hace por tu práctica",
 "benefits_alt": "",
 "benefits": [("wave","Más movilidad para el surf","Caderas, hombros y espalda más sueltos para remar y pararte en la tabla."),("breath","Respiración y calma","Aprendes a mantener la respiración tranquila aunque el cuerpo esté trabajando."),("balance","Fuerza y equilibrio","Las posturas de pie fortalecen piernas y tobillos y afinan el equilibrio."),("leaf","Recuperación","Las clases de yin ayudan a soltar la tensión acumulada después de días intensos.")],
 # Frase grande
 "practice_label": "Para surfistas, kiters y viajeros",
 "practice_h": "Una práctica pensada para quien vive (o viaja) en la costa",
 # Pasos (pila de fotos fija)
 "steps_h": "Tu primera clase",
 "steps": [("Reserva tu spot", "Es una clase grupal: escríbenos por WhatsApp antes de venir y te confirmamos tu lugar en el grupo"),
           ("Hidrátate", "Trae agua, una toalla grande y ropa ligera"),
           ("Respira", "Descansa cuando lo necesites: quedarte en la sala ya es un logro")],
 "steps_alts": ["Alumnos frente a los espejos del estudio de hot yoga en Cabarete",
                "Grupo haciendo la postura de manos a pies en la serie 26+2",
                "Alumnos en flexión hacia adelante en una clase de hot yoga 26+2"],
 # Clases (carrusel)
 "classes_h": "Elige tu clase", "classes_script": "a tu ritmo", "class_cta": "Reservar esta clase",
 "classes": [
   {"img": "hot-yoga-26-postura-silla", "name": "Bikram / Hot yoga 26+2", "full": "Bikram yoga · Hot yoga 26+2 (clase grupal)",
    "alt": "Postura silla durante una clase de hot yoga 26+2 en Cabarete",
    "desc": "Una secuencia fija de 26 posturas y 2 ejercicios de respiración en una sala a 40 °C con 40 % de humedad. Como la serie se repite siempre igual, puedes medir tu progreso clase a clase. Fortalece piernas y espalda, abre la cadera y exige concentración.",
    "short": "26 posturas y 2 ejercicios de respiración, siempre en el mismo orden, en una sala a 40 °C con 40 % de humedad. Así mides tu progreso clase a clase.",
    "when": "Grupal · Lun–jue 5:15 pm · Vie 9:00 am",
    "facts": [("Sala", "40 °C"), ("Formato", "Grupal"), ("Reserva", "Obligatoria")],
    "amount": "RD$600", "per": "por clase"},
   {"img": "yin-yoga-cabarete-relajacion", "name": "Yin y restaurativo", "full": "Yin y yoga restaurativo",
    "alt": "Alumnos en postura de relajación durante una clase de yin yoga en Encuentro",
    "desc": "Posturas sostenidas en el suelo, con apoyo y sin prisa. Ideal para días de descanso, para soltar la tensión de hombros y caderas después del surf, o si buscas una práctica suave para bajar el estrés.",
    "short": "Posturas sostenidas en el suelo, con apoyo y sin prisa. Para días de descanso y para soltar hombros y caderas después del surf.",
    "when": "Consulta disponibilidad",
    "facts": [("Ritmo", "Lento"), ("Posturas", "Suelo"), ("Nivel", "Todos")],
    "amount": "Consulta", "per": "por WhatsApp"},
 ],
 # Horarios y precios
 "prices_label": "Clases grupales · reserva obligatoria",
 "prices_h": "Horarios y precios",
 "prices_intro": "<strong>Todas las clases son grupales y con horario fijo: reserva tu spot por WhatsApp antes de venir.</strong> Los cupos son limitados y, si nadie se inscribe, la clase se cancela, así que reserva con tiempo. Pronto añadiremos más horarios.",
 "schedule_h": "Horario", "price_h": "Precio",
 "schedule": [("Lunes a jueves", "5:15 pm"), ("Viernes", "9:00 am"), ("Sábado y domingo", "Sin clases por ahora")],
 "prices": [("Clase grupal de hot yoga", "RD$600"), ("Reserva de tu spot", "Por WhatsApp, antes de la clase")],
 # Instructora
 "teacher_label": "Tu instructora", "teacher_script": "tu guía",
 "teacher_p": "Candace guía las clases con un enfoque cercano y seguro, corrigiendo cada postura según tu nivel.",
 # Estudio (ventanas + galería)
 "studio_h": "Estudio",
 "studio_alt": "Interior del estudio de hot yoga en Encuentro con techo de madera y espejos",
 "studio_note": "Un espacio de madera, con espejos y calefacción, dentro de Flores Surf Camp. Practicamos en grupos pequeños para que cada alumno reciba atención.",
 "studio_caption": "Flores Surf Camp · Playa Encuentro",
 "gallery_label": "Fotos del estudio",
 "gallery": [("hot-yoga-26-manos-a-pies", "Grupo haciendo la postura de manos a pies en la serie 26+2", "Manos a pies"),
             ("hot-yoga-26-flexion-adelante", "Alumnos en flexión hacia adelante en una clase de hot yoga 26+2", "Flexión hacia adelante"),
             ("hot-yoga-cabarete-respiracion", "Grupo en la postura silla con calefactores encendidos en el estudio de Cabarete", "Postura silla, con calefactores"),
             ("hot-yoga-cabarete-camello", "Alumnos en postura de camello durante una clase de hot yoga en Encuentro", "Camello")],
 # Retiro
 "retreat_label": "4–8 de marzo de 2027 · Playa Encuentro", "retreat_h": "Retiro Dive Deep: yoga y surf", "retreat_script": "Encuentro",
 "retreat_p": "Cinco días de yoga, meditación, surf, baile y aventura con Candace y Sara. Cada día combina hot yoga 26+2, yoga restaurativo o meditación y tiempo libre para la playa, y el último día hay una probada de la serie avanzada. Precio por persona: US$2,100 en habitación individual o US$1,900 en habitación doble. Extras opcionales: paseo a caballo, snorkel, bodywork, más sesiones de surf y kitesurf.",
 "retreat_items": ["6 noches de hotel frente al mar con desayuno diario", "Clase de surf", "Clase privada de bachata", "Excursión a cascadas con comida dominicana", "Traslado ida y vuelta al aeropuerto"],
 "retreat_cta": "Quiero información del retiro",
 "retreat_wa": "Hola, quiero información del retiro Dive Deep (4–8 de marzo de 2027).",
 # Reseñas
 "reviews_h": "Lo que dicen nuestros alumnos",
 "reviews": "",  # PENDIENTE: 3–5 reseñas reales; la sección se oculta mientras esté vacío
 # Preguntas
 "faq_label": "Antes de tu primera clase",
 "faq_h": "Preguntas frecuentes",
 "faq": [
  ("¿Qué es el hot yoga 26+2?", "Es una serie fija de 26 posturas y 2 ejercicios de respiración que se practica en una sala caliente (40 °C y 40 % de humedad). La secuencia es siempre la misma, así que es fácil de seguir y de medir el progreso."),
  ("¿Hay Bikram yoga en Encuentro?", "Sí. En Playa Encuentro practicamos la serie clásica de 26 posturas y 2 ejercicios de respiración (26+2) que popularizó el Bikram yoga, en sala caliente a 40 °C. Si buscas Bikram yoga en Encuentro, Cabarete o Puerto Plata, esta es la clase."),
  ("¿Las clases son grupales o privadas?", "Son clases grupales con horario fijo: practicas junto a otros alumnos. Para entrar tienes que reservar tu spot por WhatsApp antes de la clase, porque los cupos son limitados."),
  ("¿Necesito experiencia para tomar una clase?", "No. Las clases son para todos los niveles. La instructora te da opciones más suaves en cada postura; en tu primera clase lo importante es quedarte en la sala y respirar."),
  ("¿Qué debo llevar?", "Ropa ligera que pueda mojarse, una toalla grande para poner sobre la esterilla, una toalla pequeña y mucha agua. Llega hidratado y evita comer fuerte 2 horas antes."),
  ("¿Dónde está el estudio?", "Dentro de Flores Surf Camp, en Playa Encuentro, Cabarete, provincia de Puerto Plata, República Dominicana. Está a unos minutos del centro de Cabarete."),
  ("¿Cuál es el horario de clases?", "De lunes a jueves a las 5:15 pm y los viernes a las 9:00 am. Pronto habrá más horarios."),
  ("¿Cómo reservo y por qué es obligatorio?", f"Escríbenos por WhatsApp al {C['phone_display']} para apartar tu lugar. La reserva es obligatoria porque, si nadie se inscribe, la clase se cancela."),
  ("¿Cuánto cuesta una clase?", "Cada clase de hot yoga cuesta RD$600 (pesos dominicanos)."),
  ("¿El hot yoga es bueno para surfistas?", "Sí. Trabaja la flexibilidad de caderas, hombros y espalda, el equilibrio y el control de la respiración, tres cosas que se notan en el agua. También ayuda a recuperar después de sesiones largas de surf."),
  ("¿Hay alguna contraindicación?", "Si estás embarazada, tienes problemas cardíacos, presión arterial alta o una lesión reciente, consulta a tu médico antes y avísanos al reservar. En la sala puedes descansar cuando lo necesites."),
 ],
 # Llamada final
 "cta_h": "Ven a sudar", "cta_script": "Encuentro",
 "cta_note": "Lun–jue 5:15 pm · Vie 9:00 am · RD$600 por clase",
 "cta_alt": "",
 # Contacto (footer)
 "contact_h": "Ubicación y contacto",
 "contact_p": "Estamos en Playa Encuentro, Cabarete. Las clases son grupales: reserva tu spot por WhatsApp antes de venir.",
 "country": "República Dominicana",
 "phone_label": "WhatsApp", "hours_label": "Horario", "hours": "Lun–jue 5:15 pm · Vie 9:00 am (con reserva)",
 "maps_btn": "Cómo llegar (Google Maps)",
 "col_classes": "Practicar", "col_info": "Información", "col_lang": "Idioma",
 "links_classes": [("classes", "Clases"), ("prices", "Horarios y precios"), ("studio", "El estudio")],
 "links_info": [("faq", "Preguntas frecuentes"), ("retreat", "Retiro de yoga y surf")],
 "maps_short": "Cómo llegar",
 "to_top": "Volver arriba",
 "footer": "Hot yoga y yin yoga en Playa Encuentro, Cabarete, República Dominicana.",
},
"en": {
 "path": "/en/", "other": "/", "other_lang": "es", "other_label": "Español", "other_short": "ES", "locale": "en_US",
 "title": f"Bikram Yoga in Encuentro, Cabarete · Hot Yoga 26+2 | {C['brand']}",
 "desc": "Bikram yoga in Encuentro: group hot yoga 26+2 classes (26 postures, 2 breathing exercises) at Encuentro Beach, Cabarete. Heated to 104 °F, limited spots: book your spot on WhatsApp.",
 "wa_text": "Hi, I'd like to book my spot in the group Bikram / hot yoga class in Encuentro. Which day has space?",
 "skip": "Skip to content", "nav_label": "Main", "top_label": "back to top",
 "book": "Book", "book_class": "Book my spot", "wa_btn": "Book my spot on WhatsApp",
 "ids": {"classes": "classes", "prices": "prices", "studio": "studio", "retreat": "retreat", "faq": "faq", "contact": "contact"},
 "slide_of": "of", "prev_photo": "Previous photo", "next_photo": "Next photo", "prev_class": "Previous class", "next_class": "Next class",
 "h1_plain": "Bikram yoga in Encuentro: group hot yoga 26+2 classes in Cabarete, steps from the surf",
 "hero_alt": "Group hot yoga class in the wooden studio at Encuentro Beach, Cabarete",
 "hero_sides": ("Bikram yoga", "Group classes"),
 "marquee": ["Bikram yoga in Encuentro", "Group classes", "Book your spot", "Heated to 104 °F"],
 "loader_foot": "Encuentro Beach · Cabarete",
 "about_curve": "Encuentro Beach",
 "about_h": "The studio at Encuentro Beach",
 "about_kicker": "A wooden studio inside Flores Surf Camp",
 "about_place": "Cabarete",
 "about_alts": ["Student in standing bow pose during a hot yoga class in Cabarete",
                "Group hot yoga class at Flores Surf Camp, Cabarete"],
 "about_carousel": "Class photos",
 "hero_p": "Bikram yoga in Encuentro: sweat, breathe and reset your body after a surf session. These are group hot yoga 26+2 classes at set times, Monday to Friday. Spots are limited, so book yours on WhatsApp before you come.",
 "about_p": [
   "Our studio sits inside Flores Surf Camp at Encuentro Beach, one of the best-known surf spots on the north coast of the Dominican Republic. It's a heated, mirrored wooden room where we keep groups small so every student gets real attention.",
   "Hot yoga pairs well with surfing, kitesurfing and travel: it opens up the shoulders, hips and back, sharpens balance and teaches you to stay calm and breathe under effort. Many students tell us they sleep better and feel less stiff after a few weeks.",
 ],
 "facts": [("Heated room", "104 °F"), ("Postures + breathing", "26 + 2"), ("Per class", "RD$600"), ("Classes", "Group")],
 "about_tagline": "Hot yoga and yin yoga steps from the waves",
 "ben_h": "What the heat does for your practice",
 "benefits_alt": "",
 "benefits": [("wave","Mobility for surfing","Looser hips, shoulders and back for paddling and popping up."),("breath","Breath & calm","Learn to keep your breath steady while your body works hard."),("balance","Strength & balance","Standing postures build leg and ankle strength and sharpen balance."),("leaf","Recovery","Yin classes help release the tension from long, active days.")],
 "practice_label": "For surfers, kiters and travelers",
 "practice_h": "A practice made for people who live (or travel) by the ocean",
 "steps_h": "Your first class",
 "steps": [("Book your spot", "It's a group class: message us on WhatsApp before you come and we'll confirm your place in the group"),
           ("Hydrate", "Bring water, a large towel and light clothes"),
           ("Breathe", "Rest whenever you need: staying in the room is already a win")],
 "steps_alts": ["Students in front of the mirrors at the hot yoga studio in Cabarete",
                "Group in hands-to-feet pose from the 26+2 series",
                "Students folding forward in a hot yoga 26+2 class"],
 "classes_h": "Pick your class", "classes_script": "your pace", "class_cta": "Book this class",
 "classes": [
   {"img": "hot-yoga-26-postura-silla", "name": "Bikram / Hot yoga 26+2", "full": "Bikram yoga · Hot yoga 26+2 (group class)",
    "alt": "Students in chair pose during a hot yoga 26+2 class in Cabarete",
    "desc": "A set sequence of 26 postures and 2 breathing exercises in a room heated to 40 °C (104 °F) with 40 % humidity. Because the series never changes, you can track your progress class after class. It builds leg and back strength, opens the hips and demands focus.",
    "short": "26 postures and 2 breathing exercises, always in the same order, in a room heated to 104 °F with 40 % humidity. You can track your progress class after class.",
    "when": "Group · Mon–Thu 5:15 pm · Fri 9:00 am",
    "facts": [("Room", "104 °F"), ("Format", "Group"), ("Booking", "Required")],
    "amount": "RD$600", "per": "per class"},
   {"img": "yin-yoga-cabarete-relajacion", "name": "Yin & restorative", "full": "Yin & restorative yoga",
    "alt": "Students resting on their mats during a yin yoga class in Encuentro",
    "desc": "Long, supported floor postures with no rush. Great for rest days, for releasing tight hips and shoulders after surfing, or whenever you want a gentle practice to unwind.",
    "short": "Long, supported floor postures with no rush. For rest days and for releasing tight hips and shoulders after surfing.",
    "when": "Ask for availability",
    "facts": [("Pace", "Slow"), ("Postures", "Floor"), ("Level", "All")],
    "amount": "Ask", "per": "on WhatsApp"},
 ],
 "prices_label": "Group classes · booking required",
 "prices_h": "Schedule & prices",
 "prices_intro": "<strong>All classes are group classes at set times: book your spot on WhatsApp before you come.</strong> Spots are limited and if nobody signs up the class is cancelled, so book ahead. More class times coming soon.",
 "schedule_h": "Schedule", "price_h": "Price",
 "schedule": [("Monday to Thursday", "5:15 pm"), ("Friday", "9:00 am"), ("Saturday & Sunday", "No classes for now")],
 "prices": [("Group hot yoga class", "RD$600"), ("Booking your spot", "On WhatsApp, before class")],
 "teacher_label": "Your teacher", "teacher_script": "your guide",
 "teacher_p": "Candace leads every class with a warm, safety-first approach, adjusting each posture to your level.",
 "studio_h": "Studio",
 "studio_alt": "Inside the hot yoga studio in Encuentro with a wooden ceiling and mirrors",
 "studio_note": "A heated, mirrored wooden room inside Flores Surf Camp. We keep groups small so every student gets real attention.",
 "studio_caption": "Flores Surf Camp · Encuentro Beach",
 "gallery_label": "Studio photos",
 "gallery": [("hot-yoga-26-manos-a-pies", "Group in hands-to-feet pose from the 26+2 series", "Hands to feet"),
             ("hot-yoga-26-flexion-adelante", "Students folding forward in a hot yoga 26+2 class", "Forward fold"),
             ("hot-yoga-cabarete-respiracion", "Group in chair pose with the heaters on at the Cabarete studio", "Chair pose, heaters on"),
             ("hot-yoga-cabarete-camello", "Students in camel pose during a hot yoga class in Encuentro", "Camel")],
 "retreat_label": "March 4–8, 2027 · Encuentro Beach", "retreat_h": "Dive Deep yoga & surf retreat", "retreat_script": "Encuentro",
 "retreat_p": "Five days of yoga, meditation, surf, dance and adventure with Candace and Sara. Each day mixes hot yoga 26+2, restorative yoga or meditation and free time at the beach, with a peek into the advanced series on the last day. Price per person: US$2,100 single occupancy or US$1,900 double occupancy. Optional add-ons: horseback riding, snorkeling, bodywork, extra surf sessions and kitesurfing.",
 "retreat_items": ["6 nights at an oceanfront hotel with daily breakfast", "Surf lesson", "Private bachata lesson", "Waterfall trip with a Dominican meal", "Round-trip airport transfer"],
 "retreat_cta": "Ask about the retreat",
 "retreat_wa": "Hi, I'd like info about the Dive Deep retreat (March 4–8, 2027).",
 "reviews_h": "What our students say",
 "reviews": "",
 "faq_label": "Before your first class",
 "faq_h": "Frequently asked questions",
 "faq": [
  ("What is hot yoga 26+2?", "It's a set series of 26 postures and 2 breathing exercises practiced in a heated room (40 °C / 104 °F, 40 % humidity). The sequence is always the same, so it's easy to follow and to measure your progress."),
  ("Is there Bikram yoga in Encuentro?", "Yes. At Encuentro Beach we teach the classic series of 26 postures and 2 breathing exercises (26+2) made popular by Bikram yoga, in a room heated to 104 °F. If you're looking for Bikram yoga in Encuentro, Cabarete or Puerto Plata, this is the class."),
  ("Are classes group or private?", "They're group classes at set times: you practice alongside other students. To join, book your spot on WhatsApp before class, because spots are limited."),
  ("Do I need yoga experience?", "No. Classes are for all levels. The teacher offers easier options for every posture; in your first class the goal is simply to stay in the room and keep breathing."),
  ("What should I bring?", "Light clothes you don't mind soaking, a large towel for your mat, a small towel and plenty of water. Arrive hydrated and avoid a heavy meal 2 hours before class."),
  ("Where is the studio?", "Inside Flores Surf Camp at Encuentro Beach, Cabarete, Puerto Plata province, Dominican Republic, a few minutes from downtown Cabarete."),
  ("What are the class times?", "Monday to Thursday at 5:15 pm and Friday at 9:00 am. More times are coming soon."),
  ("How do I book, and why is booking required?", f"Message us on WhatsApp at {C['phone_display']} to save your spot. Booking is required because a class is cancelled if nobody signs up."),
  ("How much is a class?", "Each hot yoga class is RD$600 (Dominican pesos)."),
  ("Is hot yoga good for surfers?", "Yes. It works hip, shoulder and back mobility, balance and breath control, all of which you feel in the water. It's also a great way to recover after long surf sessions."),
  ("Is hot yoga safe for everyone?", "If you're pregnant, have a heart condition, high blood pressure or a recent injury, check with your doctor first and let us know when you book. You can rest in the room whenever you need to."),
 ],
 "cta_h": "Come sweat", "cta_script": "Encuentro",
 "cta_note": "Mon–Thu 5:15 pm · Fri 9:00 am · RD$600 per class",
 "cta_alt": "",
 "contact_h": "Location & contact",
 "contact_p": "We're at Encuentro Beach, Cabarete. Classes are in groups: book your spot on WhatsApp before you come.",
 "country": "Dominican Republic",
 "phone_label": "WhatsApp", "hours_label": "Hours", "hours": "Mon–Thu 5:15 pm · Fri 9:00 am (booking required)",
 "maps_btn": "Get directions (Google Maps)",
 "col_classes": "Practice", "col_info": "Info", "col_lang": "Language",
 "links_classes": [("classes", "Classes"), ("prices", "Schedule & prices"), ("studio", "The studio")],
 "links_info": [("faq", "FAQ"), ("retreat", "Yoga & surf retreat")],
 "maps_short": "Get directions",
 "to_top": "Back to top",
 "footer": "Hot yoga and yin yoga at Encuentro Beach, Cabarete, Dominican Republic.",
}}

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

# Estilos: se incrustan sin comentarios ni sangrías
CSS = re.sub(r"/\*.*?\*/", "", read(os.path.join(HERE, "styles.css")), flags=re.S)
CSS = "\n".join(line.strip() for line in CSS.splitlines() if line.strip())

# Scripts: se unen en un solo archivo, en este orden (core.js primero)
JS_FILES = ["core.js", "intro.js", "reveal.js", "scroll-effects.js", "pasos.js", "estudio.js", "sliders.js", "footer-year.js"]
JS = "/* Generado por fuente/build.py a partir de fuente/js/ — no editar aquí. */\n" + \
     "\n".join(read(os.path.join(HERE, "js", f)) for f in JS_FILES)
JS_URL = "/js/clubhouse.js?v=" + hashlib.md5(JS.encode("utf-8")).hexdigest()[:8]

# Antes del primer pintado: marca que hay JS y decide si se ve la apertura
# (no con "reducir movimiento", ni al llegar a un #enlace, ni si ya se vio en esta visita).
# Los timeouts muestran el hero aunque el script principal no cargue.
HEAD_JS = '''<script>
(function (root) {
  root.classList.add('js');
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var seen = false;
  try { seen = sessionStorage.getItem('ch-intro') === '1'; sessionStorage.setItem('ch-intro', '1'); } catch (e) {}
  if (reduced || seen || window.location.hash) { root.classList.add('intro-done', 'hero-in'); return; }
  root.classList.add('has-intro', 'is-locked');
  window.ClubIntroSafety = [
    setTimeout(function () { root.classList.add('hero-in'); root.classList.remove('is-locked'); }, 4000),
    setTimeout(function () { root.classList.add('intro-done'); }, 4600)
  ];
})(document.documentElement);
</script>'''

WA_ICON = '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3Z"/></svg>'

# Iconos de los beneficios (trazo fino, como los del template)
BEN_ICONS = {
 "wave": '<path d="M2 15c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 19c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M7 9a5 5 0 0 1 10 0"/>',
 "breath": '<path d="M4 8h10a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M5 16h6"/>',
 "balance": '<circle cx="12" cy="4" r="2"/><path d="M12 7v7l-3 7M12 14l3 7M6 10l6-2 6 2"/>',
 "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15M5 19l7-7"/>',
}

SUN_PATHS = "".join(f'<path d="M20 4v32" transform="rotate({a} 20 20)"/>' for a in (0, 22.5, 45, 67.5, 90, 112.5, 135, 157.5))

SPRITE = f'''<svg class="sprite" aria-hidden="true" focusable="false">
 <symbol id="i-sun" viewBox="0 0 40 40"><g stroke="currentColor" stroke-width="1" fill="none">{SUN_PATHS}</g></symbol>
 <symbol id="i-star" viewBox="0 0 40 40"><path d="M20 4v32M4 20h32M8.7 8.7l22.6 22.6M31.3 8.7 8.7 31.3" stroke="currentColor" stroke-width="1" stroke-linecap="round" fill="none"/><circle cx="20" cy="20" r="3" stroke="currentColor" stroke-width="1" fill="none"/></symbol>
 <symbol id="i-chevron-left" viewBox="0 0 16 16"><path d="M10 3 5 8l5 5" stroke="currentColor" stroke-width="1" fill="none"/></symbol>
 <symbol id="i-chevron-right" viewBox="0 0 16 16"><path d="m6 3 5 5-5 5" stroke="currentColor" stroke-width="1" fill="none"/></symbol>
 <symbol id="i-arrow-left" viewBox="0 0 16 16"><path d="M15 8H2M7 3 2 8l5 5" stroke="currentColor" stroke-width="1" fill="none"/></symbol>
 <symbol id="i-arrow-right" viewBox="0 0 16 16"><path d="M1 8h13M9 3l5 5-5 5" stroke="currentColor" stroke-width="1" fill="none"/></symbol>
 <symbol id="i-quote" viewBox="0 0 32 24"><path d="M2 23h10V12H7c.3-4.2 2.4-6.6 6.2-7.6L12.4 1C5.6 2.3 2 6.8 2 14v9Zm17 0h10V12h-5c.3-4.2 2.4-6.6 6.2-7.6L29.4 1C22.6 2.3 19 6.8 19 14v9Z" fill="currentColor"/></symbol>
''' + "".join(f' <symbol id="i-{k}" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round">{v}</g></symbol>\n' for k, v in BEN_ICONS.items()) + "</svg>"

def schema(L, t):
    url = C["site"] + t["path"]
    biz = {
      "@type": "ExerciseGym", "@id": C["site"] + "/#business", "name": C["brand"], "logo": C["site"] + "/img/logo-clubhouse-800.png",
      "description": t["desc"], "keywords": "hot yoga, Bikram yoga, Bikram yoga Encuentro, Bikram yoga Cabarete, group hot yoga classes, Bikram-style hot yoga, 26+2, 26 postures and 2 breathing exercises, yin yoga, Cabarete, Encuentro, Puerto Plata", "url": url, "image": C["site"] + "/img/og-hot-yoga-cabarete.jpg",
      "telephone": C["phone_schema"], "email": C["email"],
      "address": {"@type": "PostalAddress", "streetAddress": C["street"], "addressLocality": C["locality"],
                  "addressRegion": C["region"], "addressCountry": C["country"]},
      "hasMap": C["maps"], "areaServed": ["Cabarete", "Encuentro", "Sosúa", "Puerto Plata"],
      "availableLanguage": ["es", "en"],
      "priceRange": "RD$600",
      "currenciesAccepted": "DOP",
      "openingHoursSpecification": [
          {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday"], "opens": "17:15", "description": t["hours"]},
          {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "09:00", "description": t["hours"]}],
      "makesOffer": [{"@type": "Offer", "price": "600", "priceCurrency": "DOP",
          "availability": "https://schema.org/LimitedAvailability",
          "itemOffered": {"@type": "Service", "name": t["classes"][0]["full"], "description": t["classes"][0]["desc"]}}]
        + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": c["full"], "description": c["desc"]}} for c in t["classes"][1:]],
      "potentialAction": {"@type": "ReserveAction", "target": f"https://wa.me/{C['whatsapp']}"},
    }
    if C["sameAs"]: biz["sameAs"] = C["sameAs"]
    faq = {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": L,
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    web = {"@type": "WebPage", "@id": url, "url": url, "name": t["title"], "headline": t["h1_plain"], "inLanguage": L,
           "about": {"@id": C["site"] + "/#business"}, "dateModified": TODAY,
           "primaryImageOfPage": C["site"] + "/img/og-hot-yoga-cabarete.jpg"}
    event = {"@type": "Event", "@id": url + "#retreat", "name": t["retreat_h"], "description": t["retreat_p"],
             "startDate": "2027-03-04", "endDate": "2027-03-08", "inLanguage": L,
             "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
             "location": {"@type": "Place", "name": C["street"], "address": biz["address"]},
             "organizer": {"@id": C["site"] + "/#business"}, "image": C["site"] + "/img/og-hot-yoga-cabarete.jpg",
             "url": url + "#" + t["ids"]["retreat"],
             "offers": [{"@type": "Offer", "name": n, "price": pr, "priceCurrency": "USD", "url": f"https://wa.me/{C['whatsapp']}",
                         "availability": "https://schema.org/InStock"} for n, pr in (("Single occupancy", "2100"), ("Double occupancy", "1900"))]}
    return json.dumps({"@context": "https://schema.org", "@graph": [biz, web, faq, event]}, ensure_ascii=False, indent=1)

def ext(href):  # enlace externo (WhatsApp, Maps)
    return f'href="{href}" rel="noopener" target="_blank"'

def ring(label, href, small=False):  # botón redondo cuyo contorno se dibuja al pasar el ratón
    r, c = ("49.5", "50") if small else ("55", "56")
    box = "100" if small else "112"
    cls = "ring-link ring-link--small" if small else "ring-link hero__cta"
    return (f'<a class="{cls}" {ext(href)}><svg class="ring-link__svg" viewBox="0 0 {box} {box}" aria-hidden="true">'
            f'<circle class="ring-link__base" cx="{c}" cy="{c}" r="{r}"/><circle class="ring-link__draw" cx="{c}" cy="{c}" r="{r}" pathLength="1"/></svg>'
            f'<span class="ring-link__label">{label}</span></a>')

def controls(t, prev, nxt, total, small=False, arrows=False, bar=True, solid=False):
    left, right = ("i-arrow-left", "i-arrow-right") if arrows else ("i-chevron-left", "i-chevron-right")
    size = "" if small else " icon-btn--lg"
    ico = ' class="icon-sm"' if arrows else ""
    fill = '<span class="slider__bar-fill" data-slider-bar></span>' if bar else ""
    return (f'<div class="slider__controls{" slider__controls--small" if small else ""}">'
            f'<button class="icon-btn{size}" type="button" data-slider-prev aria-label="{prev}"><svg{ico} aria-hidden="true"><use href="#{left}"/></svg></button>'
            f'<div class="slider__count"><span data-slider-current>1</span><span class="slider__bar{" slider__bar--solid" if solid else ""}">{fill}</span><span data-slider-total>{total}</span></div>'
            f'<button class="icon-btn{size}" type="button" data-slider-next aria-label="{nxt}"><svg{ico} aria-hidden="true"><use href="#{right}"/></svg></button></div>')

def slide_attrs(t, i, n):
    return f'data-slide role="group" aria-roledescription="slide" aria-label="{i + 1} {t["slide_of"]} {n}"'

def page(L):
    t = T[L]; url = C["site"] + t["path"]; ids = t["ids"]
    wa = f"https://wa.me/{C['whatsapp']}?text=" + urllib.parse.quote(t["wa_text"])
    wa_r = f"https://wa.me/{C['whatsapp']}?text=" + urllib.parse.quote(t["retreat_wa"])
    side_l, side_r = t["hero_sides"]
    marquee_group = '<div class="hero__marquee-group">' + "".join(f"<span>{m} ·</span>" for m in t["marquee"] * 3) + "</div>"

    about_slides = "".join(
        f'<figure class="fade-slide{" is-active" if i == 0 else ""}" {slide_attrs(t, i, 2)}>{img(n, alt, "(min-width: 1024px) 416px, 352px")}</figure>'
        for i, (n, alt) in enumerate(zip(PHOTOS["about"], t["about_alts"])))
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["facts"])

    nb = len(t["benefits"])
    benefits = "".join(f'''
   <div class="quote">
    <div class="quote__inner" data-quote>
     {f'<h2 class="label label--strong quote__heading" id="ben-title">{t["ben_h"]}</h2>' if i == 0 else ""}
     <svg class="quote__icon" aria-hidden="true"><use href="#i-{k}"/></svg>
     <h3 class="quote__text">{h}</h3>
     <span class="quote__rule" aria-hidden="true"></span>
     <p class="quote__desc">{d}</p>
     <p class="label quote__count" aria-hidden="true">{i + 1:02d} / {nb:02d}</p>
    </div>
   </div>''' for i, (k, h, d) in enumerate(t["benefits"]))

    ns = len(t["steps"])
    step_layers = "".join(
        f'<div class="dest__layer{" dest__layer--first" if i == 0 else ""}" data-dest-layer><div class="dest__shift"{"" if i == 0 else " data-dest-shift"}><div class="dest__zoom" data-dest-zoom>'
        f'{img(n, alt)}<span class="dest__shade"></span></div></div></div>'
        for i, (n, alt) in enumerate(zip(PHOTOS["steps"], t["steps_alts"])))
    step_items = "".join(
        f'<li class="dest__item{" is-current" if i == 0 else ""}" data-dest-item><h3 class="dest__name" data-split="words">{h}</h3>'
        f'<p class="dest__time"><span>{i + 1:02d} · {d}</span></p></li>'
        for i, (h, d) in enumerate(t["steps"]))

    nc = len(t["classes"])
    classes = "".join(f'''
       <li class="villa" {slide_attrs(t, i, nc)}>
        <div class="villa__photo">{img(c["img"], c["alt"], "(min-width: 1280px) 416px, (min-width: 1024px) 352px, 90vw")}</div>
        <h3 class="villa__name">{c["name"]}</h3>
        <dl class="villa__facts">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in c["facts"])}</dl>
        <div class="villa__offer">
         <p class="label label--strong villa__when">{c["when"]}</p>
         <p class="villa__price"><span class="villa__amount">{c["amount"]}</span> <span class="villa__per">{c["per"]}</span></p>
         <p class="villa__text">{c["short"]}</p>
         <a class="pill" {ext(wa)}>{t["class_cta"]}</a>
        </div>
       </li>''' for i, c in enumerate(t["classes"]))

    rows = lambda items: "".join(f'<div class="schedule__row"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in items)

    ng = len(t["gallery"])
    gallery = "".join(f'''
       <li class="gallery__slide" {slide_attrs(t, i, ng)}>
        <div class="gallery__frame"><div class="gallery__photo"><div class="gallery__clip"><div class="gallery__zoom">{img(n, alt, "(min-width: 1024px) 78vw, 92vw")}</div></div></div></div>
        <p class="label gallery__caption">{cap}</p>
       </li>''' for i, (n, alt, cap) in enumerate(t["gallery"]))

    reviews_html = (f'''<section class="reviews" aria-labelledby="reviews-title">
  <div class="container reviews__inner">
   <svg class="reviews__mark" aria-hidden="true"><use href="#i-quote"/></svg>
   <h2 class="label label--strong" id="reviews-title">{t["reviews_h"]}</h2>
   <p class="reviews__text">{t["reviews"]}</p>
  </div>
 </section>
''' if t["reviews"] else "")
    retreat_items = "".join(f"<li>{x}</li>" for x in t["retreat_items"])
    faq = "".join(f'<details class="faq__item"><summary><span>{q}</span><span class="faq__icon" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in t["faq"])
    links = lambda items: "".join(f'<a class="label" href="#{ids[k]}">{lbl}</a>' for k, lbl in items)

    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{C["site"]}/">
<link rel="alternate" hreflang="en" href="{C["site"]}/en/">
<link rel="alternate" hreflang="x-default" href="{C["site"]}/en/">
<meta name="theme-color" content="#3f1609">
<meta name="geo.region" content="DO-18"><meta name="geo.placename" content="Cabarete">
<meta property="og:type" content="website"><meta property="og:site_name" content="{C["brand"]}">
<meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{C["site"]}/img/og-hot-yoga-cabarete.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{t["locale"]}"><meta property="og:locale:alternate" content="{T[t["other_lang"]]["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{HEAD_JS}
<link rel="preload" as="font" type="font/woff2" href="/fonts/instrument-serif-400-latin.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/fonts/archivo-var-latin.woff2" crossorigin>
<link rel="preload" as="image" href="/img/{PHOTOS["hero"]}-800.webp" imagesrcset="/img/{PHOTOS["hero"]}-800.webp 800w, /img/{PHOTOS["hero"]}-{IMG[PHOTOS["hero"]][0]}.webp {IMG[PHOTOS["hero"]][0]}w" imagesizes="100vw" fetchpriority="high">
<style>
{CSS}
</style>
<script src="{JS_URL}" defer></script>
<script type="application/ld+json">
{schema(L, t)}
</script>
</head>
<body id="top">
{SPRITE}
<a class="skip-link" href="#main">{t["skip"]}</a>

<a class="brand-mark" href="#top" aria-label="{C["brand"]}, {t["top_label"]}">
 <img class="brand-mark__img brand-mark__spiral" data-spin src="/img/logo-clubhouse-espiral.svg" alt="" width="52" height="52">
 <img class="brand-mark__img" src="/img/logo-clubhouse-figura-96.png" srcset="/img/logo-clubhouse-figura-96.png 1x, /img/logo-clubhouse-figura-192.png 2x" alt="" width="52" height="52">
</a>

<nav class="nav" aria-label="{t["nav_label"]}">
 <span class="nav__badge" aria-hidden="true">
  <svg class="nav__badge-ring" viewBox="0 0 100 100"><defs><path id="badge-circle" d="M50 50m-38 0a38 38 0 1 1 76 0a38 38 0 1 1-76 0"/></defs><text><textPath href="#badge-circle" textLength="236">Clubhouse · Hot Yoga · </textPath></text></svg>
 </span>
 <div class="nav__actions">
  <a class="nav__lang" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}" aria-label="{t["other_label"]}">{t["other_short"]}</a>
  <a class="nav__book" {ext(wa)}>{t["book"]}</a>
 </div>
 <div class="nav__progress" aria-hidden="true">
  <span class="nav__progress-line"><span class="nav__progress-fill" data-progress-fill></span></span>
  <span class="nav__progress-value" data-progress-value>00</span>
 </div>
</nav>

<main id="main">

 <section class="hero" aria-labelledby="hero-title">
  <div class="hero__stage">
   <div class="loader" aria-hidden="true">
    <span class="loader__frame"></span>
    <p class="loader__backdrop">Encuentro</p>
    <svg class="loader__sun"><use href="#i-sun"/></svg>
    <div class="loader__center">
     <p class="loader__side loader__side--left" data-split="chars">{side_l}</p>
     <div class="loader__brand">
      <p class="loader__title" data-split-group>
       <span class="loader__line" data-split="chars">Clubhouse</span>
       <span class="loader__line" data-split="chars">Hot Yoga</span>
      </p>
      <p class="loader__script">Encuentro</p>
      <span class="loader__meter"><span class="loader__meter-fill"></span></span>
     </div>
     <p class="loader__side loader__side--right" data-split="chars">{side_r}</p>
    </div>
    <div class="loader__foot"><p>{C["brand"]}</p><p>{t["loader_foot"]}</p></div>
   </div>

   <span class="hero__ring" data-intro-ring aria-hidden="true"></span>
   <span class="hero__band" data-intro-band aria-hidden="true"></span>

   <div class="hero__window" data-intro-window>
    <div class="hero__media" data-intro-media>
     {img(PHOTOS["hero"], t["hero_alt"], "100vw", eager=True, cls="hero__img", attrs="data-hero-img")}
     <span class="hero__tint"></span>
     <span class="hero__fade hero__fade--top"></span>
     <span class="hero__fade hero__fade--bottom"></span>
    </div>

    <div class="hero__content" data-hero-content>
     <div class="hero__grid">
      <div class="hero__side hero__side--left"><p>{side_l}</p></div>
      <div class="hero__brand">
       <h1 class="hero__title" id="hero-title" data-split-group>
        <span class="sr-only">{C["brand"]}: {t["h1_plain"]}</span>
        <span class="hero__line" aria-hidden="true" data-split="chars">Clubhouse</span>
        <span class="hero__line" aria-hidden="true" data-split="chars">Hot Yoga</span>
       </h1>
       <p class="hero__script" aria-hidden="true">Encuentro</p>
      </div>
      <div class="hero__side hero__side--right"><p>{side_r}</p></div>
     </div>
     <div class="hero__marquee" aria-hidden="true"><div class="hero__marquee-track">{marquee_group}{marquee_group}</div></div>
    </div>

    {ring(t["book_class"], wa)}
   </div>
  </div>
 </section>

 <section class="about" aria-labelledby="about-title">
  <div class="about__arch">
   <svg class="about__curve" viewBox="0 0 1000 500" aria-hidden="true">
    <defs><path id="about-curve" d="M110 500A390 390 0 0 1 890 500"/></defs>
    <text text-anchor="middle"><textPath href="#about-curve" startOffset="50%">{t["about_curve"]}</textPath></text>
   </svg>
   <h2 class="sr-only" id="about-title">{t["about_h"]}</h2>
   <div class="about__arch-foot">
    <svg class="about__sun" aria-hidden="true"><use href="#i-sun"/></svg>
    <span class="draw-line" data-draw aria-hidden="true"><span class="draw-line__fill"></span></span>
    <p class="label about__kicker">{t["about_kicker"]}</p>
   </div>
  </div>

  <div class="container about__body">
   <p class="about__place title-h1" data-split="words">{t["about_place"]}</p>
   <div class="about__slider slider" data-slider="fade" data-autoplay="5000" aria-roledescription="carousel" aria-label="{t["about_carousel"]}">
    <div class="about__frame">{about_slides}</div>
    {controls(t, t["prev_photo"], t["next_photo"], 2, small=True)}
   </div>
   <p class="about__lead" data-reveal>{t["hero_p"]}</p>
   <p class="about__text" data-reveal style="--delay: 120ms">{t["about_p"][0]}</p>
   <dl class="about__facts" data-reveal style="--delay: 200ms">{facts}</dl>
   <p class="label label--strong about__tagline" data-reveal style="--delay: 120ms">{t["about_tagline"]}</p>
  </div>
 </section>

 <section class="guests" aria-labelledby="ben-title">
  <div class="guests__backdrop">
   {img(PHOTOS["benefits"], t["benefits_alt"])}
   <span class="guests__tint"></span>
   <span class="guests__fade"></span>
  </div>
  <div class="guests__list">{benefits}
  </div>
  <div class="guests__spacer" aria-hidden="true"></div>
 </section>

 <section class="statement" aria-labelledby="practice-title">
  <div class="container statement__inner">
   <p class="label" data-reveal>{t["practice_label"]}</p>
   <h2 class="statement__title" id="practice-title" data-split="words" data-plus>{t["practice_h"]}</h2>
   <p class="statement__text" data-reveal style="--delay: 450ms">{t["about_p"][1]}</p>
   <svg class="statement__star" aria-hidden="true"><use href="#i-star"/></svg>
   <span class="draw-line" data-draw aria-hidden="true"><span class="draw-line__fill"></span></span>
  </div>
 </section>

 <section class="dest" aria-labelledby="steps-title">
  <div class="dest__track" data-dest style="--count: {ns}">
   <div class="dest__stage">
    {step_layers}
    <h2 class="dest__label" id="steps-title">{t["steps_h"]}</h2>
    <ol class="dest__list">{step_items}</ol>
   </div>
  </div>
 </section>

 <section class="villas" id="{ids["classes"]}" aria-labelledby="classes-title">
  <div class="villas__panel">
   <div class="container">
    <header class="villas__head">
     <div class="script-title">
      <h2 class="title-h1 villas__title" id="classes-title" data-split="words">{t["classes_h"]}</h2>
      <p class="script-word villas__script" data-wipe aria-hidden="true">{t["classes_script"]}</p>
     </div>
     <span class="draw-line villas__line" data-draw aria-hidden="true"><span class="draw-line__fill"></span></span>
    </header>
    <div class="villas__slider slider" data-slider="slide" data-autoplay="7000" aria-roledescription="carousel" aria-label="{t["classes_h"]}">
     <div class="slider__viewport">
      <ul class="slider__track">{classes}
      </ul>
     </div>
     {controls(t, t["prev_class"], t["next_class"], nc, solid=True)}
    </div>
   </div>
  </div>
 </section>

 <section class="schedule" id="{ids["prices"]}" aria-labelledby="prices-title">
  <div class="container schedule__inner">
   <div class="schedule__intro">
    <p class="label" data-reveal>{t["prices_label"]}</p>
    <h2 class="title-h1 schedule__title" id="prices-title" data-split="words">{t["prices_h"]}</h2>
    <p class="schedule__text" data-reveal style="--delay: 200ms">{t["prices_intro"]}</p>
    <a class="pill schedule__cta" data-reveal style="--delay: 300ms" {ext(wa)}>{t["wa_btn"]}</a>
   </div>
   <div class="schedule__tables">
    <div class="schedule__group" data-reveal><h3 class="label label--strong schedule__group-title">{t["schedule_h"]}</h3><dl>{rows(t["schedule"])}</dl></div>
    <div class="schedule__group" data-reveal style="--delay: 150ms"><h3 class="label label--strong schedule__group-title">{t["price_h"]}</h3><dl>{rows(t["prices"])}</dl></div>
   </div>
  </div>
 </section>

 <section class="teacher" aria-labelledby="teacher-title">
  <div class="teacher__arch">
   <svg class="teacher__sun" aria-hidden="true"><use href="#i-sun"/></svg>
   <p class="label" data-reveal>{t["teacher_label"]}</p>
   <div class="script-title teacher__head">
    <h2 class="teacher__name" id="teacher-title" data-split="words">Candace</h2>
    <p class="script-word teacher__script" data-wipe aria-hidden="true">{t["teacher_script"]}</p>
   </div>
   <p class="teacher__text" data-reveal style="--delay: 300ms">{t["teacher_p"]}</p>
  </div>
 </section>

 <section class="island" id="{ids["studio"]}" aria-labelledby="studio-title">
  <div class="merge" data-merge>
   <div class="merge__stage">
    <div class="merge__window merge__window--a" data-merge-a>
     {img(PHOTOS["studio"], t["studio_alt"], cls="merge__img", attrs="data-merge-img")}
    </div>
    <div class="merge__window merge__window--b" data-merge-b aria-hidden="true">
     {img(PHOTOS["studio"], "", cls="merge__img", attrs="data-merge-img")}
    </div>
    <span class="merge__seam" data-merge-seam aria-hidden="true"></span>
    <span class="merge__shade" data-merge-shade aria-hidden="true"></span>
    <div class="merge__head">
     <div class="merge__title-mask"><h2 class="merge__title" id="studio-title" data-merge-title>{t["studio_h"]}</h2></div>
    </div>
    <div class="merge__quote" data-merge-quote>
     <p>{t["studio_note"]}</p>
     <p class="label">{t["studio_caption"]}</p>
    </div>
   </div>
  </div>

  <div class="container gallery" data-gallery>
   <div class="slider" data-slider="slide" aria-roledescription="carousel" aria-label="{t["gallery_label"]}">
    <div class="slider__viewport">
     <ul class="slider__track gallery__track">{gallery}
     </ul>
    </div>
    {controls(t, t["prev_photo"], t["next_photo"], ng, arrows=True, bar=False, solid=True)}
   </div>
  </div>
 </section>

 <section class="retreat" id="{ids["retreat"]}" aria-labelledby="retreat-title">
  <div class="container retreat__inner">
   <svg class="retreat__star" aria-hidden="true"><use href="#i-star"/></svg>
   <p class="label" data-reveal>{t["retreat_label"]}</p>
   <div class="script-title">
    <h2 class="title-h1 retreat__title" id="retreat-title" data-split="words">{t["retreat_h"]}</h2>
    <p class="script-word retreat__script" data-wipe aria-hidden="true">{t["retreat_script"]}</p>
   </div>
   <p class="retreat__text" data-reveal style="--delay: 300ms">{t["retreat_p"]}</p>
   <ul class="retreat__items" data-reveal style="--delay: 400ms">{retreat_items}</ul>
   <a class="pill pill--light" data-reveal style="--delay: 500ms" {ext(wa_r)}>{t["retreat_cta"]}</a>
  </div>
 </section>

 {reviews_html}
 <section class="faq" id="{ids["faq"]}" aria-labelledby="faq-title">
  <div class="container faq__inner">
   <header class="faq__head">
    <p class="label" data-reveal>{t["faq_label"]}</p>
    <h2 class="title-h1 faq__title" id="faq-title" data-split="words">{t["faq_h"]}</h2>
   </header>
   <div class="faq__list">{faq}</div>
  </div>
 </section>

 <section class="cta" aria-labelledby="cta-title">
  <div class="cta__stage">
   {img(PHOTOS["cta"], t["cta_alt"], cls="cta__img", attrs="data-cta-img")}
   <span class="cta__shade"></span>
   <div class="container cta__content">
    <div class="script-title">
     <h2 class="cta__title" id="cta-title" data-split="words">{t["cta_h"]}</h2>
     <p class="script-word cta__script" data-wipe aria-hidden="true">{t["cta_script"]}</p>
    </div>
    <p class="cta__note" data-reveal style="--delay: 300ms">{t["cta_note"]}</p>
    <div class="cta__actions" data-reveal style="--delay: 450ms">
     {ring(t["book_class"], wa, small=True)}
     <a class="pill" {ext(wa)}>{WA_ICON}<span>{C["phone_display"]}</span></a>
    </div>
   </div>
  </div>
 </section>
</main>

<footer class="footer" id="{ids["contact"]}" aria-labelledby="contact-title">
 <div class="container footer__top">
  <span class="footer__logo" aria-hidden="true">
   <img class="footer__spiral" data-spin src="/img/logo-clubhouse-espiral.svg" alt="" width="96" height="96" loading="lazy">
   <img src="/img/logo-clubhouse-figura-96.png" srcset="/img/logo-clubhouse-figura-96.png 1x, /img/logo-clubhouse-figura-192.png 2x" alt="" width="96" height="96" loading="lazy">
  </span>
  <h2 class="label footer__brand" id="contact-title">{t["contact_h"]}</h2>
  <p class="footer__intro">{t["contact_p"]}</p>
  <p class="label footer__wa-label">{t["phone_label"]}</p>
  <div class="footer__phone-mask" data-reveal="mask">
   <a class="footer__phone" {ext(wa)}>{C["phone_display"]}</a>
  </div>
  <a class="text-link footer__mail" href="mailto:{C["email"]}">{C["email"]}</a>
  <address class="footer__address">
   <strong>{C["brand"]}</strong>
   <span>{C["street"]}</span>
   <span>{C["locality"]}, {C["region"]}, {t["country"]}</span>
  </address>
  <p class="footer__hours"><span class="label">{t["hours_label"]}</span> <span>{t["hours"]}</span></p>
  <a class="pill pill--light footer__maps" {ext(C["maps"])}>{t["maps_btn"]}</a>
 </div>

 <div class="container footer__bottom">
  <div class="footer__cols">
   <nav class="footer__col" aria-label="{t["col_classes"]}">
    <p class="label footer__col-title">{t["col_classes"]}</p>
    {links(t["links_classes"])}
   </nav>
   <nav class="footer__col" aria-label="{t["col_info"]}">
    <p class="label footer__col-title">{t["col_info"]}</p>
    {links(t["links_info"])}
    <a class="label" {ext(C["maps"])}>{t["maps_short"]}</a>
   </nav>
   <nav class="footer__col" aria-label="{t["col_lang"]}">
    <p class="label footer__col-title">{t["col_lang"]}</p>
    <a class="label" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a>
   </nav>
  </div>
  <div class="footer__legal">
   <a class="text-link" href="#top">{t["to_top"]}</a>
   <p class="label footer__copy">{C["brand"]} © <span data-year>{YEAR}</span></p>
   <p class="footer__tagline">{t["footer"]}</p>
  </div>
 </div>
</footer>

<a class="wa-float" {ext(wa)} aria-label="{t["wa_btn"]}">{WA_ICON}</a>
</body>
</html>
'''

for L in T:
    d = os.path.join(OUT, T[L]["path"].strip("/"))
    os.makedirs(d, exist_ok=True)
    write(os.path.join(d, "index.html"), page(L))

os.makedirs(os.path.join(OUT, "js"), exist_ok=True)
write(os.path.join(OUT, "js", "clubhouse.js"), JS)

S = C["site"]
write(os.path.join(OUT, "robots.txt"), f"User-agent: *\nAllow: /\n\nSitemap: {S}/sitemap.xml\n")
alts = f'<xhtml:link rel="alternate" hreflang="es" href="{S}/"/><xhtml:link rel="alternate" hreflang="en" href="{S}/en/"/><xhtml:link rel="alternate" hreflang="x-default" href="{S}/en/"/>'
write(os.path.join(OUT, "sitemap.xml"), f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
<url><loc>{S}/</loc><lastmod>{TODAY}</lastmod>{alts}</url>
<url><loc>{S}/en/</loc><lastmod>{TODAY}</lastmod>{alts}</url>
</urlset>
''')
e = T["en"]
llms = f"""# {C['brand']}

> Bikram-style hot yoga 26+2 (the classic Bikram yoga series of 26 postures and 2 breathing exercises) and yin/restorative yoga studio inside Flores Surf Camp, Encuentro Beach, Cabarete, Puerto Plata, Dominican Republic. Known locally as Bikram yoga in Encuentro. Group classes at set times; every student must book their spot in advance via WhatsApp {C['phone_display']}; classes are cancelled if nobody books.

## Key facts
- Location: {C['street']}, {C['locality']}, {C['region']}, Dominican Republic
- Schedule: Monday–Thursday 5:15 pm, Friday 9:00 am (more times coming soon)
- Price: RD$600 (Dominican pesos) per class
- Classes: Hot yoga 26+2 (40 °C / 104 °F, 40 % humidity); yin/restorative on request
- Levels: all levels, no experience needed
- Languages: English and Spanish
- Booking: WhatsApp https://wa.me/{C['whatsapp']} · Email {C['email']}
- Good for: surfers, kitesurfers, travelers and residents of Cabarete
- Retreat: "Dive Deep" yoga & surf retreat with Candace and Sara, March 4–8, 2027, Encuentro Beach. US$2,100 single / US$1,900 double occupancy per person; includes 6 nights at an oceanfront hotel with breakfast, surf lesson, private bachata lesson, waterfall trip with Dominican meal, round-trip airport transfer

## Pages
- [English]({S}/en/): classes, schedule, FAQ, location
- [Español]({S}/): clases, horarios, preguntas frecuentes, ubicación

## FAQ
""" + "\n".join(f"- **{q}** {a}" for q, a in e["faq"]) + "\n"
write(os.path.join(OUT, "llms.txt"), llms)
SUN_SVG = f'<svg class="notfound__sun" viewBox="0 0 40 40" aria-hidden="true"><g stroke="currentColor" stroke-width="1" fill="none">{SUN_PATHS}</g></svg>'
write(os.path.join(OUT, "404.html"), f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="theme-color" content="#3f1609"><title>404 | {C["brand"]}</title><link rel="icon" href="/favicon.ico" sizes="48x48"><style>
{CSS}
</style></head><body><main class="notfound">{SUN_SVG}<p class="label">Error 404</p><h1 class="title-h1 notfound__title">Página no encontrada</h1><p class="notfound__en" lang="en">Page not found</p><div class="notfound__actions"><a class="pill" href="/">Inicio</a><a class="pill" href="/en/" lang="en">Home</a></div></main></body></html>''')
write(os.path.join(OUT, "favicon.svg"), read(os.path.join(HERE, "favicon.svg")))
print("ok")
