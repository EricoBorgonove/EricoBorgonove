import math, random, sys

random.seed(7)
W, H = 1200, 420
out = sys.argv[1]

BG = "#0b0d0c"
CREAM = "#efe6d6"
MUTED = "#8a8174"
NEGRO = ["#2a170c", "#3b2213", "#4d2d18", "#5e3820"]
SOLI = ["#b88650", "#c99a5b", "#d8ad70", "#e6c48d"]
SEAM = "#f3d9a8"
MONO = "'JetBrains Mono','Fira Code',Consolas,Menlo,monospace"
SERIF = "Georgia,'Times New Roman',serif"

def stream(y0, y1, y2, wob):
    # from left edge, bend into the meeting point (x=560), then run to the right edge
    return (f"M -40,{y0:.1f} C 220,{y0:.1f} 330,{y1:.1f} 560,{y1:.1f} "
            f"C 760,{y1:.1f} 840,{y1 + wob:.1f} 1000,{(y1 + y2) / 2 + wob:.1f} "
            f"S 1160,{y2:.1f} 1240,{y2:.1f}")

N = 9
negro_paths, soli_paths = [], []
for i in range(N):
    negro_paths.append(stream(196 + i * 7, 300 + i * 4.2, 292 + i * 4.2, -10))
    soli_paths.append(stream(392 + i * 7, 342 + i * 4.2, 334 + i * 4.2, -10))

css = f"""
<style>
  .flow {{ fill:none; stroke-linecap:round; }}
  .n {{ animation: run 9s linear infinite; }}
  .s {{ animation: run 3.6s linear infinite; }}
  @keyframes run {{ to {{ stroke-dashoffset: -400; }} }}
  .node {{ animation: pulse 3.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes pulse {{ 0%,100% {{ opacity:.35; transform: scale(.8); }} 50% {{ opacity:1; transform: scale(1.15); }} }}
  .blink {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity:0; }} }}
  .fade {{ opacity:0; animation: fadein 1.2s ease-out forwards; }}
  @keyframes fadein {{ to {{ opacity:1; }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; opacity: 1 !important; }} }}
</style>"""

parts = []
A = parts.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
  f'aria-label="Érico Borgonove — Professor, desenvolvedor e pesquisador em IA. Manaus, Amazonas.">')
