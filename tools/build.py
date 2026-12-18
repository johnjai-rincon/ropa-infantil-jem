#!/usr/bin/env python3
"""Genera index.html, sitemap.xml, robots.txt y llms.txt a partir de UNA sola fuente de datos.

Uso:  python tools/build.py [https://dominio-final.com]
El HTML resultante es estatico: no hay paso de build en Vercel, se sube lo generado.
Asi el HTML visible, la tabla, las FAQ y el JSON-LD nunca se desalinean.
"""
import json, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = (sys.argv[1] if len(sys.argv) > 1 else "https://ropa-infantil-jem.vercel.app").rstrip("/")
UPDATED = "2026-12-17"
UPDATED_TXT = "17 de diciembre de 2026"
TEL = "573138558113"
TEL_VIS = "313 855 8113"
EMAIL = "andreamarcelars@gmail.com"
DIMS = json.loads((ROOT / "tools" / "dims.json").read_text())

TALLAS_2_8 = ["2", "3", "4", "5", "6", "7", "8"]
TALLAS_BEBE = ["0/3", "3/6", "6/9", "9/12"]

CATS = [
    dict(id="chaquetas", slug="chaqueta-impermeable", pref="CH", nombre="Chaquetas impermeables",
         corto="Chaquetas", icono="☔", color="#CFE8F5", precio=65000, tallas=TALLAS_2_8,
         tallas_txt="2 a 8", unidad="años",
         desc="¡Que la lluvia no detenga sus aventuras! Chaquetas con capota y forro suave, con el estilo que les encanta.",
         modelos=[
             ("Chaqueta verde oscuro con capota de dinosaurio", [], "Niño sonriendo con chaqueta impermeable verde oscuro, capota con picos de dinosaurio y forro blanco suave"),
             ("Chaqueta roja con osito marinero", [], "Niño con chaqueta impermeable roja con capota forrada y osito marinero bordado"),
             ("Chaqueta con orejas de oso", ["Azul", "Mostaza"], "Dos niños con chaquetas impermeables con capota de orejas de oso, una azul y otra mostaza"),
             ("Chaqueta azul oscuro con osito", [], "Chaqueta impermeable azul oscuro con osito de felpa bordado, colgada en un perchero"),
             ("Chaqueta turquesa con capota", [], "Niña bajo la lluvia con chaqueta impermeable turquesa con capota y puños forrados"),
             ("Chaqueta azul oscuro con dinosaurios", [], "Niño con chaqueta impermeable azul oscuro con dinosaurios bordados y capota forrada"),
             ("Chaqueta roja con león", [], "Niño con chaqueta impermeable roja con león bordado y forro blanco suave"),
             ("Chaqueta rosada estilo princesa", [], "Niña con chaqueta impermeable rosada con capota y bordado de bailarina, vista de frente y de espalda"),
         ]),
    dict(id="abrigos", slug="abrigo-pana-dril", pref="AB", nombre="Abrigos en pana y dril",
         corto="Abrigos", icono="🧥", color="#E4D9F5", precio=70000, tallas=TALLAS_2_8,
         tallas_txt="2 a 8", unidad="años",
         desc="Estilo, abrigo y durabilidad en una sola prenda. Abrigos en pana y dril con diseños bordados.",
         modelos=[
             ("Abrigo crema con capota", [], "Niña con abrigo crema de pana con capota forrada y bordado de mariposas"),
             ("Abrigo con dinosaurio", ["Beige", "Azul"], "Niño con abrigo beige con capota y dinosaurio rojo bordado en la espalda"),
             ("Chaqueta azul de dril bordada", [], "Niña con chaqueta azul de dril con flores bordadas y moño rojo, con bolsas JEM"),
             ("Abrigo azul de pana", [], "Niño con abrigo azul oscuro de pana con capota forrada, botones de madera y bolsillos"),
             ("Abrigo beige a rayas", [], "Abrigo beige a rayas con volantes y flores bordadas"),
         ]),
    dict(id="camisas", slug="camisa-nina", pref="CA", nombre="Camisas para niña",
         corto="Camisas", icono="🌸", color="#F8D7E3", precio=50000, tallas=TALLAS_2_8,
         tallas_txt="2 a 8", unidad="años",
         desc="El toque dulce y versátil que su clóset necesita. Perfectas con jeans, faldas o leggings.",
         modelos=[
             ("Camisa a rayas con bolsillo", ["Verde raya", "Azul raya", "Rosado raya"], "Niñas con camisas a rayas con bolsillo blanco y flores bordadas en verde, azul y rosado"),
             ("Camisa floral con bordado de bicicleta", ["Durazno", "Lila"], "Dos niñas con camisas florales con bicicleta bordada, una durazno y otra lila"),
             ("Camisa de corazones", ["Rosada", "Lila"], "Dos niñas con camisas de corazones, una rosada a rayas y otra lila"),
         ]),
    dict(id="batas", slug="bata-nina", pref="BA", nombre="Batas para niña",
         corto="Batas", icono="🎀", color="#FFF1C9", precio=65000, tallas=TALLAS_2_8,
         tallas_txt="2 a 8", unidad="años",
         desc="Suavidad y ternura para cada momento del día. Ideales para estar en casa o salir a disfrutar.",
         modelos=[
             ("Bata floral con moño", ["Rosada", "Azul", "Verde"], "Niña con bata rosada de flores con moño grande; al fondo, la misma bata en azul y verde"),
         ]),
    dict(id="esquimales", slug="esquimal-bebe", pref="ES", nombre="Esquimales para bebé",
         corto="Esquimales", icono="🧸", color="#D5EFE2", precio=60000, tallas=TALLAS_BEBE,
         tallas_txt="0/3, 3/6, 6/9 y 9/12", unidad="meses",
         desc="Mantén a tu bebé calientito, cómodo y protegido. Un básico imprescindible en su primer año.",
         modelos=[
             ("Esquimal azul con capota de osito", ["Modelo niño", "Modelo niña"], "Dos bebés con esquimal azul claro con capota de orejas, bordado de conejo gris en niño y en niña"),
             ("Esquimal azul oscuro con conejo", [], "Bebé con esquimal azul oscuro con conejo bordado y capota con orejitas, vista de frente y de espalda"),
         ]),
]

