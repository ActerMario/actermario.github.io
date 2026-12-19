# Genera las páginas de cada proyecto (smmwe-web.html, smmwe2.html, ...).
# Uso: python _generar/generar.py   (desde la carpeta de la web)
# Para cambiar textos o imágenes, edita PROYECTOS y vuelve a ejecutarlo.
# GitHub Pages no publica las carpetas que empiezan por "_".
import os, html

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

YT = "https://www.youtube.com/@acter_marioOriginal"
GH = "https://github.com/ActerMario"

PROYECTOS = [
    {
        "archivo": "smmwe-web.html",
        "nombre": "SMM:WE Web",
        "icono": "img/icono-smmwe.png",
        "etiquetas": [("Disponible", "verde"), ("Versión …", "version")],
        "resumen": "El port de <b>Super Mario Maker: World Engine 3.5.1</b> para el navegador, igual que la 3.5.1 original pero con online, multijugador y muchas cosas nuevas.",
        "botones": [
            ("<span class='ico ico-jugar' aria-hidden='true'></span>Jugar ahora", "https://actermario.github.io/SMMWE-web/", "amarillo"),
            ("<span class='ico ico-descargar' aria-hidden='true'></span>Descargar", "https://github.com/ActerMario/SMMWE-web/releases/latest", "azul"),
            ("Código", "https://github.com/ActerMario/SMMWE-web", "blanco"),
        ],
        "galeria": [
            ("img/capturas/smmwe-titulo.jpg", "La pantalla de título, como en la 3.5.1 (en Navidad, con gorro)."),
            ("img/capturas/smmwe-chat.jpg", "El chat con amigos, dentro del juego."),
            ("img/capturas/smmwe-ropa.jpg", "Ropa personalizada: elige el color de cada parte de la ropa de Mario."),
            ("img/capturas/smmwe-estilos.png", "Los cinco estilos de juego: SMB, SMB3, SMW, NSMBU y 3D World."),
        ],
        "secciones": [
            ("¿Qué es?", """
<p>SMM:WE Web es un port de <b>SMM:WE 3.5.1</b> hecho a partir del código de <b>OpenWE</b>, para que se pueda jugar en el navegador sin instalar nada. La idea es que se vea y se juegue exactamente como la 3.5.1 compilada, y a partir de ahí ir añadiendo cosas nuevas.</p>
<p>Puedes crear niveles en el editor, jugarlos, subirlos a <b>Niveles Mundiales</b> para que los jueguen otros y jugar los suyos.</p>"""),
            ("Lo que tiene", """
<ul>
<li><b>Niveles Mundiales</b> con cuenta propia: buscar, votar, reportar, clasificaciones de creadores y perfiles con amigos.</li>
<li><b>Cinco estilos:</b> Super Mario Bros., Super Mario Bros. 3, Super Mario World, New Super Mario Bros. U y Super Mario 3D World.</li>
<li><b>Multijugador local</b> hasta 4 jugadores en el mismo PC, cada uno con su mando o el teclado.</li>
<li><b>Multijugador en red</b> con salas con código, partida rápida, chat y pausa sin congelar a los demás.</li>
<li><b>Editor en red:</b> edita un nivel entre todos los de una sala viendo el cursor de los demás.</li>
<li>Objetos nuevos: <b>raíles</b>, interruptores on/off verde y rosa, tuberías con enemigos, <b>Coinbase y Keybase</b>, Thwomps de colores, Torpedo Ted…</li>
<li><b>Tema glitch</b>, <b>ropa personalizada</b> de Mario (gorra, camiseta, peto, zapatos…) y sombras como en Mario Maker 2.</li>
</ul>"""),
            ("Dónde se juega", """
<ul>
<li><b>Navegador:</b> entra en <a href="https://actermario.github.io/SMMWE-web/" target="_blank" rel="noopener">actermario.github.io/SMMWE-web</a> y a jugar.</li>
<li><b>Windows sin conexión:</b> descarga el <code>.zip</code> de la última versión, descomprímelo y abre <code>Iniciar servidor.bat</code>.</li>
<li><b>Android:</b> hay dos APK, una a pantalla completa (estirado) y otra con bordes. Funcionan sin internet, se pueden tener las dos y se actualizan solas.</li>
<li><b>Android TV:</b> se juega con el mando de la tele.</li>
</ul>"""),
            ("Cómo está hecho", """
<p>Está hecho con <b>GameMaker</b>, exportado a HTML5 desde el código de OpenWE. El online (cuentas, Niveles Mundiales, salas y amigos) funciona con un servidor propio en <b>Cloudflare Workers</b>.</p>
<p>Es un proyecto de fans, gratuito y sin ánimo de lucro, basado en SMM:WE y OpenWE.</p>"""),
        ],
        "novedades": "ActerMario/SMMWE-web",
    },
    {
        "archivo": "smmwe2.html",
        "nombre": "SMM:WE 2",
        "icono": "img/icono-smmwe2.png",
        "etiquetas": [("En desarrollo", "naranja")],
        "resumen": "La continuación de <b>SMM:WE 2</b>, el proyecto de Franyer Farías que luego siguió vene y que ahora continúo yo.",
        "botones": [("Muy pronto", None, "gris")],
        "galeria": [
            ("img/capturas/smmwe2-titulo.jpg", "La pantalla de título de SMM:WE 2 (en Navidad, con gorro)."),
            ("img/capturas/smmwe2-editor.jpg", "El editor nuevo, aquí con el estilo Super Mario World en un castillo."),
            ("img/capturas/smmwe2-castillo.jpg", "Jugando un nivel en el castillo, con el estilo NSMBU en alta resolución."),
            ("img/capturas/smmwe2-ajustes.jpg", "La pantalla de ajustes, con la elección de personaje."),
            ("img/capturas/smmwe2-advertencia.jpg", "La advertencia del principio: es un fangame de fans para fans."),
            ("img/capturas/smmwe2-graficos.png", "Algunos de los gráficos de SMM:WE 2, con el estilo NSMBU en alta resolución."),
        ],
        "secciones": [
            ("¿Qué es?", """
<p>SMM:WE 2 era un proyecto de <b>Franyer Farías</b>, que lo descontinuó. Después <b>vene</b> lo estuvo continuando, pero lo canceló. Ahora lo continúo yo, con la lógica de SMM:WE por dentro para que todo funcione.</p>
<p>No es la 3.5.1 retocada: tiene su propio menú, sus propios sprites y su propio estilo.</p>"""),
            ("Lo que tendrá", """
<ul>
<li>Gráficos con el estilo <b>NSMBU en alta resolución</b>.</li>
<li>Objetos y temas nuevos, y una nueva interfaz del editor.</li>
<li>Juego <b>online</b>.</li>
<li>App para <b>Windows</b> y <b>Android</b>, con controles táctiles en el móvil.</li>
</ul>"""),
            ("¿Cuándo sale?", """
<p>Todavía está en desarrollo y no hay descarga pública. Cuando esté lista la primera versión saldrá aquí y en el <a href="%s" target="_blank" rel="noopener">canal de YouTube</a>.</p>""" % YT),
        ],
    },
    {
        "archivo": "ecsplorer.html",
        "nombre": "Internet ecsplorer 8",
        "icono": "img/icono-ecsplorer.png",
        "etiquetas": [("Próximamente", "naranja")],
        "resumen": "Un navegador retro con el aspecto de <b>Windows XP</b>, pero con un motor moderno por dentro.",
        "botones": [("Descarga próximamente", None, "gris")],
        "galeria": [
            ("img/capturas/ecsplorer-busqueda.jpg", "Buscando con Ecsplora: la ventana de Windows XP, las barras de Favoritos y de comandos, y las pestañas."),
            ("img/capturas/ecsplorer-inicio.jpg", "Ecsplora, la página de inicio, con estilo de buscador de 2008."),
        ],
        "secciones": [
            ("¿Qué es?", """
<p>Internet ecsplorer 8 es un navegador hecho con <b>Electron</b> (Chromium) que parece sacado de Windows XP: ventana con el tema <b>Luna</b>, barra de título azul y botones de minimizar, maximizar y cerrar de la época.</p>"""),
            ("Lo que tiene", """
<ul>
<li>Botones redondos de <b>Atrás y Adelante</b> con historial.</li>
<li>Barra de direcciones con candado HTTPS, Actualizar y Detener, y búsqueda en Google.</li>
<li>Barra de menús (Archivo, Edición, Ver, Favoritos, Herramientas, Ayuda), barra de Favoritos y barra de comandos.</li>
<li>Pestañas y descargas.</li>
<li><b>Ecsplora</b>, una página de inicio con aspecto de buscador de 2008 y su contador de visitas.</li>
</ul>"""),
            ("Descarga", "<p>Habrá instalador y versión portable para Windows. La descarga saldrá aquí pronto.</p>"),
        ],
    },
    {
        "archivo": "dvd.html",
        "nombre": "DVD Bouncing Logo",
        "icono": "img/icono-dvd.png",
        "etiquetas": [("Disponible", "verde")],
        "resumen": "El clásico logo de DVD rebotando por la pantalla, como app de Windows y como salvapantallas.",
        "botones": [
            ("<span class='ico ico-descargar' aria-hidden='true'></span>Descargar", "https://github.com/ActerMario/DVD-Bouncing-Logo/releases/latest", "azul"),
            ("Código", "https://github.com/ActerMario/DVD-Bouncing-Logo", "blanco"),
        ],
        "galeria": [
            ("img/capturas/dvd-logo.jpg", "El logo que va rebotando y cambiando de color."),
        ],
        "secciones": [
            ("¿Qué es?", """
<p>El logo de DVD de toda la vida, rebotando de un lado a otro de la pantalla a unos 60 FPS. Está hecho en <b>Python</b> con tkinter y Pillow, y viene en dos versiones.</p>"""),
            ("Dos versiones", """
<ul>
<li><b>App de Windows</b> (<code>dvd.exe</code>): una ventana que abres cuando quieras.</li>
<li><b>Salvapantallas</b> (<code>DVD.scr</code>): un salvapantallas de Windows de verdad, con panel de configuración.</li>
</ul>"""),
            ("Opciones del salvapantallas", """
<ul>
<li>Velocidad del logo y paleta de colores.</li>
<li>El color puede no cambiar nunca, cambiar al rebotar o cambiar cada cierto tiempo.</li>
<li>Puedes poner tu propia imagen (.png, .jpg, .gif, .bmp…).</li>
<li>Opción para que el fondo también cambie de color.</li>
<li>Se cierra al pulsar una tecla o hacer clic, con margen para que no se cierre si mueves un poco el ratón.</li>
</ul>"""),
        ],
        "novedades": "ActerMario/DVD-Bouncing-Logo",
    },
    {
        "archivo": "sopa-de-letras.html",
        "nombre": "Sopa de Letras",
        "icono": "img/icono-sopa.png",
        "etiquetas": [("Disponible", "verde")],
        "resumen": "Sopas de letras para jugar en el navegador, con biblioteca por temas y para crear las tuyas.",
        "botones": [
            ("<span class='ico ico-jugar' aria-hidden='true'></span>Jugar", "https://actermario.github.io/Sopas-de-Letras/", "amarillo"),
            ("Código", "https://github.com/ActerMario/Sopas-de-Letras", "blanco"),
        ],
        "galeria": [
            ("img/capturas/sopa-biblioteca.jpg", "La biblioteca: elige una sopa por tema."),
            ("img/capturas/sopa-juego.jpg", "Jugando: encuentra las palabras de la lista."),
        ],
        "secciones": [
            ("¿Qué es?", """
<p>Un juego de sopa de letras para el navegador. Eliges una sopa de la biblioteca y buscas las palabras escondidas en la cuadrícula.</p>"""),
            ("Lo que tiene", """
<ul>
<li><b>Biblioteca</b> con sopas por temas (animales, comida, colores, deportes…) y buscador.</li>
<li>Tres formas de jugar: con <b>teclado</b>, a <b>mano libre</b> o a mano con ayuda de la IA.</li>
<li>Botón <b>Crear</b> para hacer tus propias sopas de letras.</li>
<li>Paleta de colores accesible y tamaño de letra ajustable.</li>
<li>Exportar la sopa como imagen y hacer copias de seguridad.</li>
</ul>"""),
        ],
    },
    {
        "archivo": "verity.html",
        "nombre": "Verity",
        "icono": "img/icono-verity.png",
        "etiquetas": [("Disponible", "verde")],
        "resumen": "Una IA con la que puedes hablar escribiendo o con el micrófono, y que te contesta con su propia voz.",
        "botones": [
            ("<span class='ico ico-jugar' aria-hidden='true'></span>Abrir", "https://actermario.github.io/TalkToVerity/", "amarillo"),
            ("Código", "https://github.com/ActerMario/TalkToVerity", "blanco"),
        ],
        "galeria": [
            ("img/capturas/verity-caja.jpg", "Al entrar: toca la caja para despertar a Verity."),
            ("img/capturas/verity-chat.jpg", "Hablando con Verity."),
        ],
        "secciones": [
            ("¿Qué es?", """
<p>Verity es una asistente a la que puedes preguntar sobre Minecraft o sobre lo que quieras. Escríbele o háblale con el micrófono y te contesta, con su voz si la activas.</p>"""),
            ("Cómo se usa", """
<ul>
<li>Abre la página y <b>toca la caja</b> para que salga Verity.</li>
<li>Pega tu clave de <b>Groq</b> (gratis en console.groq.com) en «Clave de Groq». Se guarda solo en tu navegador.</li>
<li>Opcional: pon una clave de <b>Fish Audio</b> para que hable con su voz; si no, usa la voz del navegador.</li>
<li>Tiene historia, inventario de objetos y el cielo cambia con el tiempo.</li>
</ul>"""),
        ],
    },
]


