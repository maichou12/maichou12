#!/usr/bin/env python3
"""Profil GitHub de Maïmouna Sarr — « des systèmes, pas seulement des interfaces ».

Modifie les données plus bas (PROJETS, COUCHES, PRINCIPES, LIENS…) puis relance :
    python3 build.py
Le script régénère README.md et toutes les images du dossier assets/.
"""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
A = ROOT / "assets"
A.mkdir(exist_ok=True)
USER = "maichou12"

ACC = "#2ECC71"
SANS = "'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "'IBM Plex Mono',ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
T = {
    "dark":  dict(bg="#070B0A", surf="#121A18", surf2="#1C2925", line="#243530", ink="#F4F7F5", soft="#A7B5AF", faint="#6F8078", accTxt="#2ECC71"),
    "light": dict(bg="#FFFFFF", surf="#F5F7F6", surf2="#E9F7EF", line="#E2E8E5", ink="#0F1714", soft="#5C6B64", faint="#7A8781", accTxt="#178A47"),
}
e = lambda s: html.escape(str(s), quote=True)

# ------------------------------------------------------------------ données
LIENS = [
    ("Portfolio", "https://maimouna.spawnix-m.com/"),
    ("LinkedIn", "https://www.linkedin.com/in/ma%C3%AFmouna-sarr"),
    ("E-mail", "mailto:maimasarr12@gmail.com"),
]

COUCHES = [  # (nom, rôle, technos)
    ("Interface", "ce que l'utilisateur touche", ["Angular", "React"]),
    ("Mobile", "dans la poche des gens", ["Flutter", "React Native"]),
    ("API", "le contrat entre les mondes", ["REST", "Laravel", "Spring Boot", "ASP.NET", "Django"]),
    ("Données", "la mémoire du système", ["MySQL", "PostgreSQL", "Oracle"]),
    ("Livraison", "pour que ça tienne en prod", ["Git", "CI/CD", "Docker", "Sécurité"]),
]

PROJETS = [  # (nom, ce que c'est, stack, url, mon rôle) — les 5 mis en avant
    ("FlashCafe", "Plateforme web professionnelle", "Laravel · Angular · MySQL", "https://flashcafe.sn/", "full-stack"),
    ("Écoles au Sénégal", "Plateforme éducative en ligne", "Laravel · Angular · MySQL", "https://web-eas.taggatma.com/home", "full-stack"),
    ("Talismeas Technologies", "La plateforme de l'entreprise", "Laravel · Angular · MySQL", "https://talismeas.tech/", "full-stack"),
    ("Camassas", "Plateforme web full-stack", "Laravel · Angular · MySQL", "https://camassas.com/", "full-stack"),
    ("Stade de Mbour", "Site officiel du club", "Laravel · Angular · MySQL", "https://www.stadedembour.com/", "full-stack"),
]
AUTRES = 4  # autres projets visibles sur le portfolio (Alphaba, Nawetane, Abass Fall, Khalifa Abacar Sarr)

PRINCIPES = [  # tirés de ton portfolio
    ("01", "Je pars du problème,", "pas du framework.", "Données, utilisateurs, contraintes : je cartographie avant de choisir comment bâtir."),
    ("02", "Je livre pour durer,", "pas pour une démo.", "Des plateformes, des API et des apps pensées pour être maintenues après la mise en ligne."),
]


# ------------------------------------------------------------------ helpers
def save(name, svg):
    (A / name).write_text(svg, encoding="utf-8")


def both(name, fn, *a):
    for th in T:
        save(f"{name}-{th}.svg", fn(th, *a))


def pic(name, alt, width, link=None):
    tag = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
           f'<img src="assets/{name}-light.svg" alt="{e(alt)}" width="{width}"></picture>')
    return f'<a href="{link}">{tag}</a>' if link else tag


def textw(s, size, mono=False):
    return len(s) * size * (0.6 if mono else 0.56)


