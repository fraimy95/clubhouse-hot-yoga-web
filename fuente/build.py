# Genera el sitio estático bilingüe. Edita CONFIG y vuelve a correr: python3 build.py <carpeta_salida>
import json, os, sys, urllib.parse, datetime
OUT = sys.argv[1]

CONFIG = {
  "brand": "Clubhouse Hot Yoga",          # como en el logo (dic 2026)
  "site": "https://clubhousehotyoga.com",  # elegido 10 dic 2026
  "whatsapp": "17604214373",
  "phone_display": "+1 (760) 421-4373",
  "phone_schema": "+1-760-421-4373",
  "email": "Candacecoderre3990@gmail.com",
  "street": "Flores Surf Camp, Playa Encuentro",
  "locality": "Cabarete",
  "region": "Puerto Plata",
  "country": "DO",
  "maps": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote("Flores Surf Camp Encuentro Cabarete"),
  "sameAs": [],  # PENDIENTE: Instagram, Facebook, Google Maps
}
C = CONFIG
TODAY = datetime.date.today().isoformat()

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

def P(text):  # marcador visible de dato pendiente
    return f'<mark class="pendiente">[{text}]</mark>'

def img(name, alt, sizes="(min-width: 900px) 50vw, 100vw", eager=False, cls=""):
    w, h = IMG[name]
    srcset = f"/img/{name}-800.webp 800w, /img/{name}-{w}.webp {w}w"
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/{name}-800.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}" {load}>')

