"""Motor Meets Instagram slide kit.

Build slides as HTML with these helpers, then render them to 1080x1440 PNG/JPG with render().
Every slide is 1080x1440 (3:4). Images referenced in HTML must be paths relative to the
working folder you render from, or absolute file:// paths.

Usage (from any folder):
    import sys; sys.path.insert(0, '/home/claude/motormeets-social/kit')
    from mm import *
    html = page(top('THIS WEEKEND') + headline('Big ones', 'this weekend') + card(None, [...]) + foot(swipe()), n=1, total=5)
    render([html, ...], '/path/out', 'weekend')     # writes weekend-1-of-5.jpg ...
"""
import os, asyncio

KIT = os.path.dirname(os.path.abspath(__file__))
F = 'file://' + KIT + '/fonts/'
B = 'file://' + KIT + '/brand/'

GREEN = '#123B29'; YELLOW = '#F2B632'; CREAM = '#F3F0E8'; SAGE = '#D5E2DA'; INK = '#15171A'

CSS = f'''
@font-face{{font-family:BC;font-weight:700;src:url({F}barlow-condensed-latin-700-normal.woff2)}}
@font-face{{font-family:BC;font-weight:800;src:url({F}barlow-condensed-latin-800-normal.woff2)}}
''' + ''.join(f'@font-face{{font-family:AR;font-weight:{w};src:url({F}archivo-latin-{w}-normal.woff2)}}' for w in (400, 500, 600, 700)) + f'''
body{{margin:0}} *{{box-sizing:border-box}}
.s{{width:1080px;height:1440px;background:{GREEN};font-family:AR;color:#fff;padding:80px;display:flex;flex-direction:column;gap:46px;position:relative;overflow:hidden;z-index:0}}
.ring{{position:absolute;right:-280px;top:-260px;width:820px;height:820px;border-radius:50%;border:70px solid rgba(255,255,255,.045);z-index:-1}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.logo{{height:62px;width:268px;display:block}}
.badge{{background:{YELLOW};color:{INK};font-family:BC;font-weight:800;font-size:30px;letter-spacing:3px;padding:10px 20px;border-radius:10px}}
.eye{{font-family:BC;font-weight:700;font-size:32px;letter-spacing:4px;color:{YELLOW}}}
h1{{margin:0;font-family:BC;font-weight:800;font-size:140px;line-height:.86;text-transform:uppercase}}
.y{{color:{YELLOW}}}
.loc{{display:flex;align-items:center;gap:14px;font-size:32px;color:{SAGE}}}
.card{{background:{CREAM};border-radius:28px;overflow:hidden;color:{INK};box-shadow:0 30px 70px rgba(0,0,0,.35);display:flex;flex-direction:column;flex-shrink:0}}
.ch{{padding:22px 34px;background:#fff;border-bottom:1px solid #DEDACF;font-family:BC;font-weight:800;font-size:34px;letter-spacing:1px;text-transform:uppercase;color:{GREEN}}}
.row{{display:grid;grid-template-columns:200px minmax(0,1fr);gap:16px;align-items:center;padding:27px 34px;border-top:1px solid #E6E2D8}}
.row:first-of-type{{border-top:0}}
.k{{font-family:BC;font-weight:800;font-size:33px;color:{GREEN};letter-spacing:1px}}
.v{{font-weight:700;font-size:35px;line-height:1.2}}
.sub{{font-weight:500;font-size:26px;color:#5B5F58;margin-top:4px}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:center}}
.ig{{font-size:30px;color:{SAGE};display:flex;align-items:center;gap:12px}}
.pill{{background:{YELLOW};color:{INK};font-weight:700;font-size:32px;padding:18px 32px;border-radius:999px}}
.num{{position:absolute;left:80px;bottom:36px;font-family:BC;font-weight:700;font-size:22px;letter-spacing:3px;color:rgba(213,226,218,.5)}}
'''

PIN = f'<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="{YELLOW}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"></path><circle cx="12" cy="10" r="2.5"></circle></svg>'
IGI = f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{YELLOW}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.5" cy="6.5" r="1"></circle></svg>'
ICON = {
    'flag': '<path d="M5 21V4"></path><path d="M5 4h12l-2.5 4L17 12H5"></path>',
    'coffee': '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"></path><path d="M16 11h2a2 2 0 0 1 0 4h-2"></path><path d="M8 3v3M12 3v3"></path>',
    'car': '<path d="M3 16v-3l2.2-5h13.6L21 13v3z"></path><circle cx="7.5" cy="16.5" r="2"></circle><circle cx="16.5" cy="16.5" r="2"></circle>',
    'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-2.5z"></path>',
    'gavel': '<path d="M14 4l6 6M11 7l6 6M8.5 9.5l6 6M3 21l7-7"></path>',
    'bike': '<circle cx="6" cy="16" r="3.5"></circle><circle cx="18" cy="16" r="3.5"></circle><path d="M6 16l4-7h5l3 7M10 9l3 7"></path>',
}