def money(n):
    return "$" + f"{n:,}".replace(",", ".")

def esc(s):
    return html.escape(s, quote=True)

products = []
for c in CATS:
    for i, (nom, cols, alt) in enumerate(c["modelos"], 1):
        products.append(dict(cat=c, ref=f"{c['pref']}-{i:02d}", nombre=nom, colores=cols, alt=alt,
                             base=f"{c['slug']}-{i:02d}"))

FAQ = [
    ("¿Qué prendas vende JEM Moda Infantil y cuánto cuestan?",
     "Chaquetas impermeables $65.000, abrigos en pana y dril $70.000, camisas para niña $50.000, batas para niña $65.000 y esquimales para bebé $60.000. Precios en pesos colombianos (COP)."),
    ("¿Qué tallas hay disponibles?",
     "Chaquetas, abrigos, camisas y batas en tallas 2 a 8. Los esquimales para bebé vienen en tallas 0/3, 3/6, 6/9 y 9/12 meses."),
    ("¿Hacen envíos a Bogotá y Soacha?",
     "Sí. Hacemos envíos a Bogotá y Soacha."),
    ("¿Cómo se paga el pedido?",
     "Puedes pagar por transferencia o contra entrega. Los precios publicados son los de pago por transferencia. Con pago contra entrega el valor final varía según el cobro de entrega y las políticas de la empresa de envíos; te lo confirmamos por WhatsApp antes de despachar."),
    ("¿Quién asume el costo de la entrega?",
     "El cliente asume el costo de la entrega, que depende de si estás en Bogotá o en Soacha. Te lo confirmamos por WhatsApp."),
    ("¿Cómo hago un pedido?",
     "Elige la prenda, la talla y el color si aplica, y pulsa «Agregar». Abre tu pedido, escribe tu nombre, barrio y ciudad, y envía el mensaje por WhatsApp al " + TEL_VIS + ". Te confirmamos por ese mismo chat."),
    ("¿Cuánto tarda la entrega?",
     "Entre 1 y 5 días, según la disponibilidad de talla y color. Te confirmamos el tiempo por WhatsApp."),
    ("¿Puedo cambiar una prenda por talla o color?",
     "Sí. Puedes pedir el cambio por talla o color dentro de los 5 días hábiles siguientes a la entrega, sujeto a disponibilidad. Escríbenos por WhatsApp al " + TEL_VIS + " o a " + EMAIL + "."),
    ("¿Puedo retractarme de mi compra?",
     "Sí. Según el Estatuto del Consumidor (Ley 1480 de 2011, artículo 47), en compras a distancia puedes retractarte dentro de los 5 días hábiles siguientes a la entrega, con las excepciones que establece la ley. Te devolvemos el dinero en un plazo máximo de 30 días calendario desde que ejerces el derecho."),
    ("¿Las prendas tienen garantía?",
     "Sí. Aplica la garantía legal de la Ley 1480 de 2011 por defectos de la prenda. Escríbenos con tu número de pedido y una foto del problema."),
]

