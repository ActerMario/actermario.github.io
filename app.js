// Página de Acter Mario: avatar de temporada y novedades sacadas de los releases de GitHub.
(function () {
  "use strict";

  // En diciembre sale el avatar de Navidad
  if (new Date().getMonth() === 11) {
    Array.prototype.forEach.call(document.querySelectorAll(".avatar"), function (a) {
      a.src = "img/perfil-navidad.png";
    });
  }

  // Los bloques ? de la portada sueltan una moneda al pulsarlos
  Array.prototype.forEach.call(document.querySelectorAll(".fila-bloques .interrogacion"), function (b) {
    b.addEventListener("click", function () {
      b.classList.remove("golpe"); void b.offsetWidth; b.classList.add("golpe");
      var m = document.createElement("span");
      m.className = "moneda moneda-salta";
      b.appendChild(m);
      setTimeout(function () { m.remove(); }, 700);
    });
  });

  // Visor de imágenes de la galería
  var visor = document.getElementById("visor");
  if (visor) {
    var cerrar = function () { visor.hidden = true; };
    Array.prototype.forEach.call(document.querySelectorAll(".galeria .foto"), function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        visor.querySelector("img").src = a.getAttribute("href");
        visor.querySelector(".visor-texto").textContent = a.parentNode.querySelector("figcaption").textContent;
        visor.hidden = false;
      });
    });
    visor.addEventListener("click", function (e) { if (e.target !== visor.querySelector("img")) cerrar(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") cerrar(); });
  }

  // Repos de los que se leen las novedades
  var REPOS = [
    { repo: "ActerMario/SMMWE-web", nombre: "SMM:WE Web" },
    { repo: "ActerMario/DVD-Bouncing-Logo", nombre: "DVD Bouncing Logo" }
  ];
  var cont0 = document.getElementById("lista-novedades");
  if (!cont0) return;
  // En la página de un proyecto, solo sus versiones
  if (cont0.getAttribute("data-repo")) {
    REPOS = [{ repo: cont0.getAttribute("data-repo"), nombre: cont0.getAttribute("data-nombre") }];
  }
  var MAX_VERSIONES = 6;      // versiones que se muestran en Novedades
  var CACHE_MIN = 15;         // minutos que se guardan en el navegador (límite de la API de GitHub)

  // ---------- utilidades ----------
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function fecha(iso) {
    try {
      return new Date(iso).toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" });
    } catch (e) { return iso.slice(0, 10); }
  }

  function tamano(bytes) {
    if (bytes > 1048576) return (bytes / 1048576).toFixed(0) + " MB";
    return Math.max(1, Math.round(bytes / 1024)) + " KB";
  }

  // Markdown sencillo y seguro (se escapa todo el HTML antes)
  function enLinea(t) {
    t = esc(t);
    t = t.replace(/`([^`]+)`/g, "<code>$1</code>");
    t = t.replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>");
    t = t.replace(/(^|[^*])\*([^*\s][^*]*)\*/g, "$1<i>$2</i>");
    t = t.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    t = t.replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, '$1<a href="$2" target="_blank" rel="noopener">$2</a>');
    return t;
  }

  function markdown(md) {
    var lineas = String(md || "").replace(/\r/g, "").split("\n");
    var html = "", pila = [], parrafo = [];

    function cerrarParrafo() {
      if (parrafo.length) { html += "<p>" + enLinea(parrafo.join(" ")) + "</p>"; parrafo = []; }
    }
    function cerrarListas(hasta) {
      while (pila.length > hasta) { html += "</li></ul>"; pila.pop(); }
    }

    lineas.forEach(function (l) {
      var m;
      if (/^\s*$/.test(l)) { cerrarParrafo(); return; }
      if ((m = l.match(/^(#{1,6})\s+(.*)$/))) {
        cerrarParrafo(); cerrarListas(0);
        html += "<h4>" + enLinea(m[2]) + "</h4>";
        return;
      }
      if ((m = l.match(/^(\s*)[-*+]\s+(.*)$/))) {
        cerrarParrafo();
        var nivel = Math.floor(m[1].replace(/\t/g, "  ").length / 2) + 1;
        if (nivel > pila.length + 1) nivel = pila.length + 1;
        if (nivel > pila.length) { html += "<ul><li>"; pila.push(1); }
        else { cerrarListas(nivel); html += "</li><li>"; }
        html += enLinea(m[2]);
        return;
      }
      if (pila.length) { html += " " + enLinea(l.trim()); return; }
      parrafo.push(l.trim());
    });
    cerrarParrafo(); cerrarListas(0);
    return html;
  }

  // HTML que genera GitHub a partir del Markdown (ya viene saneado por GitHub):
  // se le quitan por si acaso scripts y atributos on*, y los enlaces abren en otra pestaña
  function limpiar(html) {
    // Las imágenes subidas a las notas vienen con un enlace que caduca a los 5 minutos:
    // se cambian por el enlace permanente de GitHub
    html = html.replace(/https:\/\/private-user-images\.githubusercontent\.com\/\d+\/\d+-([0-9a-f-]{36})\.\w+\?[^"'\s]*/g,
      "https://github.com/user-attachments/assets/$1");
    var caja = document.createElement("template");
    caja.innerHTML = html;
    var d = caja.content;
    Array.prototype.forEach.call(d.querySelectorAll("script,style,iframe,object,embed,form"), function (e) { e.remove(); });
    Array.prototype.forEach.call(d.querySelectorAll("*"), function (e) {
      Array.prototype.slice.call(e.attributes).forEach(function (a) {
        if (/^on/i.test(a.name) || /^\s*javascript:/i.test(a.value)) e.removeAttribute(a.name);
      });
    });
    Array.prototype.forEach.call(d.querySelectorAll("a[href]"), function (a) {
      a.target = "_blank"; a.rel = "noopener";
    });
    Array.prototype.forEach.call(d.querySelectorAll("img"), function (i) { i.loading = "lazy"; });
    var div = document.createElement("div");
    div.appendChild(d);
    return div.innerHTML;
  }

  // ---------- GitHub ----------
  function pedir(repo) {
    var clave = "rel3:" + repo;
    var g = null;
    try {
      g = JSON.parse(localStorage.getItem(clave) || "null");
      if (g && Date.now() - g.t < CACHE_MIN * 60000) return Promise.resolve(g.d);
    } catch (e) {}
    return fetch("https://api.github.com/repos/" + repo + "/releases?per_page=10", {
      headers: { "Accept": "application/vnd.github.full+json" }
    }).then(function (r) {
      if (!r.ok) throw new Error("GitHub respondió " + r.status);
      return r.json();
    }).then(function (d) {
      d = d.filter(function (x) { return !x.draft; }).map(function (x) {
        return {
          tag: x.tag_name, nombre: x.name || x.tag_name, url: x.html_url,
          fecha: x.published_at, cuerpo: x.body || "", html: x.body_html || "", pre: x.prerelease,
          archivos: (x.assets || []).map(function (a) {
            return { nombre: a.name, url: a.browser_download_url, tam: a.size };
          })
        };
      });
      try { localStorage.setItem(clave, JSON.stringify({ t: Date.now(), d: d })); } catch (e) {}
      return d;
    }).catch(function (e) {
      // La API ha fallado (normalmente por el límite de 60 peticiones por hora):
      // primero la copia vieja del navegador, después novedades.json de la propia web
      if (g && g.d) return g.d;
      return copiaWeb().then(function (c) {
        if (c && c.repos && c.repos[repo]) return c.repos[repo];
        throw e;
      });
    });
  }

  var copia = null;
  function copiaWeb() {
    if (!copia) {
      copia = fetch("novedades.json", { cache: "no-cache" })
        .then(function (r) { return r.ok ? r.json() : null; })
        .catch(function () { return null; });
    }
    return copia;
  }

  function botonesArchivos(arch) {
    return arch.map(function (a) {
      var icono = '<span class="ico ico-' + (/\.apk$/i.test(a.nombre) ? "movil" : /\.zip$/i.test(a.nombre) ? "zip" : "descargar") + '" aria-hidden="true"></span>';
      return '<a class="boton boton-blanco" href="' + esc(a.url) + '">' + icono +
        esc(a.nombre) + " <small>(" + tamano(a.tam) + ")</small></a>";
    }).join("");
  }

  // Tarjeta destacada de SMM:WE Web: versión actual y archivos
  function rellenarSmmwe(rels) {
    var ultima = rels.filter(function (r) { return !r.pre; })[0];
    if (!ultima || !document.getElementById("version-smmwe")) return;
    document.getElementById("version-smmwe").textContent = "Versión " + ultima.tag;
    var caja = document.getElementById("archivos-smmwe");
    var zip = ultima.archivos.filter(function (a) { return /\.zip$/i.test(a.nombre); })[0];
    var est = ultima.archivos.filter(function (a) { return /estirado.*\.apk$/i.test(a.nombre); })[0];
    var bor = ultima.archivos.filter(function (a) { return /bordes.*\.apk$/i.test(a.nombre); })[0];
    var li = [];
    if (zip) li.push('<li><a href="' + esc(zip.url) + '">Windows (sin conexión)</a>: descomprime el zip y abre <code>Iniciar servidor.bat</code>.</li>');
    if (est) li.push('<li><a href="' + esc(est.url) + '">Android, pantalla completa</a> (' + tamano(est.tam) + ")</li>");
    if (bor) li.push('<li><a href="' + esc(bor.url) + '">Android, con bordes</a> (' + tamano(bor.tam) + ")</li>");
    if (!li.length) return;
    caja.innerHTML = "<b>Descargas de la " + esc(ultima.tag) + ":</b><ul>" + li.join("") + "</ul>";
    caja.hidden = false;
  }

  function pintarNovedades(lista, repoEnlace) {
    var cont = document.getElementById("lista-novedades");
    if (!lista.length) {
      cont.innerHTML = '<p class="error-novedades">Todavía no hay versiones publicadas.</p>';
      return;
    }
    var html = lista.slice(0, MAX_VERSIONES).map(function (r, i) {
      var cuerpo = r.html ? limpiar(r.html) : markdown(r.cuerpo);
      var largo = r.cuerpo.length > 900;
      return '<article class="version' + (largo ? " plegada" : "") + '">' +
        '<div class="version-cabeza">' +
          '<h3 class="version-titulo">' + esc(r.proyecto) + " " + esc(r.tag) + "</h3>" +
          '<span class="version-fecha">' + fecha(r.fecha) + "</span>" +
          (i === 0 ? '<span class="version-nueva">¡NUEVO!</span>' : "") +
        "</div>" +
        '<div class="version-cuerpo">' + (cuerpo || "<p>Sin notas.</p>") + "</div>" +
        (largo ? '<button class="boton boton-amarillo ver-mas" type="button">Ver todo</button>' : "") +
        '<div class="version-archivos">' + botonesArchivos(r.archivos) +
          '<a class="boton boton-blanco" href="' + esc(r.url) + '" target="_blank" rel="noopener">Ver en GitHub</a>' +
        "</div>" +
      "</article>";
    }).join("");
    html += '<p class="mas-versiones"><a class="boton boton-amarillo" href="https://github.com/' + (repoEnlace || REPOS[0].repo) + '/releases" target="_blank" rel="noopener">Ver todas las versiones</a></p>';
    cont.innerHTML = html;
    Array.prototype.forEach.call(cont.querySelectorAll(".ver-mas"), function (b) {
      b.addEventListener("click", function () {
        b.parentNode.classList.remove("plegada");
        b.remove();
      });
    });
  }

  Promise.all(REPOS.map(function (r) {
    return pedir(r.repo).then(function (rels) {
      if (r.repo === "ActerMario/SMMWE-web") rellenarSmmwe(rels);
      return rels.map(function (x) { x.proyecto = r.nombre; return x; });
    }).catch(function (e) {
      console.warn("No se pudieron leer los releases de " + r.repo, e);
      return null;
    });
  })).then(function (res) {
    var ok = res.filter(Boolean);
    if (!ok.length) {
      document.getElementById("lista-novedades").innerHTML =
        '<p class="error-novedades">No se han podido cargar las novedades ahora mismo. ' +
        'Puedes verlas en <a href="https://github.com/ActerMario/SMMWE-web/releases" target="_blank" rel="noopener">GitHub</a>.</p>';
      return;
    }
    var todas = [].concat.apply([], ok).sort(function (a, b) {
      return new Date(b.fecha) - new Date(a.fecha);
    });
    if (REPOS.length === 1) { pintarNovedades(todas); return; }

    // Portada: botones para filtrar por proyecto
    var filtros = document.createElement("div");
    filtros.className = "filtros";
    var opciones = [{ nombre: "Todo", repo: null }].concat(REPOS);
    filtros.innerHTML = opciones.map(function (o, i) {
      return '<button type="button" class="boton ' + (i === 0 ? "boton-amarillo" : "boton-blanco") +
        '" aria-pressed="' + (i === 0) + '">' + esc(o.nombre) + "</button>";
    }).join("");
    var cont = document.getElementById("lista-novedades");
    cont.parentNode.insertBefore(filtros, cont);
    Array.prototype.forEach.call(filtros.children, function (b, i) {
      b.addEventListener("click", function () {
        Array.prototype.forEach.call(filtros.children, function (o, j) {
          o.className = "boton " + (i === j ? "boton-amarillo" : "boton-blanco");
          o.setAttribute("aria-pressed", String(i === j));
        });
        var o = opciones[i];
        pintarNovedades(o.repo ? todas.filter(function (r) { return r.proyecto === o.nombre; }) : todas, o.repo);
      });
    });
    pintarNovedades(todas);
  });
})();