# Preguntas frecuentes de cada proyecto (pregunta, respuesta en HTML)
PREGUNTAS = {
    "smmwe-web.html": [
        ("¿Es gratis?", "<p>Sí, es gratis y siempre lo será. Si alguien te lo ha vendido, te han estafado.</p>"),
        ("¿Necesito una cuenta?", "<p>Para crear y jugar tus niveles, no. Para <b>Niveles Mundiales</b>, amigos, chat y multijugador en red sí: la cuenta se crea dentro del propio juego.</p>"),
        ("¿Se puede jugar sin internet?", "<p>Sí. La <b>app de Android</b> funciona sin internet. En Windows, descarga el <code>.zip</code> de la última versión, descomprímelo y abre <code>Iniciar servidor.bat</code>. Lo online (Niveles Mundiales, multijugador en red) sí necesita conexión.</p>"),
        ("¿Funciona en el móvil?", "<p>Sí. Puedes jugar en el navegador del móvil o instalar una de las dos APK de Android: <b>estirado</b> (pantalla completa) o <b>bordes</b> (proporción original). Se pueden tener las dos.</p>"),
        ("¿Cómo me actualizo?", "<p>La web siempre está en la última versión. Las APK de Android se actualizan solas. El <code>.zip</code> de Windows hay que descargarlo otra vez cuando sale una versión nueva.</p>"),
        ("¿Puedo abrir mis niveles de la 3.5.1?", "<p>Sí, el juego lee los niveles <code>.swe</code> con el formato de la 3.5.1.</p>"),
    ],
    "smmwe2.html": [
        ("¿Cuándo sale?", "<p>Todavía no hay fecha. Está en desarrollo; cuando haya una versión para descargar saldrá aquí y en el canal.</p>"),
        ("¿Es lo mismo que SMM:WE Web?", "<p>No. SMM:WE Web es el port de la 3.5.1 para el navegador. SMM:WE 2 es un juego aparte, con su propio menú, su propio editor y sus propios gráficos, y será una app para Windows y Android.</p>"),
        ("¿Tendrá online?", "<p>Sí, es una de las cosas previstas.</p>"),
        ("¿Será gratis?", "<p>Sí, como todos mis proyectos.</p>"),
    ],
    "ecsplorer.html": [
        ("¿Es Internet Explorer de verdad?", "<p>No. Solo se parece por fuera. Por dentro usa <b>Chromium</b>, un motor moderno, así que las webs de hoy funcionan bien.</p>"),
        ("¿Cuándo se puede descargar?", "<p>Pronto. Saldrá aquí con instalador y versión portable.</p>"),
        ("¿En qué sistemas funciona?", "<p>En Windows.</p>"),
    ],
    "dvd.html": [
        ("¿Cómo instalo el salvapantallas?", "<p>Descarga <code>DVD.scr</code>, haz clic derecho sobre él y elige <b>Instalar</b>. Después puedes elegirlo y configurarlo en la configuración del protector de pantalla de Windows.</p>"),
        ("Windows me avisa al abrirlo, ¿es normal?", "<p>Sí, porque el programa no está firmado. Pulsa <b>Más información</b> y luego <b>Ejecutar de todas formas</b>. El código está en GitHub para que lo veas.</p>"),
        ("¿Puedo poner otro logo?", "<p>Sí, en el panel de configuración del salvapantallas puedes elegir cualquier imagen (.png, .jpg, .gif, .bmp…).</p>"),
    ],
    "sopa-de-letras.html": [
        ("¿Necesito cuenta?", "<p>No, se juega directamente en el navegador.</p>"),
        ("¿Dónde se guardan mis sopas?", "<p>En tu navegador. Para no perderlas, usa <b>Exportar copia (.json)</b> y luego <b>Importar copia</b> en otro navegador u ordenador.</p>"),
        ("¿Funciona en el móvil?", "<p>Sí, se puede jugar en el navegador del móvil.</p>"),
    ],
    "verity.html": [
        ("¿Es gratis?", "<p>La página sí. Necesitas una clave de <b>Groq</b>, que se consigue gratis en console.groq.com (con límites de uso). La voz de Fish Audio es opcional.</p>"),
        ("¿Dónde se guarda mi clave?", "<p>Solo en tu navegador. La clave de Groq se manda únicamente a Groq. La de Fish Audio pasa por un proxy público, así que no es del todo privada mientras uses la voz.</p>"),
        ("No me funciona el micrófono", "<p>El reconocimiento de voz va mejor en <b>Chrome</b> o <b>Edge</b>. Acuérdate de darle permiso a la página para usar el micrófono.</p>"),
    ],
}

