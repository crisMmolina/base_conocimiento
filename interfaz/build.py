"""Base de conocimiento de Pulso Urbano: revisa las notas y sirve la interfaz en local.

  python3 interfaz/build.py            # revisa notas (frontmatter y enlaces [[...]])
  python3 interfaz/build.py --serve    # además sirve http://localhost:8000 con recarga en vivo

En GitHub la interfaz lee las notas directo del repo; esto es solo para ver cambios
locales antes de hacer push.
"""
import json
import os
import re
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler

AQUI = os.path.dirname(os.path.abspath(__file__))
NOTAS = os.path.join(AQUI, "..", "notas")
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
CAMPOS = ("titulo", "tipo", "estado")


def leer():
    notas = {}
    for f in sorted(os.listdir(NOTAS)):
        if f.endswith(".md"):
            with open(os.path.join(NOTAS, f), encoding="utf-8") as fh:
                notas[f[:-3]] = fh.read()
    return notas


def revisar(notas):
    problemas = []
    for slug, txt in notas.items():
        m = re.match(r"^---\s*\n(.*?)\n---", txt, re.S)
        if not m:
            problemas.append("%s: sin frontmatter" % slug)
        else:
            for c in CAMPOS:
                if not re.search(r"^%s:" % c, m.group(1), re.M):
                    problemas.append("%s: falta '%s'" % (slug, c))
        for l in LINK.findall(txt):
            if l.strip() not in notas:
                problemas.append("%s: enlace a nota inexistente [[%s]]" % (slug, l.strip()))
    return problemas


def datos():
    notas = leer()
    version = str(max(os.path.getmtime(os.path.join(NOTAS, s + ".md")) for s in notas)) + str(len(notas))
    return json.dumps({"version": version, "notas": notas}, ensure_ascii=False).encode("utf-8")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        SimpleHTTPRequestHandler.__init__(self, *a, directory=AQUI, **k)

    def do_GET(self):
        if self.path.split("?")[0] == "/datos.json":
            body = datos()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            SimpleHTTPRequestHandler.do_GET(self)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    notas = leer()
    problemas = revisar(notas)
    print("%d notas" % len(notas))
    for p in problemas:
        print("  ! " + p)
    if not problemas:
        print("  sin problemas")
    if "--serve" in sys.argv:
        print("Sirviendo en http://localhost:8000 (Ctrl+C para salir)")
        HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
    elif problemas:
        sys.exit(1)
