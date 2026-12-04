"""Gera assets/banner.svg na identidade visual de borgonove.com.

Uso: python tools/gen_banner.py
Busca as contribuições públicas do GitHub e a fonte Inter (só as letras usadas)
e grava tudo embutido no SVG, para ele ficar igual em qualquer navegador.
"""
import base64, io, re, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USER = "EricoBorgonove"
LOGO_URL = "https://www.borgonove.com/assets/logo-hA5fJ8Du.png"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"}

W, H = 1200, 500
NAVY, NAVY2 = "#050816", "#0b2a3c"
INK, MUTED, LINE = "#e9f0fa", "#a8b6ca", "#1e293b"
CYAN, BLUE, ORANGE = "#22d3ee", "#3b82f6", "#f25c05"
LEVELS = ["#14233a", "#0e7490", "#06b6d4", "#22d3ee", "#a5f3fc"]
FONT = "Inter,'Segoe UI',system-ui,-apple-system,Arial,sans-serif"


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()


def contributions():
    html = get(f"https://github.com/users/{USER}/contributions").decode("utf-8")
    days = re.findall(r'data-date="([\d-]+)" id="contribution-day-component-(\d+)-(\d+)" data-level="(\d)"', html)
    cells = [(int(c), int(r), int(lv), d) for d, r, c, lv in days]
    total = sum(int(n) for n in re.findall(r"(\d+) contributions? on", html))
    return cells, total


def logo_b64():
    from PIL import Image
    im = Image.open(io.BytesIO(get(LOGO_URL))).convert("RGBA")
    h = 64
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode(), im.width / h