INTRO = ("JEM Moda Infantil vende ropa infantil para niñas y niños, desde bebés de 0 meses hasta los 8 años: "
         "chaquetas impermeables, abrigos en pana y dril, camisas, batas y esquimales. Hacemos envíos a Bogotá y "
         "Soacha, con pago por transferencia o contra entrega. Elige tus prendas, escoge la talla y envía tu pedido por WhatsApp.")
assert 40 <= len(INTRO.split()) <= 60, len(INTRO.split())

TITLE = "Ropa infantil en Soacha y Bogotá | JEM Moda Infantil"
DESC = ("Catálogo de ropa infantil JEM: chaquetas, abrigos, camisas, batas y esquimales de bebé. "
        "Tallas 0 meses a 8 años. Envíos a Bogotá y Soacha, pago por transferencia o contra entrega.")


def card(p):
    c = p["cat"]
    th = p["base"] + "-thumb"; lg = p["base"] + "-large"
    tw, thh = DIMS[th]
    colores = "|".join(p["colores"])
    return f'''
        <li class="card scroll-animate" data-ref="{p['ref']}" data-nombre="{esc(p['nombre'])}" data-cat="{esc(c['nombre'])}" data-precio="{c['precio']}" data-tallas="{','.join(c['tallas'])}" data-unidad="{c['unidad']}" data-colores="{esc(colores)}" data-large="fotos/{lg}.webp" data-alt="{esc(p['alt'])}">
          <div class="foto-w"><button type="button" class="foto" aria-label="Ver foto grande: {esc(p['nombre'])}">
            <img src="fotos/{th}.webp" width="{tw}" height="{thh}" alt="{esc(p['alt'])}" loading="lazy" decoding="async">
          </button><span class="precio-tag" aria-hidden="true">{money(c['precio'])}</span></div>
          <h3>{esc(p['nombre'])}</h3>
          <p class="ref">Ref. {p['ref']} · {money(c['precio'])}</p>
          <div class="opciones"></div>
        </li>'''


def section(c):
    cards = "".join(card(p) for p in products if p["cat"] is c)
    return f'''
    <section class="cat" id="{c['id']}" style="--c:{c['color']}" aria-labelledby="h-{c['id']}">
      <div class="cab">
        <span class="icono" aria-hidden="true">{c['icono']}</span>
        <div>
          <h2 id="h-{c['id']}">{esc(c['nombre'])}</h2>
          <p class="precio"><strong>{money(c['precio'])}</strong> · Tallas {c['tallas_txt']} {c['unidad']}</p>
        </div>
      </div>
      <p class="desc">{esc(c['desc'])}</p>
      <ul class="grid">{cards}
      </ul>
    </section>'''


nav = "".join(f'<a href="#{c["id"]}" style="--c:{c["color"]}"><span aria-hidden="true">{c["icono"]}</span> {c["corto"]}</a>' for c in CATS)
secs = "".join(section(c) for c in CATS)
rows = "".join(
    f'<tr><th scope="row">{esc(c["nombre"])}</th><td>{money(c["precio"])}</td><td>{c["tallas_txt"]} {c["unidad"]}</td></tr>'
    for c in CATS)
