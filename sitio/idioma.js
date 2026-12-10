// idioma.js: a language selector for every page of the site, with no translation written by hand (the author,
// 2026-12-02: "una especie de boton para cambiarle el idioma; usa javascript para no tener que traducir todo").
//
// The pages are written in Spanish. Choosing another language translates the page WHERE IT IS, with Google's
// translating element (translate.google.com/translate_a/element.js): the reader stays on the same address, and the
// choice is kept (the cookie "googtrans", which that element reads) so the next page opens translated too.
// Nothing is loaded from anywhere while the site is read in Spanish: Google sees a page only when its reader asks.
//
// The first version sent the reader to Google's proxy (<host>.translate.goog). Measured the same day on the
// author's own network: its DNS refuses that whole domain (ERR_CONNECTION_REFUSED), while translate.google.com
// answers. So the proxy is now only what is tried when the element cannot be loaded.
// The translation is a machine's: the Spanish text is the one that counts.
(function () {
  "use strict";
  var ORIGINAL = "es";
  var IDIOMAS = [
    ["es", "Español"], ["en", "English"], ["pt", "Português"], ["fr", "Français"], ["it", "Italiano"],
    ["de", "Deutsch"], ["zh-CN", "中文"], ["ja", "日本語"], ["ko", "한국어"], ["ru", "Русский"],
    ["ar", "العربية"], ["hi", "हिन्दी"]
  ];
  var SUFIJO = ".translate.goog";
  var ELEMENTO = "https://translate.google.com/translate_a/element.js?cb=__idiomaListo";

  // "a.b-c.io" <-> "a-b--c-io": how the proxy writes a host inside its own
  function aProxy(host) { return host.replace(/-/g, "--").replace(/\./g, "-"); }
  function deProxy(host) { return host.replace(/--/g, "\u0000").replace(/-/g, ".").replace(/\u0000/g, "-"); }

  var enProxy = location.hostname.slice(-SUFIJO.length) === SUFIJO;
  var hostReal = enProxy ? deProxy(location.hostname.slice(0, -SUFIJO.length)) : location.hostname;
  // (a page opened from the disk is not on the net: there is nothing to translate it with)
  var publica = /^https?:$/.test(location.protocol) && hostReal !== "";

  // THE LANGUAGE TRAVELS IN THE LINK (the author: "pasa el flag por el enlace"): "?idioma=en" in the address is the
  // reader's choice. A link so written opens the page already in that language and can be passed to anyone; with no
  // flag, the page is in Spanish. Every link to a page of this site takes the flag with it when it is followed.
  function conocido(i) { return IDIOMAS.some(function (par) { return par[0] === i; }); }
  function elegido() {
    var q = new URLSearchParams(location.search);
    if (enProxy) return q.get("_x_tr_tl") || ORIGINAL;
    var i = q.get("idioma");
    return i && conocido(i) ? i : ORIGINAL;
  }
  function conBandera(direccion, idioma) {
    var u = new URL(direccion, location.href);
    if (idioma === ORIGINAL) u.searchParams.delete("idioma"); else u.searchParams.set("idioma", idioma);
    return u.href;
  }
  function guardar(idioma) {
    // (written for the host and for its parent domain, as the element itself does: either may hold the old one)
    var donde = ["", "; domain=" + location.hostname, "; domain=." + location.hostname.split(".").slice(-2).join(".")];
    donde.forEach(function (d) {
      document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + d;
      if (idioma !== ORIGINAL) document.cookie = "googtrans=/" + ORIGINAL + "/" + idioma + "; path=/" + d;
    });
  }

  function porProxy(idioma) {
    var q = new URLSearchParams(location.search);
    ["_x_tr_sl", "_x_tr_tl", "_x_tr_hl", "_x_tr_pto", "_x_tr_hist", "_x_tr_sch"].forEach(function (k) { q.delete(k); });
    if (idioma === ORIGINAL) {
      var s = q.toString();
      return "https://" + hostReal + location.pathname + (s ? "?" + s : "") + location.hash;
    }
    q.set("_x_tr_sl", ORIGINAL); q.set("_x_tr_tl", idioma); q.set("_x_tr_hl", idioma);
    return "https://" + aProxy(hostReal) + SUFIJO + location.pathname + "?" + q.toString() + location.hash;
  }

  // Google's element, loaded only when the reader chose a language that is not the page's own
  function traducir(idioma) {
    if (document.getElementById("idioma-google")) return;
    var hueco = document.createElement("div");
    hueco.id = "idioma-google";
    hueco.style.display = "none";
    document.body.appendChild(hueco);
    window.__idiomaListo = function () {
      /* global google */
      new google.translate.TranslateElement({ pageLanguage: ORIGINAL, autoDisplay: false }, "idioma-google");
    };
    var s = document.createElement("script");
    s.src = ELEMENTO;
    s.async = true;
    s.onerror = function () { guardar(ORIGINAL); location.href = porProxy(idioma); };   // (the element is refused here: the proxy)
    document.head.appendChild(s);
  }

  function poner() {
    if (document.getElementById("idioma")) return;
    var actual = elegido();
    // (Google's element reads the choice from its own cookie: it says what the link says, and nothing when it says none)
    if (!enProxy) guardar(actual);
    // a link to a page of this site, followed: the flag goes with it
    if (!enProxy && actual !== ORIGINAL) document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
      if (!a || a.target === "_blank" || a.hasAttribute("download")) return;
      var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
      if (u.host !== location.host || !/^https?:$/.test(u.protocol)) return;
      if (u.pathname === location.pathname && u.search === location.search && u.hash) return;   // (a place in this same page)
      if (/\.(mp3|mp4|mid|zip|pdf|png|jpg|svg|txt|xml|exe)$/i.test(u.pathname)) return;         // (a file, not a page)
      a.href = conBandera(u.href, actual);
    }, true);
    var cuerpo = getComputedStyle(document.body);
    var caja = document.createElement("label");
    caja.id = "idioma";
    caja.className = "notranslate";
    caja.setAttribute("translate", "no");
    caja.title = "Idioma / Language (traducción automática)";
    caja.style.cssText = "position:fixed;top:10px;right:12px;z-index:2147483000;display:flex;align-items:center;gap:6px;" +
      "padding:4px 8px;border:1px solid " + cuerpo.color + ";border-radius:999px;font:14px/1.2 system-ui,sans-serif;" +
      "background:" + cuerpo.backgroundColor + ";color:" + cuerpo.color + ";opacity:.92";
    var globo = document.createElement("span");
    globo.textContent = "🌐";
    globo.setAttribute("aria-hidden", "true");
    var lista = document.createElement("select");
    lista.setAttribute("aria-label", "Idioma / Language");
    lista.style.cssText = "font:inherit;color:inherit;background:" + cuerpo.backgroundColor + ";border:0;outline-offset:2px;cursor:pointer";
    IDIOMAS.forEach(function (par) {
      var o = document.createElement("option");
      o.value = par[0]; o.textContent = par[1]; o.lang = par[0];
      if (par[0] === actual) o.selected = true;
      lista.appendChild(o);
    });
    if (!publica) {
      lista.disabled = true;
      caja.title = "La traducción necesita la página publicada en la red";
    }
    lista.addEventListener("change", function () {
      if (enProxy) { location.href = porProxy(lista.value); return; }
      guardar(lista.value);
      location.href = conBandera(location.href, lista.value);   // (the element translates a page as it loads)
    });
    caja.appendChild(globo); caja.appendChild(lista);
    document.body.appendChild(caja);
    if (publica && !enProxy && actual !== ORIGINAL) traducir(actual);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poner); else poner();
})();