# ------------------------------------------------------------------ hero
def hero():
    t = T["dark"]
    W, H = 880, 420
    mono = (ROOT / "mono.b64").read_text().strip()
    chips = [("Angular", 600, 132, 0), ("Laravel", 760, 150, 1.2), ("Flutter", 640, 368, 2.1)]
    chip_svg = ""
    for name, x, y, d in chips:
        w = textw(name, 12, True) + 34
        chip_svg += (f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="4.2s" begin="{d}s" repeatCount="indefinite"/>'
                     f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{t["surf"]}" stroke="{t["line"]}"/>'
                     f'<circle cx="{x+15}" cy="{y+15}" r="3.5" fill="{ACC}"/>'
                     f'<text x="{x+25}" y="{y+19.5}" font-family="{MONO}" font-size="12" fill="{t["ink"]}">{name}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<radialGradient id="glow" cx="0.83" cy="0.6" r="0.4"><stop offset="0" stop-color="{ACC}" stop-opacity="0.22"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#FFFFFF" stroke-opacity="0.035"/></pattern>
<clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
<clipPath id="u"><rect x="40" y="280" width="0" height="12"><animate attributeName="width" from="0" to="330" begin="0.8s" dur="1.2s" fill="freeze"/></rect></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{t['bg']}"/><rect width="{W}" height="{H}" fill="url(#grid)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>
<circle cx="730" cy="250" r="96" fill="{ACC}" fill-opacity="0.08"><animate attributeName="r" values="88;100;88" dur="5s" repeatCount="indefinite"/></circle>
<image x="626" y="200" width="208" height="102" xlink:href="data:image/png;base64,{mono}" href="data:image/png;base64,{mono}"/>
<text x="730" y="352" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2.4" fill="{t['soft']}">SOFTWARE ENGINEER</text>
{chip_svg}
<text x="40" y="112" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{ACC}">NANGA DEF ! JE SUIS</text>
<text x="38" y="166" font-family="{SANS}" font-size="50" font-weight="800" letter-spacing="-1.5" fill="{t['ink']}">Maïmouna Sarr</text>
<text x="40" y="198" font-family="{SANS}" font-size="16" fill="{t['soft']}">Ingénieure logiciel · Full-stack &amp; Mobile · Dakar</text>
<text x="40" y="244" font-family="{SANS}" font-size="23" font-weight="700" fill="{t['ink']}">Je construis des systèmes numériques,</text>
<text x="40" y="276" font-family="{SANS}" font-size="23" font-weight="700" fill="{ACC}">pas seulement des interfaces.</text>
<rect clip-path="url(#u)" x="40" y="284" width="330" height="3" rx="1.5" fill="{ACC}" opacity="0.55"/>
<rect x="40" y="320" width="356" height="36" rx="18" fill="{ACC}" fill-opacity="0.12" stroke="{ACC}" stroke-opacity="0.35"/>
<circle cx="62" cy="338" r="9" fill="{ACC}" opacity="0.3"><animate attributeName="r" values="4;10;4" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.5;0;0.5" dur="2s" repeatCount="indefinite"/></circle>
<circle cx="62" cy="338" r="4.5" fill="{ACC}"/>
<text x="78" y="343" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{t['ink']}">Disponible pour de nouvelles opportunités</text>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="19.5" fill="none" stroke="{t['line']}"/>
</svg>'''


# ------------------------------------------------------------------ pieces
def pill(th, label):
    t = T[th]
    w = textw(label, 13.5) + 52
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="38" viewBox="0 0 {w:.0f} 38">
<rect x="0.5" y="0.5" width="{w-1:.0f}" height="37" rx="18.5" fill="{t['surf']}" stroke="{t['line']}"/>
<text x="20" y="24" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{t['ink']}">{e(label)}</text>
<text x="{w-22:.0f}" y="24" font-family="{SANS}" font-size="14" font-weight="700" fill="{ACC}">↗</text>
</svg>''', w


def heading(th, num, eyebrow, title):
    t = T[th]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="92" viewBox="0 0 880 92">
<text x="0" y="40" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{t['accTxt']}">{num} — {e(eyebrow.upper())}</text>
<text x="0" y="76" font-family="{SANS}" font-size="27" font-weight="800" letter-spacing="-0.6" fill="{t['ink']}">{e(title)}</text>
</svg>'''


def couches(th):
    t = T[th]
    row, top, H = 66, 14, 14 + 66 * len(COUCHES) + 4
    out, spine_x = [], 30
    for i, (nom, role, tech) in enumerate(COUCHES):
        y = top + i * row
        out.append(f'<rect x="60" y="{y}" width="820" height="54" rx="14" fill="{t["surf"]}" stroke="{t["line"]}"/>'
                   f'<circle cx="{spine_x}" cy="{y+27}" r="6" fill="{t["bg"]}" stroke="{ACC}" stroke-width="2"/>'
                   f'<text x="82" y="{y+25}" font-family="{SANS}" font-size="16" font-weight="800" fill="{t["ink"]}">{e(nom)}</text>'
                   f'<text x="82" y="{y+43}" font-family="{SANS}" font-size="12" fill="{t["faint"]}">{e(role)}</text>')
        x = 300
        for tk in tech:
            w = textw(tk, 12.5, True) + 22
            out.append(f'<rect x="{x}" y="{y+14}" width="{w:.0f}" height="26" rx="13" fill="{ACC}" fill-opacity="0.1" stroke="{ACC}" stroke-opacity="0.3"/>'
                       f'<text x="{x+11}" y="{y+31.5}" font-family="{MONO}" font-size="12.5" fill="{t["accTxt"]}">{e(tk)}</text>')
            x += w + 8
    y1, y2 = top + 27, top + (len(COUCHES) - 1) * row + 27
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{H}" viewBox="0 0 880 {H}">
<path d="M{spine_x} {y1}V{y2}" stroke="{ACC}" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="4 5"/>
{''.join(out)}
<circle cx="{spine_x}" r="4" fill="{ACC}"><animate attributeName="cy" values="{y1};{y2};{y1}" dur="5s" repeatCount="indefinite"/></circle>
</svg>'''


def status_head(th):
    t = T[th]
    n = len(PROJETS)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="64" viewBox="0 0 880 64">
<rect x="0.5" y="0.5" width="879" height="63" rx="14" fill="{ACC}" fill-opacity="0.1" stroke="{ACC}" stroke-opacity="0.35"/>
<circle cx="30" cy="32" r="10" fill="{ACC}" opacity="0.25"><animate attributeName="r" values="5;12;5" dur="2.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.45;0;0.45" dur="2.2s" repeatCount="indefinite"/></circle>
<circle cx="30" cy="32" r="5.5" fill="{ACC}"/>
<text x="50" y="37.5" font-family="{SANS}" font-size="16" font-weight="800" fill="{t['ink']}">Des plateformes en ligne au Sénégal</text>
<text x="856" y="37" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t['soft']}">clique sur une ligne pour visiter ↗</text>
</svg>'''


def status_row(th, p, last):
    t = T[th]
    nom, desc, stack, url, role = p
    dom = url.split("//")[1].split("/")[0].replace("www.", "")
    rw = textw(role, 11.5, True) + 20
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="62" viewBox="0 0 880 62">
<path d="M0 61.5H880" stroke="{t['line']}" {'stroke-opacity="0"' if last else ''}/>
<circle cx="30" cy="31" r="4.5" fill="{ACC}"/>
<text x="50" y="27" font-family="{SANS}" font-size="15.5" font-weight="800" fill="{t['ink']}">{e(nom)}</text>
<text x="50" y="46" font-family="{SANS}" font-size="12.5" fill="{t['soft']}">{e(desc)}</text>
<text x="450" y="36" font-family="{MONO}" font-size="12" fill="{t['faint']}">{e(stack)}</text>
<rect x="{856-rw:.0f}" y="10" width="{rw:.0f}" height="22" rx="11" fill="{t['surf']}" stroke="{t['line']}"/>
<text x="{856-rw/2:.0f}" y="25" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{t['accTxt']}">{e(role)}</text>
<text x="856" y="50" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t['soft']}">{e(dom)}{' ↗' if url else ''}</text>
</svg>'''


def principes(th):
    t = T[th]
    W, cw, ch, g = 880, 434, 168, 12
    out = []
    for i, (n, a, b, body) in enumerate(PRINCIPES):
        x, y = (i % 2) * (cw + g), (i // 2) * (ch + g)
        words, lines, cur = body.split(), [], ""
        for wd in words:
            if textw(cur + " " + wd, 13.5) > cw - 52:
                lines.append(cur); cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines.append(cur)
        tl = "".join(f'<tspan x="{x+26}" dy="{0 if j == 0 else 20}">{e(l)}</tspan>' for j, l in enumerate(lines))
        out.append(f'<rect x="{x+0.5}" y="{y+0.5}" width="{cw-1}" height="{ch-1}" rx="16" fill="{t["surf"]}" stroke="{t["line"]}"/>'
                   f'<text x="{x+26}" y="{y+38}" font-family="{MONO}" font-size="12.5" fill="{t["accTxt"]}">{n}</text>'
                   f'<text x="{x+26}" y="{y+70}" font-family="{SANS}" font-size="19" font-weight="800" fill="{t["ink"]}">{e(a)}</text>'
                   f'<text x="{x+26}" y="{y+94}" font-family="{SANS}" font-size="19" font-weight="800" fill="{t["accTxt"]}">{e(b)}</text>'
                   f'<text y="{y+126}" font-family="{SANS}" font-size="13.5" fill="{t["soft"]}">{tl}</text>')
    H = ((len(PRINCIPES) + 1) // 2) * (ch + g) - g
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(out)}</svg>'


# ------------------------------------------------------------------ génération
save("hero.svg", hero())

pills_md = []
for label, url in LIENS:
    slug = label.lower().replace("-", "")
    for th in T:
        svg, w = pill(th, label)
        save(f"lien-{slug}-{th}.svg", svg)
    pills_md.append(pic(f"lien-{slug}", label, round(w), url))

SECTIONS = [("01", "Ma stack, couche par couche", "Un système, pas un écran"),
            ("02", "En production", "Ce que j'ai livré"),
            ("03", "Ma façon de travailler", "Ce qui me guide"),
            ("04", "Activité", "Sur GitHub")]
for i, (n, eb, tt) in enumerate(SECTIONS):
    both(f"titre-{n}", heading, n, eb, tt)

both("couches", couches)
both("status", status_head)
rows_md = []
for i, p in enumerate(PROJETS):
    name = f"projet-{i+1:02d}"
    both(name, status_row, p, i == len(PROJETS) - 1)
    rows_md.append(pic(name, f"{p[0]} — {p[1]}", 880, p[3]))
both("principes", principes)

stats = (f"https://github-stats-extended.vercel.app/api?username={USER}&hide_title=true&show_icons=true"
         f"&include_all_commits=true&bg_color=070B0A&title_color=2ECC71&icon_color=2ECC71&text_color=F4F7F5"
         f"&ring_color=2ECC71&hide_border=true&border_radius=16&card_width=500")
snake = f"https://raw.githubusercontent.com/{USER}/{USER}/output"
t = lambda n: pic(f"titre-{n}", dict((s[0], s[2]) for s in SECTIONS)[n], 880)

readme = f'''<!-- Généré par build.py : modifie build.py puis relance-le. -->
<a href="https://maimouna.spawnix-m.com/"><img src="assets/hero.svg" alt="Maïmouna Sarr — Ingénieure logiciel, Full-stack et Mobile, Dakar. Je construis des systèmes numériques, pas seulement des interfaces." width="880"></a>

{chr(10).join(pills_md)}

{t("01")}

{pic("couches", "Ma stack par couche : Interface (Angular, React), Mobile (Flutter, React Native), API (REST, Laravel, Spring Boot, ASP.NET, Django), Données (MySQL, PostgreSQL, Oracle), Livraison (Git, CI/CD, Docker, Sécurité)", 880)}

{t("02")}

{pic("status", "Des plateformes en ligne au Sénégal", 880)}
{chr(10).join(rows_md)}

<p align="right"><a href="https://maimouna.spawnix-m.com/#work"><b>+ {AUTRES} autres projets sur mon portfolio →</b></a></p>

{t("03")}

{pic("principes", "Je pars du problème, pas du framework. Je livre pour durer, pas pour une démo.", 880)}

{t("04")}

<picture><source media="(prefers-color-scheme: dark)" srcset="{snake}/github-snake-dark.svg"><img alt="Serpent des contributions" src="{snake}/github-snake.svg"></picture>

<p align="center"><sub>Fait à Dakar avec soin · <a href="https://maimouna.spawnix-m.com/">maimouna.spawnix-m.com</a></sub></p>
'''
(ROOT / "README.md").write_text(readme, encoding="utf-8")

wf = ROOT / ".github" / "workflows"
wf.mkdir(parents=True, exist_ok=True)
(wf / "snake.yml").write_text('''name: Serpent des contributions
on:
  schedule:
    - cron: "0 0 * * *"
  workflow_dispatch:
permissions:
  contents: write
jobs:
  snake:
    runs-on: ubuntu-latest
    steps:
      - uses: Platane/snk@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/github-snake.svg?palette=github-light&color_snake=#2ECC71&color_dots=#ebedf0,#c3f0d5,#8fe0b0,#52cf86,#2ECC71
            dist/github-snake-dark.svg?palette=github-dark&color_snake=#2ECC71&color_dots=#161b22,#0e3a22,#145c34,#1f8f4f,#2ECC71
      - uses: crazy-max/ghaction-github-pages@v4
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
''', encoding="utf-8")
print("ok", len(list(A.iterdir())), "images")