POLITICAS = [
    ("Entregas", [
        "Hacemos envíos a Bogotá y Soacha. El tiempo de entrega es de 1 a 5 días, según la disponibilidad de talla y color; te lo confirmamos por WhatsApp.",
        "Los precios publicados son para pago por transferencia. Con pago contra entrega el valor final varía según el cobro de entrega y las políticas de la empresa de envíos. El costo de la entrega lo asume el cliente según su zona (Bogotá o Soacha)."]),
    ("Cambios por talla o color", [
        "Aceptamos cambios por talla o color dentro de los 5 días hábiles siguientes a la entrega, sujeto a disponibilidad de la talla o el color solicitado.",
        "Para solicitarlo, escríbenos por WhatsApp al " + TEL_VIS + " o a " + EMAIL + " con tu número de pedido."]),
    ("Derecho de retracto y reembolso", [
        "Conforme al artículo 47 de la Ley 1480 de 2011 (Estatuto del Consumidor), en compras a distancia puedes retractarte dentro de los 5 días hábiles siguientes a la entrega, con las excepciones que establece la ley. Debes devolver la prenda por los mismos medios y en las mismas condiciones en que la recibiste, y los costos de transporte de la devolución los asume el cliente.",
        "Si ejerces el retracto, te devolvemos el dinero en un plazo máximo de 30 días calendario contados desde el momento en que lo ejerces."]),
    ("Garantía", [
        "Las prendas tienen la garantía legal que establece la Ley 1480 de 2011 por defectos. Para reclamarla, escríbenos con tu número de pedido y una foto del problema."]),
    ("Tratamiento de datos personales", [
        "El responsable del tratamiento es JEM Moda Infantil (contacto: " + EMAIL + " · WhatsApp " + TEL_VIS + ").",
        "Al hacer un pedido te pedimos tu nombre, barrio y ciudad, que viajan en el mensaje de WhatsApp. Los usamos solo para gestionar tu pedido y la entrega. Tu navegador guarda el carrito y esos datos en tu propio dispositivo para que no tengas que escribirlos de nuevo; no los enviamos a ningún servidor.",
        "Al enviar tu pedido autorizas este uso. Puedes conocer, actualizar, rectificar o pedir la supresión de tus datos escribiendo a " + EMAIL + ". Conforme a la Ley 1581 de 2012."]),
]
pol_html = "".join(f'<div class="pol"><h3>{esc(t)}</h3>' + "".join(f"<p>{esc(x)}</p>" for x in ps) + "</div>" for t, ps in POLITICAS)
faq_html = "".join(f'<div class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in FAQ)

ld = [
    {"@type": "OnlineStore", "@id": SITE + "/#tienda", "name": "JEM Moda Infantil", "url": SITE + "/",
     "description": DESC, "telephone": "+" + TEL, "email": EMAIL, "image": SITE + "/fotos/jem-moda-infantil-og.jpg",
     "areaServed": [{"@type": "City", "name": "Bogotá"}, {"@type": "City", "name": "Soacha"}],
     "contactPoint": {"@type": "ContactPoint", "telephone": "+" + TEL, "email": EMAIL, "contactType": "customer service",
                      "availableLanguage": "es"}},
    {"@type": "WebSite", "@id": SITE + "/#web", "url": SITE + "/", "name": "JEM Moda Infantil",
     "inLanguage": "es-CO", "publisher": {"@id": SITE + "/#tienda"}},
]
for p in products:
    c = p["cat"]
    d = f"{c['nombre']} JEM. Tallas {c['tallas_txt']} {c['unidad']}."
    if p["colores"]:
        d += " Colores: " + ", ".join(p["colores"]) + "."
    ld.append({"@type": "Product", "@id": f"{SITE}/#{p['ref'].lower()}", "name": p["nombre"], "sku": p["ref"],
               "description": d, "category": c["nombre"],
               "image": f"{SITE}/fotos/{p['base']}-large.webp", "brand": {"@type": "Brand", "name": "JEM"},
               "offers": {"@type": "Offer", "url": f"{SITE}/#{c['id']}", "price": str(c["precio"]),
                          "priceCurrency": "COP",
                          "acceptedPaymentMethod": "https://schema.org/ByBankTransferInAdvance", "seller": {"@id": SITE + "/#tienda"}}})
ld.append({"@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
jsonld = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, indent=1)

page = f'''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{SITE}/">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="google-site-verification" content="ls19gCpXsLmNS6qVP1anqkueHWw1S_1_1nG3I_gWuQU" />
<meta name="theme-color" content="#F8D7E3">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_CO">
<meta property="og:site_name" content="JEM Moda Infantil">
<meta property="og:title" content="{esc(TITLE)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/fotos/jem-moda-infantil-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Chaqueta impermeable turquesa, camisas de corazones y esquimal azul oscuro de JEM Moda Infantil">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%8E%84%3C/text%3E%3C/svg%3E">
<link rel="preload" href="fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/baloo-2.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">
{jsonld}
</script>
</head>
<body>
<a class="salto" href="#catalogo">Ir al catálogo</a>

<header class="hero">
  <p class="cinta">🎄 Navidad · Temporada de regalos</p>
  <h1>Ropa infantil en Soacha y Bogotá <span>JEM Moda Infantil</span></h1>
  <p class="intro">{esc(INTRO)}</p>
  <ul class="chips">
    <li>🚚 Envíos a Bogotá y Soacha</li>
    <li>💳 Transferencia o contra entrega</li>
    <li>📏 Tallas 0 meses a 8 años</li>
    <li>⏱️ Entrega en 1 a 5 días</li>
  </ul>
  <button type="button" class="btn-pdf" id="btnPdf">📄 Descargar catálogo en PDF</button>
  <p class="solo-print">Pedidos por WhatsApp: {TEL_VIS}</p>
</header>

<nav id="menu" aria-label="Categorías">{nav}</nav>

<main id="catalogo">
  <section class="como" aria-labelledby="h-como">
    <h2 id="h-como">Cómo pedir</h2>
    <ol>
      <li><strong>Elige</strong> prenda, talla y color. Puedes agregar varias combinaciones.</li>
      <li><strong>Envía</strong> tu pedido por WhatsApp.</li>
      <li><strong>Confirmamos</strong> por el mismo chat.</li>
      <li><strong>Pagas</strong> por transferencia o contra entrega.</li>
    </ol>
  </section>
{secs}

  <section class="tabla" id="precios" aria-labelledby="h-precios">
    <h2 id="h-precios">Prendas, precios y tallas</h2>
    <div class="tabla-wrap">
      <table>
        <caption>Precios en pesos colombianos (COP)</caption>
        <thead><tr><th scope="col">Prenda</th><th scope="col">Precio</th><th scope="col">Tallas</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="aviso-pago">Precios para pago por transferencia. Con pago contra entrega el valor final varía según el cobro de entrega y las políticas de la empresa de envíos; el costo de entrega lo asume el cliente (Bogotá o Soacha).</p>
    <p class="actualizado">Última actualización: <time datetime="{UPDATED}">{UPDATED_TXT}</time></p>
  </section>

  <section class="faq" id="preguntas" aria-labelledby="h-faq">
    <details class="acc">
      <summary><h2 id="h-faq">Preguntas frecuentes</h2></summary>
      <div class="acc-c">{faq_html}</div>
    </details>
  </section>

  <section class="politicas" id="politicas" aria-labelledby="h-pol">
    <details class="acc">
      <summary><h2 id="h-pol">Políticas</h2></summary>
      <div class="acc-c">{pol_html}</div>
    </details>
  </section>
</main>

<footer>
  <h2>¿Dudas sobre tu pedido?</h2>
  <p>Escríbenos por WhatsApp al <a href="https://wa.me/{TEL}">{TEL_VIS}</a> o al correo <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <p><a href="#politicas">Políticas de entrega, cambios, retracto y datos personales</a></p>
  <p class="peq">JEM Moda Infantil · Envíos a Bogotá y Soacha · Transferencia o contra entrega</p>
  <noscript><p>Para armar tu pedido en la página activa JavaScript, o escríbenos directamente por WhatsApp.</p></noscript>
</footer>

<div class="barra" id="barra" hidden>
  <button type="button" id="btnCarrito" aria-haspopup="dialog">
    <span class="barra-txt">🛒 Ver mi pedido <b id="barraN">0</b></span>
    <span class="barra-total" id="barraTotal">$0</span>
  </button>
</div>

<dialog id="carrito" aria-labelledby="carritoT">
  <form method="dialog" class="dlg-cab"><h2 id="carritoT">Tu pedido</h2><button class="cerrar" aria-label="Cerrar pedido">✕</button></form>
  <p id="carritoVacio" class="vacio">Aún no has agregado prendas.</p>
  <ul id="carritoLista" class="lista"></ul>
  <p class="total">Total: <strong id="carritoTotal">$0</strong></p>
  <form id="datos" class="datos" novalidate>
    <label>Nombre<input id="fNombre" name="nombre" autocomplete="name" required></label>
    <label>Barrio<input id="fBarrio" name="barrio" autocomplete="address-level3" required></label>
    <label>Ciudad
      <select id="fCiudad" name="ciudad" required><option value="">Elige…</option><option>Bogotá</option><option>Soacha</option></select>
    </label>
    <fieldset class="pago"><legend>Forma de pago</legend>
      <label><input type="radio" name="pago" value="Transferencia" required> Transferencia</label>
      <label><input type="radio" name="pago" value="Contra entrega"> Contra entrega</label>
    </fieldset>
    <p class="error" id="datosError" role="alert"></p>
    <button type="submit" class="btn-wa">💬 Enviar pedido por WhatsApp</button>
    <p class="nota">Entrega en 1 a 5 días, según disponibilidad de talla y color. Al enviar tu pedido autorizas el uso de estos datos para gestionarlo (ver Políticas al final de la página).</p>
    <p class="nota" id="notaPago">Los precios publicados son para pago por transferencia. Con contra entrega el valor final varía según el cobro de entrega. El costo de entrega lo asume el cliente según su zona (Bogotá o Soacha); te lo confirmamos por WhatsApp.</p>
  </form>
</dialog>

<dialog id="visor" aria-label="Visor de fotos">
  <div class="visor-cab"><span id="visorContador" aria-live="polite"></span><button type="button" class="cerrar" id="visorCerrar" aria-label="Cerrar visor">✕</button></div>
  <div class="visor-cuerpo">
    <button type="button" class="nav ant" id="visorAnt" aria-label="Foto anterior">‹</button>
    <img id="visorImg" alt="" width="800" height="1000">
    <button type="button" class="nav sig" id="visorSig" aria-label="Foto siguiente">›</button>
  </div>
  <div class="visor-pie">
    <p id="visorTitulo" class="visor-titulo"></p>
    <div class="opciones" id="visorOpc"></div>
  </div>
</dialog>

<script>window.JEM={{tel:"{TEL}"}};</script>
<script src="app.js" defer></script>
</body>
</html>
'''
(ROOT / "index.html").write_text(page, encoding="utf-8")

(ROOT / "sitemap.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE}/</loc>
    <lastmod>{UPDATED}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
''', encoding="utf-8")

bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Claude-SearchBot"]
robots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n"
(ROOT / "robots.txt").write_text(robots, encoding="utf-8")

llms = f"""# JEM Moda Infantil

> {INTRO}

Última actualización: {UPDATED_TXT}.

## Precios y tallas (COP)
""" + "".join(f"- {c['nombre']}: {money(c['precio'])}. Tallas {c['tallas_txt']} {c['unidad']}.\n" for c in CATS) + f"""
## Envíos y pago
- Envíos a Bogotá y Soacha.
- Pago por transferencia (precios publicados) o contra entrega (el valor final varía según el cobro de entrega y las políticas de la empresa de envíos).
- El costo de entrega lo asume el cliente y depende de si está en Bogotá o Soacha; se confirma por WhatsApp.

## Entregas, cambios y retracto
- Entrega en 1 a 5 días según disponibilidad de talla y color.
- Cambios por talla o color: dentro de los 5 días hábiles siguientes a la entrega, sujeto a disponibilidad.
- Retracto: 5 días hábiles desde la entrega (Ley 1480 de 2011, art. 47); reembolso en máximo 30 días calendario.

## Contacto
- WhatsApp: +{TEL} ({TEL_VIS})
- Correo: {EMAIL}
- Catálogo: {SITE}/
"""
(ROOT / "llms.txt").write_text(llms, encoding="utf-8")
print("ok", SITE, "palabras intro:", len(INTRO.split()), "productos:", len(products))