# Pregunta solo para los juegos de Mario (SMM:WE Web y SMM:WE 2)
PREGUNTA_NINTENDO = ("¿Esto es de Nintendo?",
    "<p>No. Son proyectos de fans, gratis y sin ánimo de lucro, y no tienen nada que ver con Nintendo. "
    "Super Mario y sus personajes son de Nintendo.</p>")

PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{nombre} · Acter Mario</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{nombre} · Acter Mario">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://actermario.github.io/{imagen_og}">
<meta name="theme-color" content="#8610DA">
<link rel="icon" href="img/favicon.png">
<link rel="stylesheet" href="estilo.css">
</head>
<body class="pagina-proyecto">

<header class="cabecera cabecera-mini">
  <div class="cabecera-dentro">
    <a class="marca" href="index.html" title="Volver al inicio">
      <img class="avatar avatar-mini" src="img/perfil.png" alt="" width="56" height="56">
      <img src="img/logo-texto.png" alt="ACTER MARIO" class="logo-texto logo-mini">
    </a>
    <nav class="menu-mini">
      <a href="index.html">Inicio</a>
      <a href="index.html#proyectos">Proyectos</a>
      <a href="index.html#novedades">Novedades</a>
      <a href="{yt}" target="_blank" rel="noopener">YouTube</a>
    </nav>
  </div>