T = {
"es": {
 "path": "/", "other": "/en/", "other_lang": "en", "other_label": "English", "locale": "es_DO",
 "title": f"Hot Yoga en Cabarete, Encuentro | {C['brand']}",
 "desc": "Clases de hot yoga 26+2 y yin yoga en Playa Encuentro, Cabarete (República Dominicana). Sala a 40 °C, grupos pequeños y reserva fácil por WhatsApp.",
 "wa_text": "Hola, quiero reservar una clase de hot yoga en Encuentro.",
 "wa_btn": "Reservar por WhatsApp", "wa_short": "WhatsApp",
 "nav": [("#clases","Clases"),("#precios","Horarios y precios"),("#estudio","Estudio"),("#faq","Preguntas"),("#contacto","Ubicación")],
 "hero_kicker": "Playa Encuentro · Cabarete · República Dominicana",
 "h1": "Hot yoga en Cabarete <span>a pasos de las olas de Encuentro</span>",
 "h1_plain": "Hot yoga en Cabarete, a pasos de las olas de Encuentro",
 "hero_p": "Suda, respira y recupera el cuerpo después del surf. Clases de hot yoga 26+2 de lunes a viernes, en grupos pequeños y con reserva por WhatsApp.",
 "hero_cta2": "Ver clases",
 "ben_h": "Lo que el calor hace por tu práctica",
 "benefits": [("wave","Más movilidad para el surf","Caderas, hombros y espalda más sueltos para remar y pararte en la tabla."),("breath","Respiración y calma","Aprendes a mantener la respiración tranquila aunque el cuerpo esté trabajando."),("balance","Fuerza y equilibrio","Las posturas de pie fortalecen piernas y tobillos y afinan el equilibrio."),("leaf","Recuperación","Las clases de yin ayudan a soltar la tensión acumulada después de días intensos.")],
 "steps_h": "Tu primera clase, en 3 pasos",
 "steps": [("Escríbenos por WhatsApp","Te confirmamos horario y cupo del día."),("Ven hidratado","Trae agua, una toalla grande y ropa ligera."),("Practica a tu ritmo","Descansa cuando lo necesites; quedarte en la sala ya es un logro.")],
 "cta_h": "¿Listo para sudar en Encuentro?",
 "cta_p": "Reserva tu clase en un minuto por WhatsApp.",
 "alt_group": "Clase de hot yoga en grupo en Flores Surf Camp, Cabarete",
 "retreat_items": ["Yoga diario", "Clase de surf", "Paseo a caballo", "Clase de bachata", "Playa Preciosa"],
 "alt_bow": "Alumna en postura de arco de pie en una clase de hot yoga en Cabarete",
 "alt_camel": "Alumnos en postura de camello durante una clase de hot yoga en Encuentro",
 "hero_alt": "Clase de hot yoga en grupo en el estudio de madera de Playa Encuentro, Cabarete",
 "facts": [("40 °C","sala caliente con 40 % de humedad"),("26 + 2","posturas y ejercicios de respiración"),("RD$600","por clase, reserva por WhatsApp"),("Todos los niveles","no necesitas experiencia")],
 "about_h": "Una práctica pensada para quien vive (o viaja) en la costa",
 "about_p": [
   "Nuestro estudio está dentro de Flores Surf Camp, en Playa Encuentro, uno de los spots de surf más conocidos del norte de República Dominicana. Es un espacio de madera, con espejos y calefacción, donde practicamos en grupos pequeños para que cada alumno reciba atención.",
   "El hot yoga es un buen complemento para surfistas, kitesurfers y viajeros: trabaja la movilidad de hombros, caderas y espalda, mejora el equilibrio y te enseña a respirar con calma bajo esfuerzo. Muchos alumnos dicen que duermen mejor y se sienten menos rígidos tras unas semanas de práctica.",
 ],
 "classes_h": "Clases",
 "classes": [
   ("hot-yoga-26-postura-silla", "Hot yoga 26+2 (estilo Bikram)", "Postura silla durante una clase de hot yoga 26+2 en Cabarete",
    "Una secuencia fija de 26 posturas y 2 ejercicios de respiración en una sala a 40 °C con 40 % de humedad. Como la serie se repite siempre igual, puedes medir tu progreso clase a clase. Fortalece piernas y espalda, abre la cadera y exige concentración.",
    "Lun–jue 5:15 pm · Vie 9:00 am"),
   ("yin-yoga-cabarete-relajacion", "Yin y yoga restaurativo", "Alumnos en postura de relajación durante una clase de yin yoga en Encuentro",
    "Posturas sostenidas en el suelo, con apoyo y sin prisa. Ideal para días de descanso, para soltar la tensión de hombros y caderas después del surf, o si buscas una práctica suave para bajar el estrés.",
    "Consulta disponibilidad"),
 ],
 "prices_h": "Horarios y precios",
 "prices_intro": "<strong>Reserva obligatoria:</strong> escríbenos por WhatsApp para apartar tu lugar. Si nadie se inscribe, la clase se cancela, así que reserva con tiempo. Pronto añadiremos más horarios.",
 "schedule_h": "Horario",
 "schedule": [("Lunes a jueves", "5:15 pm"), ("Viernes", "9:00 am"), ("Sábado y domingo", "Sin clases por ahora")],
 "prices": [("Clase de hot yoga", "RD$600"), ("Reserva", "Por WhatsApp, antes de la clase")],
 "teacher_h": "Tu instructora",
 "teacher_p": "Candace " + P("PENDIENTE: apellido, certificaciones, años enseñando y foto") + " guía las clases con un enfoque cercano y seguro, corrigiendo cada postura según tu nivel.",
 "studio_h": "El estudio",
 "gallery": [("hot-yoga-encuentro-estudio","Interior del estudio de hot yoga en Encuentro con techo de madera y espejos"),
             ("hot-yoga-cabarete-espejos","Alumnos frente a los espejos del estudio de hot yoga en Cabarete"),
             ("hot-yoga-26-manos-a-pies","Grupo haciendo la postura de manos a pies en la serie 26+2"),
             ("hot-yoga-26-flexion-adelante","Alumnos en flexión hacia adelante en una clase de hot yoga 26+2"),
             ("hot-yoga-cabarete-respiracion","Grupo en la postura silla con calefactores encendidos en el estudio de Cabarete")],
 "retreat_h": "Retiro de yoga y surf en Encuentro",
 "retreat_p": "Una semana para profundizar tu práctica y descubrir la costa norte, con el estudio como base y el mar de Encuentro como telón de fondo. Próximas fechas: " + P("PENDIENTE: fechas y precio del próximo retiro") + ".",
 "retreat_cta": "Quiero información del retiro",
 "reviews_h": "Lo que dicen nuestros alumnos",
 "reviews": P("PENDIENTE: 3–5 reseñas reales con nombre y país (idealmente copiadas de Google Maps)"),
 "faq_h": "Preguntas frecuentes",
 "faq": [
  ("¿Qué es el hot yoga 26+2?", "Es una serie fija de 26 posturas y 2 ejercicios de respiración que se practica en una sala caliente (40 °C y 40 % de humedad). La secuencia es siempre la misma, así que es fácil de seguir y de medir el progreso."),
  ("¿Necesito experiencia para tomar una clase?", "No. Las clases son para todos los niveles. La instructora te da opciones más suaves en cada postura; en tu primera clase lo importante es quedarte en la sala y respirar."),
  ("¿Qué debo llevar?", "Ropa ligera que pueda mojarse, una toalla grande para poner sobre la esterilla, una toalla pequeña y mucha agua. Llega hidratado y evita comer fuerte 2 horas antes."),
  ("¿Dónde está el estudio?", f"Dentro de Flores Surf Camp, en Playa Encuentro, Cabarete, provincia de Puerto Plata, República Dominicana. Está a unos minutos del centro de Cabarete."),
  ("¿Cuál es el horario de clases?", "De lunes a jueves a las 5:15 pm y los viernes a las 9:00 am. Pronto habrá más horarios."),
  ("¿Cómo reservo y por qué es obligatorio?", f"Escríbenos por WhatsApp al {C['phone_display']} para apartar tu lugar. La reserva es obligatoria porque, si nadie se inscribe, la clase se cancela."),
  ("¿Cuánto cuesta una clase?", "Cada clase de hot yoga cuesta RD$600 (pesos dominicanos)."),
  ("¿El hot yoga es bueno para surfistas?", "Sí. Trabaja la flexibilidad de caderas, hombros y espalda, el equilibrio y el control de la respiración, tres cosas que se notan en el agua. También ayuda a recuperar después de sesiones largas de surf."),
  ("¿Hay alguna contraindicación?", "Si estás embarazada, tienes problemas cardíacos, presión arterial alta o una lesión reciente, consulta a tu médico antes y avísanos al reservar. En la sala puedes descansar cuando lo necesites."),
 ],
 "contact_h": "Ubicación y contacto",
 "contact_p": "Estamos en Playa Encuentro, Cabarete. La forma más rápida de reservar es por WhatsApp.",
 "addr_label": "Dirección", "phone_label": "WhatsApp", "email_label": "Correo", "hours_label": "Horario", "hours": "Lun–jue 5:15 pm · Vie 9:00 am (con reserva)",
 "maps_btn": "Cómo llegar (Google Maps)",
 "footer": "Hot yoga y yin yoga en Playa Encuentro, Cabarete, República Dominicana.",
},
"en": {
 "path": "/en/", "other": "/", "other_lang": "es", "other_label": "Español", "locale": "en_US",
 "title": f"Hot Yoga in Cabarete, Encuentro Beach | {C['brand']}",
 "desc": "Hot yoga 26+2 and yin yoga classes at Encuentro Beach, Cabarete, Dominican Republic. Heated room at 40 °C (104 °F), small groups, easy booking on WhatsApp.",
 "wa_text": "Hi, I'd like to book a hot yoga class in Encuentro.",
 "wa_btn": "Book on WhatsApp", "wa_short": "WhatsApp",
 "nav": [("#classes","Classes"),("#prices","Schedule & prices"),("#studio","Studio"),("#faq","FAQ"),("#contact","Location")],
 "hero_kicker": "Encuentro Beach · Cabarete · Dominican Republic",
 "h1": "Hot yoga in Cabarete <span>steps from the Encuentro surf break</span>",
 "h1_plain": "Hot yoga in Cabarete, steps from the Encuentro surf break",
 "hero_p": "Sweat, breathe and reset your body after a surf session. Hot yoga 26+2 Monday to Friday, in small groups, booked on WhatsApp.",
 "hero_cta2": "See classes",
 "ben_h": "What the heat does for your practice",
 "benefits": [("wave","Mobility for surfing","Looser hips, shoulders and back for paddling and popping up."),("breath","Breath & calm","Learn to keep your breath steady while your body works hard."),("balance","Strength & balance","Standing postures build leg and ankle strength and sharpen balance."),("leaf","Recovery","Yin classes help release the tension from long, active days.")],
 "steps_h": "Your first class in 3 steps",
 "steps": [("Message us on WhatsApp","We'll confirm today's time and your spot."),("Come hydrated","Bring water, a large towel and light clothes."),("Go at your own pace","Rest whenever you need; staying in the room is already a win.")],
 "cta_h": "Ready to sweat in Encuentro?",
 "cta_p": "Book your class in a minute on WhatsApp.",
 "alt_group": "Group hot yoga class at Flores Surf Camp, Cabarete",
 "retreat_items": ["Daily yoga", "Surf lesson", "Horseback ride", "Bachata class", "Playa Preciosa"],
 "alt_bow": "Student in standing bow pose during a hot yoga class in Cabarete",
 "alt_camel": "Students in camel pose during a hot yoga class in Encuentro",
 "hero_alt": "Group hot yoga class in the wooden studio at Encuentro Beach, Cabarete",
 "facts": [("104 °F","40 °C heated room, 40 % humidity"),("26 + 2","postures and breathing exercises"),("RD$600","per class, book on WhatsApp"),("All levels","no experience needed")],
 "about_h": "A practice made for people who live (or travel) by the ocean",
 "about_p": [
   "Our studio sits inside Flores Surf Camp at Encuentro Beach, one of the best-known surf spots on the north coast of the Dominican Republic. It's a heated, mirrored wooden room where we keep groups small so every student gets real attention.",
   "Hot yoga pairs well with surfing, kitesurfing and travel: it opens up the shoulders, hips and back, sharpens balance and teaches you to stay calm and breathe under effort. Many students tell us they sleep better and feel less stiff after a few weeks.",
 ],
 "classes_h": "Classes",
 "classes": [
   ("hot-yoga-26-postura-silla", "Hot yoga 26+2 (Bikram-style)", "Students in chair pose during a hot yoga 26+2 class in Cabarete",
    "A set sequence of 26 postures and 2 breathing exercises in a room heated to 40 °C (104 °F) with 40 % humidity. Because the series never changes, you can track your progress class after class. It builds leg and back strength, opens the hips and demands focus.",
    "Mon–Thu 5:15 pm · Fri 9:00 am"),
   ("yin-yoga-cabarete-relajacion", "Yin & restorative yoga", "Students resting on their mats during a yin yoga class in Encuentro",
    "Long, supported floor postures with no rush. Great for rest days, for releasing tight hips and shoulders after surfing, or whenever you want a gentle practice to unwind.",
    "Ask for availability"),
 ],
 "prices_h": "Schedule & prices",
 "prices_intro": "<strong>Booking required:</strong> message us on WhatsApp to save your spot. If nobody signs up, the class is cancelled, so book ahead. More class times coming soon.",
 "schedule_h": "Schedule",
 "schedule": [("Monday to Thursday", "5:15 pm"), ("Friday", "9:00 am"), ("Saturday & Sunday", "No classes for now")],
 "prices": [("Hot yoga class", "RD$600"), ("Booking", "On WhatsApp, before class")],
 "teacher_h": "Your teacher",
 "teacher_p": "Candace " + P("PENDING: last name, certifications, years teaching and photo") + " leads every class with a warm, safety-first approach, adjusting each posture to your level.",
 "studio_h": "The studio",
 "gallery": [("hot-yoga-encuentro-estudio","Inside the hot yoga studio in Encuentro with a wooden ceiling and mirrors"),
             ("hot-yoga-cabarete-espejos","Students in front of the mirrors at the hot yoga studio in Cabarete"),
             ("hot-yoga-26-manos-a-pies","Group in hands-to-feet pose from the 26+2 series"),
             ("hot-yoga-26-flexion-adelante","Students folding forward in a hot yoga 26+2 class"),
             ("hot-yoga-cabarete-respiracion","Group in chair pose with the heaters on at the Cabarete studio")],
 "retreat_h": "Yoga & surf retreat in Encuentro",
 "retreat_p": "A week to deepen your practice and explore the north coast, with the studio as your base and the Encuentro surf as your backdrop. Next dates: " + P("PENDING: next retreat dates and price") + ".",
 "retreat_cta": "Ask about the retreat",
 "reviews_h": "What our students say",
 "reviews": P("PENDING: 3–5 real reviews with name and country (ideally from Google Maps)"),
 "faq_h": "Frequently asked questions",
 "faq": [
  ("What is hot yoga 26+2?", "It's a set series of 26 postures and 2 breathing exercises practiced in a heated room (40 °C / 104 °F, 40 % humidity). The sequence is always the same, so it's easy to follow and to measure your progress."),
  ("Do I need yoga experience?", "No. Classes are for all levels. The teacher offers easier options for every posture; in your first class the goal is simply to stay in the room and keep breathing."),
  ("What should I bring?", "Light clothes you don't mind soaking, a large towel for your mat, a small towel and plenty of water. Arrive hydrated and avoid a heavy meal 2 hours before class."),
  ("Where is the studio?", "Inside Flores Surf Camp at Encuentro Beach, Cabarete, Puerto Plata province, Dominican Republic, a few minutes from downtown Cabarete."),
  ("What are the class times?", "Monday to Thursday at 5:15 pm and Friday at 9:00 am. More times are coming soon."),
  ("How do I book, and why is booking required?", f"Message us on WhatsApp at {C['phone_display']} to save your spot. Booking is required because a class is cancelled if nobody signs up."),
  ("How much is a class?", "Each hot yoga class is RD$600 (Dominican pesos)."),
  ("Is hot yoga good for surfers?", "Yes. It works hip, shoulder and back mobility, balance and breath control, all of which you feel in the water. It's also a great way to recover after long surf sessions."),
  ("Is hot yoga safe for everyone?", "If you're pregnant, have a heart condition, high blood pressure or a recent injury, check with your doctor first and let us know when you book. You can rest in the room whenever you need to."),
 ],
 "contact_h": "Location & contact",
 "contact_p": "We're at Encuentro Beach, Cabarete. The fastest way to book is WhatsApp.",
 "addr_label": "Address", "phone_label": "WhatsApp", "email_label": "Email", "hours_label": "Hours", "hours": "Mon–Thu 5:15 pm · Fri 9:00 am (booking required)",
 "maps_btn": "Get directions (Google Maps)",
 "footer": "Hot yoga and yin yoga at Encuentro Beach, Cabarete, Dominican Republic.",
}}

