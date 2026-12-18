/* JEM Moda Infantil · catálogo + pedido por WhatsApp. Sin dependencias.
   Los datos de cada prenda salen del HTML (atributos data-*), que es la fuente de verdad. */
(function () {
  "use strict";
  var TEL = (window.JEM && window.JEM.tel) || "573138558113";
  var KEY_CART = "jem-carrito-v1", KEY_DATOS = "jem-datos-v1";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var money = function (n) { return "$" + String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, "."); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- modelos (desde el HTML) ---------- */
  var cards = $$(".card");
  var modelos = cards.map(function (el) {
    var d = el.dataset;
    return {
      el: el, ref: d.ref, nombre: d.nombre, cat: d.cat, precio: +d.precio, unidad: d.unidad,
      tallas: d.tallas.split(","), colores: d.colores ? d.colores.split("|") : [],
      large: d.large, alt: d.alt
    };
  });
  var porRef = {};
  modelos.forEach(function (m) { porRef[m.ref] = m; });
  var sel = {}; // ref -> {talla, color}
  var TONO = { "Verde raya": "#9CC5A5", "Azul raya": "#9DBFE6", "Rosado raya": "#F2A9C6", "Durazno": "#F7C9AB", "Lila": "#C3ACE8",
    "Rosada": "#F4A6C0", "Azul": "#4A67B0", "Mostaza": "#DDA520", "Verde": "#A5C985", "Beige": "#E6D5B8", "Modelo niño": "#8EC5EE", "Modelo niña": "#F4A6C0" };
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function animar(el, nombre) {
    if (!el || reduceMotion) return;
    var c = "animate__" + nombre;
    el.classList.remove("animate__animated", c); void el.offsetWidth;
    el.classList.add("animate__animated", c);
    el.addEventListener("animationend", function f() { el.classList.remove("animate__animated", c); el.removeEventListener("animationend", f); });
  }

  /* ---------- almacenamiento seguro ---------- */
  function leer(k, def) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? def : v; } catch (e) { return def; } }
  function guardar(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* modo privado */ } }

  var carrito = leer(KEY_CART, []);
  if (!Array.isArray(carrito)) carrito = [];
  // descarta lo que ya no exista en el catálogo
  carrito = carrito.filter(function (i) { return i && porRef[i.ref] && i.qty > 0; }).map(function (i) {
    var m = porRef[i.ref];
    return { ref: i.ref, nombre: m.nombre, cat: m.cat, precio: m.precio, unidad: m.unidad, talla: String(i.talla), color: i.color || "", qty: Math.min(99, i.qty | 0) };
  });

  /* ---------- selector de talla/color/agregar ---------- */
  var uid = 0;
  function construirOpciones(cont, m) {
    var id = ++uid;
    cont.dataset.ref = m.ref;
    var h = "";
    h += '<fieldset class="fila-g" style="border:0"><legend class="opc-t">Talla (' + m.unidad + ')</legend><div class="fila">';
    m.tallas.forEach(function (t) {
      h += '<label><input type="radio" name="t' + id + '" value="' + t + '"><span>' + t + "</span></label>";
    });
    h += "</div></fieldset>";
    if (m.colores.length) {
      h += '<fieldset class="fila-g" style="border:0"><legend class="opc-t">Color</legend><div class="fila">';
      m.colores.forEach(function (c) {
        h += '<label><input type="radio" name="c' + id + '" value="' + c + '"><span><i class="pt" style="background:' + (TONO[c] || "#ddd") + '"></i>' + c + "</span></label>";
      });
      h += "</div></fieldset>";
    }
    h += '<button type="button" class="btn-add">Agregar · ' + money(m.precio) + '</button><p class="msg" role="status"></p><p class="enpedido"></p>';
    cont.innerHTML = h;
  }

  function sincronizar(ref) {
    var s = sel[ref] || {};
    $$('.opciones[data-ref="' + ref + '"]').forEach(function (c) {
      $$("input", c).forEach(function (i) {
        var k = i.name.charAt(0) === "t" ? "talla" : "color";
        i.checked = s[k] === i.value;
      });
    });
  }
  function resumen(ref) {
    var l = carrito.filter(function (i) { return i.ref === ref; }).map(function (i) {
      return (i.color ? i.color + " · " : "") + "talla " + i.talla + " ×" + i.qty;
    });
    $$('.opciones[data-ref="' + ref + '"] .enpedido').forEach(function (p) {
      p.textContent = l.length ? "En tu pedido: " + l.join("  ·  ") : ""; p.hidden = !l.length;
    });
  }
  function mensaje(ref, txt, ok) {
    $$('.opciones[data-ref="' + ref + '"] .msg').forEach(function (p) {
      p.textContent = txt; p.className = "msg" + (ok ? " ok" : "");
    });
  }

  function agregar(ref, cont) {
    var m = porRef[ref], s = sel[ref] || {};
    if (!s.talla) { mensaje(ref, "Elige una talla.", false); animar($('.msg', cont), "shakeX"); var f = $("input", cont); if (f) f.focus(); return; }
    if (m.colores.length && !s.color) { mensaje(ref, "Elige un color.", false); var c = $('input[name^="c"]', cont); if (c) c.focus(); return; }
    var color = m.colores.length ? s.color : "";
    var it = carrito.filter(function (i) { return i.ref === ref && i.talla === s.talla && i.color === color; })[0];
    if (it) it.qty = Math.min(99, it.qty + 1);
    else carrito.push({ ref: ref, nombre: m.nombre, cat: m.cat, precio: m.precio, unidad: m.unidad, talla: s.talla, color: color, qty: 1 });
    var antes = barra.hidden;
    persistir();
    mensaje(ref, "✓ Agregado" + (color ? ": " + color : "") + " · talla " + s.talla + ". Puedes elegir otra combinación.", true);
    sel[ref] = {}; sincronizar(ref);
    animar($("#barraN"), "heartBeat"); if (antes) animar(barra, "slideInUp");
    setTimeout(function () { $$('.opciones[data-ref="' + ref + '"] .msg.ok').forEach(function (p) { p.textContent = ""; }); }, 4000);
  }

  function enlazarOpciones(cont) {
    cont.addEventListener("change", function (e) {
      var i = e.target; if (i.type !== "radio") return;
      var ref = cont.dataset.ref; sel[ref] = sel[ref] || {};
      sel[ref][i.name.charAt(0) === "t" ? "talla" : "color"] = i.value;
      mensaje(ref, "", true); sincronizar(ref);
    });
    cont.addEventListener("click", function (e) {
      if (e.target.closest(".btn-add")) agregar(cont.dataset.ref, cont);
    });
  }

  modelos.forEach(function (m) {
    var cont = $(".opciones", m.el);
    construirOpciones(cont, m); enlazarOpciones(cont);
  });

  /* ---------- barra y carrito ---------- */
  var barra = $("#barra"), dlgCarrito = $("#carrito");
  function totales() {
    var n = 0, t = 0;
    carrito.forEach(function (i) { n += i.qty; t += i.qty * i.precio; });
    return { n: n, t: t };
  }
  function persistir() { guardar(KEY_CART, carrito); pintarBarra(); if (dlgCarrito.open) pintarCarrito(); modelos.forEach(function (m) { resumen(m.ref); }); }
  function pintarBarra() {
    var x = totales();
    $("#barraN").textContent = x.n; $("#barraTotal").textContent = money(x.t);
    barra.hidden = x.n === 0;
    document.body.classList.toggle("con-barra", x.n > 0);
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function pintarCarrito() {
    var x = totales(), ul = $("#carritoLista");
    $("#carritoVacio").hidden = x.n > 0;
    $("#datos").hidden = x.n === 0;
    $(".total").hidden = x.n === 0;
    ul.innerHTML = carrito.map(function (i, k) {
      var det = "Ref. " + i.ref + " · Talla " + i.talla + (i.unidad === "meses" ? " meses" : "") + (i.color ? " · " + i.color : "");
      return '<li data-k="' + k + '"><span class="n">' + esc(i.nombre) + '</span><span class="p">' + money(i.qty * i.precio) + "</span>" +
        '<span class="d">' + esc(det) + " · " + money(i.precio) + " c/u</span>" +
        '<span class="cant"><button type="button" data-a="menos" aria-label="Quitar una unidad de ' + esc(i.nombre) + '">−</button>' +
        '<output aria-live="polite">' + i.qty + '</output>' +
        '<button type="button" data-a="mas" aria-label="Agregar una unidad de ' + esc(i.nombre) + '">+</button>' +
        '<button type="button" class="quitar" data-a="quitar" aria-label="Eliminar ' + esc(i.nombre) + ' del pedido">Quitar</button></span></li>';
    }).join("");
    $("#carritoTotal").textContent = money(x.t);
  }
  $("#carritoLista").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-a]"); if (!b) return;
    var k = +b.closest("li").dataset.k, i = carrito[k], a = b.dataset.a;
    if (a === "mas") i.qty = Math.min(99, i.qty + 1);
    else if (a === "menos") i.qty = Math.max(1, i.qty - 1);
    else carrito.splice(k, 1);
    persistir();
    var l = $("#carritoLista li[data-k='" + k + "'] button[data-a='" + a + "']");
    if (l) l.focus(); else { var c = $("#carritoLista button") || $("#carrito .cerrar"); c.focus(); }
  });
  $("#btnCarrito").addEventListener("click", function () { pintarCarrito(); dlgCarrito.showModal(); });

  /* datos del cliente */
  var datos = leer(KEY_DATOS, {});
  ["Nombre", "Barrio", "Ciudad"].forEach(function (c) {
    var el = $("#f" + c); if (datos[c]) el.value = datos[c];
    el.addEventListener("input", function () { datos[c] = el.value; guardar(KEY_DATOS, datos); });
    el.addEventListener("change", function () { datos[c] = el.value; guardar(KEY_DATOS, datos); });
  });

  if (datos.Pago) { var pr = $('#datos input[name="pago"][value="' + datos.Pago + '"]'); if (pr) pr.checked = true; }
  $$('#datos input[name="pago"]').forEach(function (i) { i.addEventListener("change", function () { datos.Pago = i.value; guardar(KEY_DATOS, datos); }); });
  $("#datos").addEventListener("submit", function (e) {
    e.preventDefault();
    var n = $("#fNombre").value.trim(), b = $("#fBarrio").value.trim(), c = $("#fCiudad").value, err = $("#datosError");
    var pg = $('#datos input[name="pago"]:checked');
    var falta = !n ? $("#fNombre") : !b ? $("#fBarrio") : !c ? $("#fCiudad") : !pg ? $('#datos input[name="pago"]') : null;
    if (falta) { err.textContent = "Completa nombre, barrio, ciudad y forma de pago para enviar el pedido."; falta.focus(); return; }
    err.textContent = "";
    var x = totales();
    var l = ["Hola JEM, quiero hacer este pedido:", ""];
    carrito.forEach(function (i, k) {
      l.push((k + 1) + ". " + i.nombre + " (Ref. " + i.ref + ")");
      l.push("   Talla: " + i.talla + (i.unidad === "meses" ? " meses" : "") + (i.color ? " · Color: " + i.color : ""));
      l.push("   " + i.qty + " x " + money(i.precio) + " = " + money(i.qty * i.precio));
    });
    l.push("", "Total prendas: " + money(x.t) + " (precios publicados, pago por transferencia)", "", "Nombre: " + n, "Barrio: " + b, "Ciudad: " + c, "Forma de pago: " + pg.value);
    if (pg.value === "Contra entrega") l.push("Entiendo que el valor final varía según el cobro de entrega; por favor confírmenme el valor total.");
    else l.push("Por favor confírmenme el costo de entrega a " + c + " y los datos para la transferencia.");
    var url = "https://wa.me/" + TEL + "?text=" + encodeURIComponent(l.join("\n"));
    var a = document.createElement("a");
    a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer";
    document.body.appendChild(a); a.click(); a.remove();
  });

  /* ---------- visor de fotos ---------- */
  var visor = $("#visor"), vImg = $("#visorImg"), idx = 0;
  function mostrar(i) {
    idx = (i + modelos.length) % modelos.length;
    var m = modelos[idx];
    vImg.src = m.large; vImg.alt = m.alt;
    $("#visorContador").textContent = "Foto " + (idx + 1) + " de " + modelos.length;
    $("#visorTitulo").textContent = m.ref + " · " + m.nombre + " · " + money(m.precio);
    var cont = $("#visorOpc"); construirOpciones(cont, m); sincronizar(m.ref);
    [1, -1].forEach(function (d) { var p = modelos[(idx + d + modelos.length) % modelos.length]; new Image().src = p.large; });
  }
  enlazarOpciones($("#visorOpc"));
  cards.forEach(function (el, i) {
    $(".foto", el).addEventListener("click", function () { mostrar(i); visor.showModal(); });
  });
  $("#visorAnt").addEventListener("click", function () { mostrar(idx - 1); });
  $("#visorSig").addEventListener("click", function () { mostrar(idx + 1); });
  $("#visorCerrar").addEventListener("click", function () { visor.close(); });
  visor.addEventListener("keydown", function (e) {
    if (e.target.matches("input")) { if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return; if (e.target.type === "radio") return; }
    if (e.key === "ArrowLeft") { e.preventDefault(); mostrar(idx - 1); }
    if (e.key === "ArrowRight") { e.preventDefault(); mostrar(idx + 1); }
  });
  var x0 = null, y0 = 0;
  var cuerpo = $(".visor-cuerpo");
  cuerpo.addEventListener("touchstart", function (e) { x0 = e.changedTouches[0].clientX; y0 = e.changedTouches[0].clientY; }, { passive: true });
  cuerpo.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) mostrar(idx + (dx < 0 ? 1 : -1));
  }, { passive: true });

  /* ---------- menú: sección visible ---------- */
  var links = $$("#menu a"), menu = $("#menu");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) {
          var on = a.getAttribute("href") === "#" + e.target.id;
          if (on) { a.setAttribute("aria-current", "true"); menu.scrollTo({ left: a.offsetLeft - 16, behavior: reduce ? "auto" : "smooth" }); }
          else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    $$(".cat").forEach(function (s) { io.observe(s); });
  }

  /* ---------- abrir el desplegable si llegan por un enlace (#politicas, #preguntas) ---------- */
  function abrirHash() {
    var el = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null;
    var d = el && (el.closest("details") || el.querySelector("details"));
    if (d && !d.open) { d.open = true; el.scrollIntoView(); }
  }
  window.addEventListener("hashchange", abrirHash);
  abrirHash();

  /* ---------- PDF: abrir los desplegables al imprimir ---------- */
  window.addEventListener("beforeprint", function () { $$("details.acc").forEach(function (d) { d.dataset.era = d.open ? "1" : ""; d.open = true; }); });
  window.addEventListener("afterprint", function () { $$("details.acc").forEach(function (d) { d.open = d.dataset.era === "1"; }); });

  /* ---------- PDF ---------- */
  $("#btnPdf").addEventListener("click", function () {
    var imgs = $$("img[loading=lazy]"); imgs.forEach(function (i) { i.loading = "eager"; });
    var t = document.title; document.title = "Catalogo-JEM-Moda-Infantil-Navidad";
    Promise.all(imgs.map(function (i) { return i.decode ? i.decode().catch(function () {}) : 0; })).then(function () {
      window.print(); document.title = t;
    });
  });

  /* ---------- entrada al hacer scroll (Animate.css) ---------- */
  var anim = $$(".scroll-animate");
  function revelar(el) { el.classList.add("animate__animated", "animate__fadeInUp"); el.classList.add("visto"); }
  if (reduceMotion || !("IntersectionObserver" in window)) { anim.forEach(function (el) { el.classList.add("visto"); }); }
  else {
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target, k = el.parentNode ? Array.prototype.indexOf.call(el.parentNode.children, el) % 3 : 0;
        el.style.animationDelay = (k * 80) + "ms"; revelar(el); io2.unobserve(el);
      });
    }, { threshold: 0.1 });
    anim.forEach(function (el) { io2.observe(el); });
    setTimeout(function () { anim.forEach(function (el) { el.classList.add("visto"); }); }, 5000); // por si el observador no dispara
  }

  pintarBarra();
  modelos.forEach(function (m) { resumen(m.ref); });
})();