</header>

<main>
  <p class="migas"><a href="index.html#proyectos">← Todos los proyectos</a></p>

  <section class="ficha">
    <div class="ficha-cabeza">
      <img class="icono icono-grande" src="{icono}" alt="" width="112" height="112">
      <div>
        <h1>{nombre}</h1>
        <div>{etiquetas}</div>
        <p class="ficha-resumen">{resumen}</p>
        <div class="botones">{botones}</div>
        {archivos}
      </div>
    </div>
  </section>

  <section>
    <h2 class="titulo-seccion"><span class="moneda" aria-hidden="true"></span>Imágenes</h2>
    <div class="galeria">
{galeria}
    </div>
  </section>

{secciones}
{preguntas}
{novedades}
  <section>
    <h2 class="titulo-seccion"><span class="seta" aria-hidden="true"></span>Otros proyectos</h2>
    <div class="otros">
{otros}
    </div>
  </section>
</main>

<footer class="pie">
  <div class="goomba-camino" aria-hidden="true"><span class="goomba"></span></div>
  <div class="suelo" aria-hidden="true"></div>
  <div class="pie-texto">
    <p>Hecho por <b>Acter Mario</b> · <a href="{yt}" target="_blank" rel="noopener">YouTube</a> · <a href="{gh}" target="_blank" rel="noopener">GitHub</a></p>
    <p class="aviso">Proyectos de fans sin ánimo de lucro. Super Mario es una marca de Nintendo; esta página no está relacionada con Nintendo.</p>
  </div>
