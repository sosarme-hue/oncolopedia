"""Bloques que otros hilos añaden directamente a la web publicada (rama main), como «En la red» de prevenir.si.

El generador no los conoce y desaparecerían al reconstruir. Se guardan en tools/externos.json y build.py
los vuelve a poner justo antes de </main>.

  python3 tools/externos.py capturar <clon-de-main>   # antes de cada ronda: guarda los bloques <!-- X:inicio -->…<!-- X:fin -->
  python3 tools/externos.py aplicar <dist>            # lo llama build.py
Los bloques de congresos los gestiona el postbuild compartido y aquí se ignoran.
"""
import json, os, re, sys
J = os.path.join(os.path.dirname(os.path.abspath(__file__)), "externos.json")
PAT = re.compile(r"<!-- ([a-z0-9.\-]+):inicio -->.*?<!-- \1:fin -->", re.S)
IGNORAR = {"congresos"}

def cargar():
    return json.load(open(J, encoding="utf-8")) if os.path.exists(J) else {}

def capturar(web):
    d = cargar()
    for dp, _, fn in os.walk(web):
        if "/.git" in dp: continue
        for f in fn:
            if not f.endswith(".html"): continue
            p = os.path.join(dp, f); rel = os.path.relpath(p, web)
            s = open(p, encoding="utf-8").read()
            for m in PAT.finditer(s):
                if m.group(1) in IGNORAR: continue
                d.setdefault(rel, {})[m.group(1)] = m.group(0)
    json.dump(d, open(J, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    print("externos:", sum(len(v) for v in d.values()), "bloques en", len(d), "páginas")

def aplicar(web):
    n = 0
    for rel, bloques in cargar().items():
        p = os.path.join(web, rel)
        if not os.path.exists(p): continue
        s = open(p, encoding="utf-8").read()
        for clave, b in bloques.items():
            if f"<!-- {clave}:inicio -->" in s or "</main>" not in s: continue
            s = s.replace("</main>", b + "\n</main>", 1); n += 1
        open(p, "w", encoding="utf-8").write(s)
    print("externos: repuestos", n, "bloques")

if __name__ == "__main__":
    {"capturar": capturar, "aplicar": aplicar}[sys.argv[1]](sys.argv[2])