CSS = open(os.path.join(os.path.dirname(__file__), "styles.css")).read()

WA_ICON = '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3Z"/></svg>'

ICONS = {
 "wave": '<path d="M2 15c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 19c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M7 9a5 5 0 0 1 10 0"/>',
 "breath": '<path d="M4 8h10a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M5 16h6"/>',
 "balance": '<circle cx="12" cy="4" r="2"/><path d="M12 7v7l-3 7M12 14l3 7M6 10l6-2 6 2"/>',
 "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15M5 19l7-7"/>',
}
def icon(k): return f'<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

def schema(L, t):
    url = C["site"] + t["path"]
    biz = {
      "@type": "ExerciseGym", "@id": C["site"] + "/#business", "name": C["brand"], "logo": C["site"] + "/img/logo-clubhouse-800.png",
      "description": t["desc"], "url": url, "image": C["site"] + "/img/og-hot-yoga-cabarete.jpg",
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
          "itemOffered": {"@type": "Service", "name": t["classes"][0][1], "description": t["classes"][0][3]}}]
        + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": c[1], "description": c[3]}} for c in t["classes"][1:]],
      "potentialAction": {"@type": "ReserveAction", "target": f"https://wa.me/{C['whatsapp']}"},
    }
    if C["sameAs"]: biz["sameAs"] = C["sameAs"]
    faq = {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": L,
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    web = {"@type": "WebPage", "@id": url, "url": url, "name": t["title"], "headline": t["h1_plain"], "inLanguage": L,
           "about": {"@id": C["site"] + "/#business"}, "dateModified": TODAY,
           "primaryImageOfPage": C["site"] + "/img/og-hot-yoga-cabarete.jpg"}
    return json.dumps({"@context": "https://schema.org", "@graph": [biz, web, faq]}, ensure_ascii=False, indent=1)

SPIN_JS = '''<script>{const m=matchMedia("(prefers-reduced-motion: reduce)");if(!m.matches&&!(window.CSS&&CSS.supports("animation-timeline: scroll()"))){const el=document.querySelector(".spin");let q=false;const f=()=>{q=false;const h=document.documentElement.scrollHeight-innerHeight;el.style.transform="rotate("+(h>0?scrollY/h*720:0)+"deg)"};addEventListener("scroll",()=>{if(!q){q=true;requestAnimationFrame(f)}},{passive:true})}}</script>'''

def page(L):
    t = T[L]; url = C["site"] + t["path"]
    wa = f"https://wa.me/{C['whatsapp']}?text=" + urllib.parse.quote(t["wa_text"])
    wa_r = f"https://wa.me/{C['whatsapp']}?text=" + urllib.parse.quote(t["retreat_cta"] + " – " + C["brand"])
    ids = [n[0][1:] for n in t["nav"]]
    nav = "".join(f'<a href="{h}">{lbl}</a>' for h, lbl in t["nav"])
    facts = "".join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in t["facts"])
    about = "".join(f"<p>{p}</p>" for p in t["about_p"])
    classes = "".join(f'''<article class="card reveal">{img(n, alt, "(min-width: 900px) 45vw, 100vw")}<div class="card-body"><p class="tag">{when}</p><h3>{h}</h3><p>{d}</p></div></article>''' for n, h, alt, d, when in t["classes"])
    sched = "".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in t["schedule"])
    prices = "".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in t["prices"])
    gallery = "".join(f"<figure>{img(n, alt, '(min-width: 900px) 33vw, 50vw')}</figure>" for n, alt in t["gallery"])
    bens = "".join(f'<li class="reveal"><span class="ico">{icon(k)}</span><h3>{h}</h3><p>{d}</p></li>' for k, h, d in t["benefits"])
    steps = "".join(f'<li class="reveal"><b>{i+1}</b><h3>{h}</h3><p>{d}</p></li>' for i, (h, d) in enumerate(t["steps"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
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
<meta name="theme-color" content="#752b15">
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
<link rel="preload" as="font" type="font/woff2" href="/fonts/inter-display-700-latin.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/fonts/inter-400-latin.woff2" crossorigin>
<link rel="preload" as="image" href="/img/hot-yoga-cabarete-clase-800.webp" imagesrcset="/img/hot-yoga-cabarete-clase-800.webp 800w, /img/hot-yoga-cabarete-clase-1280.webp 1280w" imagesizes="100vw" fetchpriority="high">
<style>{CSS}</style>
<script type="application/ld+json">
{schema(L, t)}
</script>
</head>
<body>
<a class="skip" href="#main">{"Saltar al contenido" if L=="es" else "Skip to content"}</a>
<header class="top">
 <a class="logo" href="{t["path"]}" aria-label="{C["brand"]} Encuentro"><span class="logo-mark" aria-hidden="true"><img class="spin" src="/img/logo-clubhouse-espiral.svg" alt="" width="48" height="48"><img src="/img/logo-clubhouse-figura-96.png" srcset="/img/logo-clubhouse-figura-96.png 1x, /img/logo-clubhouse-figura-192.png 2x" alt="" width="48" height="48"></span><span>Clubhouse<small>Hot Yoga<i> · Encuentro</i></small></span></a>
 <nav aria-label="{"Principal" if L=="es" else "Main"}">{nav}</nav>
 <div class="top-actions">
  <a class="lang" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a>
  <a class="btn btn-wa btn-sm" href="{wa}" rel="noopener" target="_blank">{WA_ICON}<span>{t["wa_short"]}</span></a>
 </div>
</header>
<main id="main">
<section class="hero">
 {img("hot-yoga-cabarete-clase", t["hero_alt"], "100vw", eager=True, cls="hero-img")}
 <div class="temp" aria-hidden="true"><div><b>40°</b><span>{"sala caliente" if L=="es" else "heated room"}</span></div></div>
 <div class="hero-in">
  <p class="kicker">{t["hero_kicker"]}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{t["hero_p"]}</p>
  <div class="ctas"><a class="btn btn-wa" href="{wa}" rel="noopener" target="_blank">{WA_ICON}<span>{t["wa_btn"]}</span></a>
  <a class="btn btn-ghost" href="#{ids[0]}">{t["hero_cta2"]}</a></div>
 </div>
</section>
<ul class="facts">{facts}</ul>
<section class="wrap split">
 <div><span class="eyebrow">{"El estudio" if L=="es" else "The studio"}</span><h2>{t["about_h"]}</h2>{about}</div>
 <div class="photo">{img("hot-yoga-cabarete-arco-de-pie", t["alt_bow"])}</div>
</section>
<section class="wrap bens-wrap"><h2 class="center">{t["ben_h"]}</h2><ul class="bens">{bens}</ul></section>
<section id="{ids[0]}" class="wrap"><span class="eyebrow">{"Elige tu práctica" if L=="es" else "Pick your practice"}</span><h2>{t["classes_h"]}</h2><div class="cards">{classes}</div></section>
<svg class="wave wave-sea" viewBox="0 0 1440 48" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 48h1440V20c-120 14-240 22-360 14S840 0 720 0 480 26 360 32 120 30 0 16Z"/></svg>
<section id="{ids[1]}" class="band sea"><div class="wrap">
 <h2>{t["prices_h"]}</h2><p>{t["prices_intro"]}</p>
 <div class="two"><div class="box"><h3>{t["schedule_h"]}</h3><ul class="rows">{sched}</ul></div>
 <div class="box"><h3>{t["prices_h"].split(" ")[-1].capitalize() if L=="es" else "Prices"}</h3><ul class="rows">{prices}</ul></div></div>
 <a class="btn btn-wa" href="{wa}" rel="noopener" target="_blank">{WA_ICON}<span>{t["wa_btn"]}</span></a>
</div></section>
<section class="wrap split">
 <div class="photo">{img("hot-yoga-cabarete-camello", t["alt_camel"])}</div>
 <div class="teacher"><span class="eyebrow">{"Instructora" if L=="es" else "Teacher"}</span><h2>{t["teacher_h"]}</h2><p>{t["teacher_p"]}</p></div>
</section>
<section id="{ids[2]}" class="wrap"><h2>{t["studio_h"]}</h2><div class="gallery">{gallery}</div></section>
<svg class="wave wave-sea" viewBox="0 0 1440 48" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 48h1440V16c-140 18-280 26-420 16S760 2 620 4 300 34 160 34 40 26 0 20Z"/></svg>
<section class="band sea"><div class="wrap retreat">
 <div><span class="eyebrow">{"Retiro" if L=="es" else "Retreat"}</span><h2>{t["retreat_h"]}</h2><p>{t["retreat_p"]}</p>
 <ul>{"".join(f"<li>{x}</li>" for x in t["retreat_items"])}</ul>
 <a class="btn btn-wa" href="{wa_r}" rel="noopener" target="_blank">{WA_ICON}<span>{t["retreat_cta"]}</span></a></div>
 {img("hot-yoga-cabarete-grupo", t["alt_group"], "(min-width: 900px) 40vw, 100vw")}
</div></section>
<section class="wrap"><h2 class="center">{t["steps_h"]}</h2><ol class="steps">{steps}</ol></section>
<section class="wrap narrow"><h2>{t["reviews_h"]}</h2><div class="quote"><p>{t["reviews"]}</p></div></section>
<section id="{ids[3]}" class="wrap narrow faq"><h2>{t["faq_h"]}</h2>{faq}</section>
<svg class="wave wave-sand" viewBox="0 0 1440 48" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 48h1440V20c-120 14-240 22-360 14S840 0 720 0 480 26 360 32 120 30 0 16Z"/></svg>
<section id="{ids[4]}" class="band"><div class="wrap narrow">
 <h2>{t["contact_h"]}</h2><p>{t["contact_p"]}</p>
 <address class="nap">
  <p><strong>{C["brand"]}</strong></p>
  <p><span>{t["addr_label"]}:</span> {C["street"]}, {C["locality"]}, Puerto Plata, {"República Dominicana" if L=="es" else "Dominican Republic"}</p>
  <p><span>{t["phone_label"]}:</span> <a href="{wa}" rel="noopener" target="_blank">{C["phone_display"]}</a></p>
  <p><span>{t["email_label"]}:</span> <a href="mailto:{C["email"]}">{C["email"]}</a></p>
  <p><span>{t["hours_label"]}:</span> {t["hours"]}</p>
 </address>
 <div class="ctas"><a class="btn btn-wa" href="{wa}" rel="noopener" target="_blank">{WA_ICON}<span>{t["wa_btn"]}</span></a>
 <a class="btn btn-ghost dark-text" href="{C["maps"]}" rel="noopener" target="_blank">{t["maps_btn"]}</a></div>
</div></section>
<section class="cta-band">
 {img("hot-yoga-cabarete-respiracion", t["alt_group"], "100vw", cls="cta-img")}
 <div class="cta-in"><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p><a class="btn btn-wa" href="{wa}" rel="noopener" target="_blank">{WA_ICON}<span>{t["wa_btn"]}</span></a></div>
</section>
</main>
<footer class="foot"><div class="wrap"><p><strong>{C["brand"]}</strong> · {t["footer"]}</p>
<p><a href="{t["other"]}" hreflang="{t["other_lang"]}">{t["other_label"]}</a> · © {datetime.date.today().year}</p></div></footer>
<a class="wa-float" href="{wa}" rel="noopener" target="_blank" aria-label="{t["wa_btn"]}">{WA_ICON}</a>
{SPIN_JS}
</body>
</html>
'''

for L in T:
    d = os.path.join(OUT, T[L]["path"].strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(L))

S = C["site"]
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {S}/sitemap.xml\n")
alts = f'<xhtml:link rel="alternate" hreflang="es" href="{S}/"/><xhtml:link rel="alternate" hreflang="en" href="{S}/en/"/><xhtml:link rel="alternate" hreflang="x-default" href="{S}/en/"/>'
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
<url><loc>{S}/</loc><lastmod>{TODAY}</lastmod>{alts}</url>
<url><loc>{S}/en/</loc><lastmod>{TODAY}</lastmod>{alts}</url>
</urlset>
''')
e = T["en"]
llms = f"""# {C['brand']}

> Hot yoga 26+2 (Bikram-style) and yin/restorative yoga studio inside Flores Surf Camp, Encuentro Beach, Cabarete, Puerto Plata, Dominican Republic. Classes by reservation only via WhatsApp {C['phone_display']}; classes are cancelled if nobody books.

## Key facts
- Location: {C['street']}, {C['locality']}, {C['region']}, Dominican Republic
- Schedule: Monday–Thursday 5:15 pm, Friday 9:00 am (more times coming soon)
- Price: RD$600 (Dominican pesos) per class
- Classes: Hot yoga 26+2 (40 °C / 104 °F, 40 % humidity); yin/restorative on request
- Levels: all levels, no experience needed
- Languages: English and Spanish
- Booking: WhatsApp https://wa.me/{C['whatsapp']} · Email {C['email']}
- Good for: surfers, kitesurfers, travelers and residents of Cabarete

## Pages
- [English]({S}/en/): classes, schedule, FAQ, location
- [Español]({S}/): clases, horarios, preguntas frecuentes, ubicación

## FAQ
""" + "\n".join(f"- **{q}** {a}" for q, a in e["faq"]) + "\n"
open(os.path.join(OUT, "llms.txt"), "w").write(llms)
open(os.path.join(OUT, "404.html"), "w").write(f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>404 | {C["brand"]}</title><style>{CSS}</style></head><body><main class="wrap narrow" style="padding:4rem 1rem"><h1>Página no encontrada · Page not found</h1><p><a class="btn btn-wa" href="/">Inicio</a> <a class="btn btn-ghost dark-text" href="/en/">Home</a></p></main></body></html>')
open(os.path.join(OUT, "favicon.svg"), "w").write(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "favicon.svg")).read())
print("ok")
