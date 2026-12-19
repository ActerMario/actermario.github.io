# Guarda en novedades.json las versiones de los repos, para que la web las tenga
# aunque la API de GitHub falle (límite de 60 peticiones por hora sin cuenta).
# Lo ejecuta cada hora la GitHub Action .github/workflows/novedades.yml (con su token).
# A mano: python _generar/novedades.py
import json, os, re, urllib.request
from datetime import datetime, timezone

REPOS = ["ActerMario/SMMWE-web", "ActerMario/DVD-Bouncing-Logo"]
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def html_fijo(html):
    # Las imágenes subidas a las notas vienen con un enlace que caduca a los 5 minutos
    return re.sub(r"https://private-user-images\.githubusercontent\.com/\d+/\d+-([0-9a-f-]{36})\.\w+\?[^\"'\s]*",
                  r"https://github.com/user-attachments/assets/\1", html)


def pedir(repo):
    req = urllib.request.Request(
        "https://api.github.com/repos/%s/releases?per_page=10" % repo,
        headers={"Accept": "application/vnd.github.full+json", "User-Agent": "actermario.github.io"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        datos = json.load(r)
    return [{
        "tag": x["tag_name"], "nombre": x.get("name") or x["tag_name"], "url": x["html_url"],
        "fecha": x.get("published_at"), "cuerpo": x.get("body") or "", "html": html_fijo(x.get("body_html") or ""),
        "pre": x.get("prerelease", False),
        "archivos": [{"nombre": a["name"], "url": a["browser_download_url"], "tam": a["size"]}
                     for a in x.get("assets", [])],
    } for x in datos if not x.get("draft")]


salida = {"generado": datetime.now(timezone.utc).isoformat(timespec="seconds"),
          "repos": {repo: pedir(repo) for repo in REPOS}}
ruta = os.path.join(RAIZ, "novedades.json")
viejo = None
if os.path.exists(ruta):
    with open(ruta, encoding="utf8") as f:
        viejo = json.load(f)
if viejo and viejo.get("repos") == salida["repos"]:
    print("Sin cambios")
else:
    with open(ruta, "w", encoding="utf8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    print("novedades.json actualizado")