def page(inner, n, total, bg=None, extra_css=''):
    """One 1080x1440 slide. bg: None (green), CREAM or YELLOW."""
    st = f' style="background:{bg};color:{INK if bg in (CREAM, YELLOW) else "#fff"}"' if bg else ''
    light = ''
    if bg in (CREAM, YELLOW):
        # Light backgrounds: green headline accents, dark secondary text, white cards, green pills.
        accent = GREEN if bg == YELLOW else '#B7861F'
        light = (f'h1{{color:{GREEN}}} .y{{color:{accent}}} .eye{{color:{GREEN}}} .loc,.ig{{color:#3E433D}} .loc svg,.ig svg{{stroke:{GREEN}}}'
                 f' .card{{background:#fff;box-shadow:0 24px 50px rgba(18,59,41,.16)}} .ch{{background:{CREAM}}}'
                 f' .pill{{background:{GREEN};color:#fff}} .num{{color:rgba(18,59,41,.45)}} .ring{{border-color:rgba(18,59,41,.07)}}'
                 f' .when-small{{color:#3E433D !important}}')
    num = f'<span class="num">{n} / {total}</span>' if total > 1 else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{light}{extra_css}</style></head><body><div class="s"{st}><div class="ring"></div>{inner}{num}</div></body></html>'


def top(label, on='green'):
    """Logo top-left, badge top-right. on: 'green' | 'cream' | 'yellow'."""
    logo = {'green': 'mm-lockup-light.png', 'cream': 'mm-lockup-dark.png', 'yellow': 'mm-lockup-onyellow.png'}[on]
    st = f' style="background:{GREEN};color:#fff"' if on in ('cream', 'yellow') else ''
    return f'<div class="top"><img class="logo" src="{B}{logo}"><span class="badge"{st}>{label}</span></div>'


def headline(l1, l2=None, eye=None, loc=None, size=None):
    """Big Barlow Condensed headline; l2 is the yellow line."""
    fs = f' style="font-size:{size}px"' if size else ''
    return (f'<div style="display:flex;flex-direction:column;gap:16px">'
            + (f'<span class="eye">{eye}</span>' if eye else '')
            + f'<h1{fs}>{l1}' + (f'<br><span class="y">{l2}</span>' if l2 else '') + '</h1>'
            + (f'<span class="loc">{PIN}{loc}</span>' if loc else '') + '</div>')


def when(big, small=None):
    """Big date line plus a smaller line underneath."""
    return (f'<div style="display:flex;flex-direction:column;gap:8px"><span style="font-family:BC;font-weight:800;font-size:64px;line-height:1">{big}</span>'
            + (f'<span class="when-small" style="font-size:30px;color:{SAGE};line-height:1.35">{small}</span>' if small else '') + '</div>')


def card(head, rows):
    """rows: list of (key, value, sub-or-None)."""
    r = ''.join(f'<div class="row"><span class="k">{k}</span><span class="v">{v}{"<div class=sub>" + s + "</div>" if s else ""}</span></div>' for k, v, s in rows)
    return f'<div class="card">{"<div class=ch>" + head + "</div>" if head else ""}{r}</div>'


def tile(src_or_icon, day, w=140, h=80):
    """Small square tile: an image path (jpg/png) or an ICON key, with a yellow day strip."""
    if src_or_icon in ICON:
        topp = f'<div style="width:{w}px;height:{h}px;background:#E1EBE4;color:{GREEN};display:flex;align-items:center;justify-content:center"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICON[src_or_icon]}</svg></div>'
    else:
        topp = f'<img src="{src_or_icon}" style="width:{w}px;height:{h}px;object-fit:cover;display:block">'
    return f'<div style="width:{w}px;height:{h + 26}px;flex-shrink:0;border-radius:16px;overflow:hidden;display:flex;flex-direction:column">{topp}<span style="background:{YELLOW};text-align:center;font-family:BC;font-weight:800;font-size:22px;letter-spacing:2px;line-height:26px;color:{INK}">{day}</span></div>'