</footer>

<div class="visor" id="visor" hidden>
  <button class="visor-cerrar" type="button" aria-label="Cerrar">✕</button>
  <img alt="">
  <p class="visor-texto"></p>
</div>

<script src="app.js"></script>
</body>
</html>
"""


def boton(texto, url, color):
    if url is None:
        return '<span class="boton boton-%s" aria-disabled="true">%s</span>' % (color, texto)
    return '<a class="boton boton-%s" href="%s" target="_blank" rel="noopener">%s</a>' % (color, url, texto)


def etiqueta(texto, tipo):
    if tipo == "version":
        return '<span class="etiqueta" id="version-smmwe">%s</span>' % texto
    return '<span class="etiqueta etiqueta-%s">%s</span>' % (tipo, texto)


def quitar_html(s):
    import re
    return html.escape(re.sub(r"<[^>]+>", "", s), quote=True)


def main():
    for p in PROYECTOS:
        galeria = "\n".join(
            '      <figure><a href="%s" class="foto"><img src="%s" alt="%s" loading="lazy"></a><figcaption>%s</figcaption></figure>'
            % (src, src, html.escape(txt, quote=True), txt)
            for src, txt in p["galeria"])
        secciones = "\n".join(
            '  <section>\n    <h2 class="titulo-seccion"><span class="ico ico-estrella" aria-hidden="true"></span>%s</h2>\n    <div class="texto">%s\n    </div>\n  </section>\n'
            % (t, c) for t, c in p["secciones"])
        nov = ""
        if p.get("novedades"):
            nov = ('  <section>\n    <h2 class="titulo-seccion"><span class="seta" aria-hidden="true"></span>Novedades</h2>\n'
                   '    <div id="lista-novedades" class="novedades" data-repo="%s" data-nombre="%s">\n'
                   '      <p class="cargando">Cargando novedades…</p>\n    </div>\n  </section>\n') % (p["novedades"], p["nombre"])
        lista = PREGUNTAS.get(p["archivo"], []) + ([PREGUNTA_NINTENDO] if p["archivo"] in ("smmwe-web.html", "smmwe2.html") else [])
        preguntas = ('  <section>\n    <h2 class="titulo-seccion"><span class="interrogacion bloque" aria-hidden="true"></span>Preguntas</h2>\n'
                     '    <div class="cabecera-preguntas"><img class="noentiendo" src="img/noentiendo.png" alt="Noentiendo" width="360" height="72">'
                     '<p>¿No entiendes algo? Aquí tienes las respuestas.</p></div>\n'
                     '    <div class="preguntas">\n%s\n    </div>\n  </section>\n') % "\n".join(
            '      <details class="pregunta"><summary>%s</summary><div class="respuesta">%s</div></details>' % (q, r) for q, r in lista)
        otros = "\n".join(
            '      <a class="otro" href="%s"><img class="icono" src="%s" alt="" width="48" height="48"><span>%s</span></a>'
            % (o["archivo"], o["icono"], o["nombre"]) for o in PROYECTOS if o is not p)
        archivos = '<div class="descargas" id="archivos-smmwe" hidden></div>' if p["archivo"] == "smmwe-web.html" else ""
        pagina = PLANTILLA.format(
            nombre=p["nombre"], desc=quitar_html(p["resumen"]), imagen_og=p["galeria"][0][0],
            yt=YT, gh=GH, icono=p["icono"],
            etiquetas="".join(etiqueta(*e) for e in p["etiquetas"]),
            resumen=p["resumen"], botones="".join(boton(*b) for b in p["botones"]),
            archivos=archivos, galeria=galeria, secciones=secciones, preguntas=preguntas, novedades=nov, otros=otros)
        with open(os.path.join(RAIZ, p["archivo"]), "w", encoding="utf-8", newline="\n") as f:
            f.write(pagina)
        print("escrito", p["archivo"])


if __name__ == "__main__":
    main()