A("<title>Érico Borgonove — Encontro das Águas</title>")
A(css)
A("""<defs>
  <clipPath id="frame"><rect width="1200" height="420" rx="18"/></clipPath>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>
    <feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .85  0 0 0 .07 0"/>
  </filter>
  <radialGradient id="glow" cx="560" cy="330" r="420" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#c99a5b" stop-opacity=".16"/>
    <stop offset="1" stop-color="#c99a5b" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="fadeR" x1="0" x2="1">
    <stop offset=".55" stop-color="#fff"/><stop offset=".97" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="mR"><rect width="1200" height="420" fill="url(#fadeR)"/></mask>
</defs>""")
A('<g clip-path="url(#frame)">')
A(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
A('<rect width="1200" height="420" fill="url(#glow)"/>')

# faint topographic contours, top-right
for k in range(7):
    r = 60 + k * 34
    A(f'<ellipse cx="1080" cy="40" rx="{r * 1.5:.0f}" ry="{r:.0f}" fill="none" stroke="#1c1f1d" stroke-width="1"/>')

# ---- the rivers ----
A('<g mask="url(#mR)">')
# solid bodies first (low-opacity fills via thick strokes)
for i, d in enumerate(negro_paths):
    A(f'<path class="flow" d="{d}" stroke="{NEGRO[i % 4]}" stroke-width="5" opacity=".55"/>')
for i, d in enumerate(soli_paths):
    A(f'<path class="flow" d="{d}" stroke="{SOLI[i % 4]}" stroke-width="5" opacity=".28"/>')
# moving dashes
for i, d in enumerate(negro_paths):
    dash = random.choice(["2 18", "6 24", "1 12", "10 30"])
    delay = -random.uniform(0, 9)
    A(f'<path class="flow n" d="{d}" stroke="#7a4e2e" stroke-width="1.4" stroke-dasharray="{dash}" '
      f'style="animation-delay:{delay:.2f}s" opacity=".9"/>')
for i, d in enumerate(soli_paths):
    dash = random.choice(["2 14", "8 20", "1 9", "14 26"])
    delay = -random.uniform(0, 3.6)
    A(f'<path class="flow s" d="{d}" stroke="{SOLI[(i + 2) % 4]}" stroke-width="1.4" stroke-dasharray="{dash}" '
      f'style="animation-delay:{delay:.2f}s"/>')
# the seam: where the waters meet but do not mix
seam = "M 560,338.6 C " + stream(294, 338.6, 330.6, -10).split(" C ")[2]
A(f'<path class="flow" d="{seam}" stroke="{SEAM}" stroke-width=".8" stroke-dasharray="1 5" opacity=".7"/>')

# words drifting with the current
negro_words = "algoritmos · autômatos · estruturas de dados · taxonomia de bloom · psicometria · linguagens formais · machine learning · "
soli_words = "python · java · javascript · react · flask · fastapi · postgresql · mysql · docker · git · "
A(f'<path id="tN" d="{negro_paths[2]}" fill="none"/><path id="tS" d="{soli_paths[6]}" fill="none"/>')
A(f'<text font-family="{MONO}" font-size="10.5" fill="#a77a52" letter-spacing=".5" opacity=".85">'
  f'<textPath href="#tN">{negro_words * 2}<animate attributeName="startOffset" from="-100%" to="0%" dur="140s" repeatCount="indefinite"/></textPath></text>')
A(f'<text font-family="{MONO}" font-size="10.5" fill="#f1d7a6" letter-spacing=".5" opacity=".9">'
  f'<textPath href="#tS">{soli_words * 3}<animate attributeName="startOffset" from="-100%" to="0%" dur="60s" repeatCount="indefinite"/></textPath></text>')
A('</g>')

# river labels (left)
A(f'<g font-family="{MONO}" font-size="10" letter-spacing="1.5">'
  f'<text x="34" y="176" fill="#9b6c45">RIO NEGRO · 28°C · ~2 km/h</text>'
  f'<text x="34" y="190" fill="{MUTED}" opacity=".7">// teoria · pesquisa · ensino</text>'
  f'<text x="34" y="354" fill="#d8ad70">RIO SOLIMÕES · 22°C · ~6 km/h</text>'
  f'<text x="34" y="368" fill="{MUTED}" opacity=".7">// prática · código · produto</text>'
  '</g>')

# meeting point marker
A(f'<g font-family="{MONO}" font-size="10" letter-spacing="1.5">'
  f'<line x1="560" y1="250" x2="560" y2="330" stroke="{SEAM}" stroke-width=".8" stroke-dasharray="2 3" opacity=".6"/>'
  f'<circle cx="560" cy="336" r="3.5" fill="{SEAM}"><animate attributeName="r" values="3;7;3" dur="2.8s" repeatCount="indefinite"/>'
  f'<animate attributeName="opacity" values="1;.3;1" dur="2.8s" repeatCount="indefinite"/></circle>'
  f'<text x="568" y="258" fill="{SEAM}">ENCONTRO DAS ÁGUAS</text>'
  f'<text x="568" y="272" fill="{MUTED}">correm juntas sem se misturar — até virarem um só rio</text>'
  '</g>')

# ---- neural delta on the right: the river becomes a network ----
layers = [
    [(880, 120), (880, 170), (880, 220)],
    [(970, 90), (970, 140), (970, 190), (970, 240)],
    [(1060, 115), (1060, 165), (1060, 215)],
    [(1140, 165)],
]
A('<g>')
edges = []
for a, b in zip(layers, layers[1:]):
    for p in a:
        for q in b:
            edges.append((p, q))
for (p, q) in edges:
    A(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#2e2a24" stroke-width="1"/>')
# tributaries feeding the input layer from the river
for k, p in enumerate(layers[0]):
    A(f'<path d="M {760 + k * 20},{300 - k * 2} C 820,{300 - k * 2} 820,{p[1]} {p[0]},{p[1]}" fill="none" '
      f'stroke="{SOLI[k]}" stroke-width="1" stroke-dasharray="3 6" opacity=".6" class="flow s"/>')
# signal packets
random.seed(3)
for n in range(9):
    path = []
    p = random.choice(layers[0])
    path.append(p)
    for L in layers[1:]:
        p = random.choice(L)
        path.append(p)
    d = "M " + " L ".join(f"{x},{y}" for x, y in path)
    dur = random.uniform(2.6, 4.2)
    begin = random.uniform(0, 4)
    A(f'<circle r="2.2" fill="{SEAM}" opacity="0"><animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite" path="{d}"/>'
      f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle>')
for li, L in enumerate(layers):
    for ni, (x, y) in enumerate(L):
        col = "#f3d9a8" if li == len(layers) - 1 else ("#c99a5b" if li % 2 == 0 else "#8a5a36")
        A(f'<circle cx="{x}" cy="{y}" r="9" fill="{BG}" stroke="{col}" stroke-width="1.2"/>')
        A(f'<circle class="node" cx="{x}" cy="{y}" r="3.6" fill="{col}" style="animation-delay:{-(li * 0.6 + ni * 0.35):.2f}s"/>')
A('</g>')
A(f'<g font-family="{MONO}" font-size="9.5" letter-spacing="1.2" fill="{MUTED}">'
  '<text x="852" y="60">ENADE</text><text x="944" y="60">LLM · RAG</text><text x="1040" y="60">BLOOM</text>'
  f'<text x="1110" y="200" fill="{SEAM}">questões</text>'
  '</g>')

# ---- typography ----
A('<g>')
A(f'<text x="34" y="46" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{MUTED}">'
  f'03°08′S · 60°01′W — MANAUS, AMAZONAS, BRASIL</text>')
A(f'<text x="30" y="118" font-family="{SERIF}" font-size="68" fill="{CREAM}" letter-spacing="-1">'
  f'<tspan font-style="italic" fill="#e6c48d">Érico</tspan> Borgonove</text>')
A(f'<text x="34" y="150" font-family="{MONO}" font-size="12.5" letter-spacing=".6" fill="#c9bfae">'
  f'professor universitário · analista de sistemas · dev · mestrando · pesquisa em IA</text>')
A('</g>')

# terminal-ish prompt, bottom right
A(f'<text x="1166" y="404" text-anchor="end" font-family="{MONO}" font-size="11" fill="{MUTED}">'
  f'educação → software → inteligência<tspan fill="{SEAM}" class="blink"> ▍</tspan></text>')

A(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
A('</g>')
A(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#24211c"/>')
A('</svg>')

with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print("ok", out)