def tile_list(rows, pad=12, name_size=34, sub_size=25):
    """White card of events with tiles. rows: (tile_src_or_icon, DAY, name, sub)."""
    body = ''.join(
        f'<div style="display:flex;gap:26px;align-items:center;padding:{pad}px 24px;{"" if i == 0 else "border-top:1px solid #ECE8DF;"}">{tile(t, d)}'
        f'<div style="display:flex;flex-direction:column;gap:6px;min-width:0"><span style="font-weight:700;font-size:{name_size}px;line-height:1.15">{n}</span><span style="font-size:{sub_size}px;color:#5B5F58">{s}</span></div></div>'
        for i, (t, d, n, s) in enumerate(rows))
    return f'<div style="background:#fff;border-radius:28px;overflow:hidden;color:{INK};box-shadow:0 30px 70px rgba(0,0,0,.35);flex-shrink:0">{body}</div>'


def hero(src, height=470, pos='50% 60%'):
    """Full-bleed photo across the top of a green slide, fading into the green. Put it FIRST in the slide,
    then follow with top(...) and a headline wrapped in a div with margin-top so text clears the photo.
    Also pass extra_css='.ring{display:none}' to page()."""
    return (f'<div style="position:absolute;left:0;top:0;width:1080px;height:{height}px;z-index:-1">'
            f'<img src="{src}" style="width:1080px;height:{height}px;object-fit:cover;object-position:{pos};display:block">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,30,20,.9) 0%,rgba(10,30,20,.45) 22%,rgba(10,30,20,0) 40%,rgba(18,59,41,0) 60%,{GREEN} 97%)"></div></div>')


def foot(left=''):
    return f'<div class="foot">{left}<span class="pill">motormeets.co.uk</span></div>'


def igf(handle):
    return f'<span class="ig">{IGI}{handle}</span>'


def swipe():
    return '<span class="ig" style="font-family:BC;font-weight:700;letter-spacing:3px;font-size:28px">SWIPE →</span>'


def end_slide(n, total, l1='Find your', l2='weekend.', line='Every car event, one list. Search by town or postcode.', badge='MOTOR MEETS'):
    inner = (top(badge, on='yellow') + f'<div style="margin-top:auto;display:flex;flex-direction:column;gap:30px">'
             f'<h1 style="font-size:190px;color:{GREEN}">{l1}<br>{l2}</h1>'
             f'<span style="font-size:38px;line-height:1.35;color:{INK};font-weight:500;max-width:860px">{line}</span></div>'
             f'<div style="margin-top:auto;border-top:3px solid rgba(18,59,41,.25);padding-top:40px;font-family:BC;font-weight:800;font-size:120px;line-height:1;color:{GREEN}">motormeets.co.uk</div>')
    return page(inner, n, total, bg=YELLOW, extra_css='.ring{border-color:rgba(18,59,41,.07)}')


def render(pages, outdir, name):
    """Render HTML strings to {outdir}/{name}-{i}-of-{n}.png and .jpg. Returns list of (jpg_path, height).
    A height above 1440 means the slide overflows: tighten it and render again."""
    from playwright.async_api import async_playwright
    os.makedirs(outdir, exist_ok=True)
    n = len(pages); out = []

    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(args=['--allow-file-access-from-files'])
            pg = await b.new_page(viewport={'width': 1080, 'height': 1440})
            for i, html in enumerate(pages, 1):
                f = os.path.join(outdir, f'_{name}-{i}.html'); open(f, 'w').write(html)
                await pg.goto('file://' + os.path.abspath(f)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
                h = await pg.evaluate('document.querySelector(".s").scrollHeight')
                png = os.path.join(outdir, f'{name}-{i}-of-{n}.png'); await pg.screenshot(path=png)
                out.append((png, h))
            await b.close()
    asyncio.run(go())
    from PIL import Image
    res = []
    for png, h in out:
        jpg = png[:-4] + '.jpg'; Image.open(png).convert('RGB').save(jpg, quality=92); res.append((jpg, h))
    return res


def contact_sheet(paths, out):
    """Small overview of all slides, to Read and check by eye."""
    from PIL import Image
    ims = [Image.open(p).resize((360, 480)) for p in paths]
    cols = min(4, len(ims)); rows = (len(ims) + cols - 1) // cols
    c = Image.new('RGB', (360 * cols, 480 * rows), (230, 230, 230))
    for i, im in enumerate(ims): c.paste(im, ((i % cols) * 360, (i // cols) * 480))
    c.save(out); return out