def inter_fontface(text):
    chars = "".join(sorted(set(text)))
    q = urllib.parse.quote(chars)
    css = get(f"https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800;900&text={q}").decode()
    out = []
    for block in re.findall(r"@font-face\s*{[^}]+}", css):
        weight = re.search(r"font-weight:\s*(\d+)", block).group(1)
        url = re.search(r"url\((https:[^)]+)\)", block).group(1)
        data = base64.b64encode(get(url)).decode()
        out.append(f"@font-face{{font-family:Inter;font-weight:{weight};"
                   f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")
    return "".join(out)


def main():
    cells, total = contributions()
    logo, ratio = logo_b64()

    t = {
        "kicker": "ÉRICO BORGONOVE",
        "h1": "Software, ensino e",
        "h2": "inteligência artificial",
        "sub": "Professor universitário · Analista de Sistemas · Desenvolvedor · Mestrando · Pesquisador em IA",
        "pills": ["Docência", "Desenvolvimento", "Pesquisa em IA"],
        "place": "Manaus · AM",
        "count": f"{total:,}".replace(",", ".") + " contribuições no último ano",
        "legend": "menos mais github.com/EricoBorgonove borgonove.tech",
        "upd": f"atualizado em {date.today():%d/%m/%Y}",
    }
    fonts = inter_fontface("".join(v if isinstance(v, str) else "".join(v) for v in t.values()) + "0123456789·/.")

    P = []
    A = P.append
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
      f'aria-label="Érico Borgonove: software, ensino e inteligência artificial. {t["count"]}.">')
    A("<title>Érico Borgonove · borgonove.tech</title>")
    A(f"""<style>{fonts}
  text {{ font-family:{FONT}; }}
  .spin {{ animation: spin 60s linear infinite; transform-origin: 1010px 215px; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  .float {{ animation: float 7s ease-in-out infinite; }}
  @keyframes float {{ 50% {{ transform: translateY(-8px); }} }}
  .on {{ animation: wave 7s ease-in-out infinite; }}
  @keyframes wave {{ 0%,12%,100% {{ opacity:1; }} 5% {{ opacity:.25; }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation:none !important; }} }}
</style>""")
    A(f"""<defs>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <radialGradient id="bg" cx="50%" cy="85%" r="85%">
    <stop offset="0" stop-color="{NAVY2}"/><stop offset="1" stop-color="{NAVY}"/>
  </radialGradient>
  <linearGradient id="grad" x1="0" x2="1">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{BLUE}"/>
  </linearGradient>
  <pattern id="stripes" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
    <rect width="3" height="8" fill="#1b2a44"/>
  </pattern>
</defs>""")
    A('<g clip-path="url(#frame)">')
    A(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')

    # --- decorações do site: traços diagonais, anel tracejado, grade de pontos, círculo listrado, aro ---
    A(f'<g stroke="{LINE}" stroke-width="5" stroke-linecap="round" opacity=".55">')
    for i in range(6):
        A(f'<line x1="{-20 + i * 4}" y1="{-10 + i * 16}" x2="{150 - i * 10}" y2="{20 + i * 22}"/>')
    A("</g>")
    A(f'<g class="spin" opacity=".9">')
    for k in range(24):
        A(f'<rect x="1004" y="105" width="12" height="28" rx="2" fill="{LINE}" transform="rotate({k * 15} 1010 215)"/>')
    A("</g>")
    A(f'<g fill="#1f3550" class="float">')
    for r in range(5):
        for c in range(6):
            if (r + c) % 2 == 0 or r == 2:
                A(f'<circle cx="{850 + c * 22}" cy="{60 + r * 22}" r="4"/>')
    A("</g>")
    A('<circle cx="1180" cy="120" r="70" fill="url(#stripes)" opacity=".8"/>')
    A(f'<circle cx="1120" cy="330" r="34" fill="none" stroke="{LINE}" stroke-width="12" opacity=".8"/>')

    # --- barra superior, como a navegação do site ---
    A(f'<rect x="40" y="28" width="1120" height="68" rx="16" fill="{NAVY}" fill-opacity=".55" stroke="{LINE}"/>')
    lh = 30
    A(f'<image x="66" y="{62 - lh / 2:.0f}" width="{lh * ratio:.0f}" height="{lh}" href="data:image/png;base64,{logo}"/>')
    x = 1136
    pw = 128
    A(f'<rect x="{x - pw}" y="44" width="{pw}" height="36" rx="10" fill="{CYAN}"/>'
      f'<text x="{x - pw / 2}" y="67" text-anchor="middle" font-size="15" font-weight="600" fill="{NAVY}">{t["place"]}</text>')
    x -= pw + 10
    for label in reversed(t["pills"]):
        w = 26 + len(label) * 8.6
        A(f'<rect x="{x - w:.0f}" y="44" width="{w:.0f}" height="36" rx="10" fill="none" stroke="#334155"/>'
          f'<text x="{x - w / 2:.0f}" y="67" text-anchor="middle" font-size="15" font-weight="600" fill="{INK}">{label}</text>')
        x -= w + 10

    # --- título ---
    A(f'<text x="64" y="150" font-size="14" font-weight="800" letter-spacing="3" fill="{CYAN}">{t["kicker"]}</text>')
    A(f'<text x="62" y="206" font-size="54" font-weight="900" letter-spacing="-1.5" fill="{INK}">{t["h1"]}</text>')
    A(f'<text x="62" y="264" font-size="54" font-weight="900" letter-spacing="-1.5" fill="url(#grad)">{t["h2"]}</text>')
    A(f'<text x="64" y="300" font-size="17" font-weight="400" fill="{MUTED}">{t["sub"]}</text>')

    # --- quadrinhos de contribuição (dados reais) ---
    cs, gap = 13, 4
    gx, gy = 64, 352
    cols = max(c for c, *_ in cells) + 1
    A(f'<text x="{gx}" y="{gy - 14}" font-size="14" font-weight="600" fill="{INK}">{t["count"]}</text>')
    A(f'<text x="{gx + cols * (cs + gap) - gap}" y="{gy - 14}" text-anchor="end" font-size="12" fill="#64748b">{t["upd"]}</text>')
    for c, r, lv, d in cells:
        cls = ' class="on"' if lv else ""
        delay = f' style="animation-delay:{c * 0.05:.2f}s"' if lv else ""
        A(f'<rect{cls}{delay} x="{gx + c * (cs + gap)}" y="{gy + r * (cs + gap)}" width="{cs}" height="{cs}" rx="3" '
          f'fill="{LEVELS[lv]}"><title>{d}</title></rect>')
    lx = gx + cols * (cs + gap) - gap - 34
    A(f'<text x="{lx + 34}" y="{gy + 7 * (cs + gap) + 22}" text-anchor="end" font-size="12" fill="#64748b">mais</text>')
    ly = gy + 7 * (cs + gap) + 12
    A(f'<text x="{lx - 5 * (cs + gap) - 8}" y="{ly + 10}" text-anchor="end" font-size="12" fill="#64748b">menos</text>')
    for i, col in enumerate(LEVELS):
        A(f'<rect x="{lx - (5 - i) * (cs + gap) + gap}" y="{ly}" width="{cs}" height="{cs}" rx="3" fill="{col}"/>')
    A(f'<text x="{gx}" y="{ly + 10}" font-size="12" fill="#64748b">github.com/{USER} · <tspan fill="{ORANGE}">borgonove.tech</tspan></text>')

    A("</g>")
    A(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{LINE}"/>')
    A("</svg>")
    (ROOT / "assets" / "banner.svg").write_text("\n".join(P), encoding="utf-8")
    print("ok", total, "contribuições,", len(cells), "dias")


if __name__ == "__main__":
    main()
