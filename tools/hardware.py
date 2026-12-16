"""Render a single shallow thumb surface and a two-tone dot matrix as SVG."""
import html
import json
import random
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'docs' / 'assets'
# Only these three inks are used on the LCD.
BASE = '#bdc6ad'
OFF = '#b7c1a7'
ON = '#242b23'
FONT = json.loads((Path(__file__).resolve().parent / 'ascii.json').read_text(encoding='utf-8'))


# UI bitmaps derived from LCD 12, see docs/assets/font-LICENSE.txt.
FONT.update(json.loads((Path(__file__).resolve().parent / 'han.json').read_text(encoding='utf-8')))


def gradient(name, stops, axis='x1="0" y1="0" x2=".4" y2="1"'):
    data = ''.join(f'<stop offset="{pos}" stop-color="{color}"/>' for pos, color in stops)
    return f'<linearGradient id="{name}" {axis}>{data}</linearGradient>'


def grain():
    # Tiny deterministic, neutral, non-repeating-looking mineral flecks.
    seed = random.Random(7581)
    paths = [''] * 6
    for y in range(73):
        for x in range(73):
            k = max(-3, min(3, round(seed.gauss(0, 1.32))))
            if k:
                idx = abs(k) - 1 + (3 if k > 0 else 0)
                paths[idx] += f'M{x} {y}h1'
    output = '<pattern id="grain" width="73" height="73" patternUnits="userSpaceOnUse">'
    for i, path in enumerate(paths):
        color = '#fff' if i >= 3 else '#000'
        output += f'<path d="{path}" stroke="{color}" stroke-opacity="{(.034,.073,.128)[i%3]}" transform="translate(0 .5)"/>'
    return output + '</pattern>'


def circle(r, color, opacity=1):
    return f'<circle r="{r}" fill="{color}" opacity="{opacity}"/>'


def box(x,y,w,h,r,color,other=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" {other}/>'


def body(w,h):
    # Single-piece graphite case. Shadow priorities follow top-left studio lighting.
    spec = gradient('shell', [(0,'#414343'),(.37,'#333535'),(1,'#242526')])
    spec += gradient('bevel',[(0,'#a5a7a7'),(.06,'#535557'),(.51,'#414344'),(.96,'#191a1b'),(1,'#0f1011')])
    spec += gradient('gasket',[(0,'#111213'),(.5,'#363738'),(1,'#646767')])
    spec += gradient('slope',[(0,'#040506'),(.48,'#1d1d1e'),(1,'#3f4140')])
    spec += gradient('edge',[(0,'#262627'),(.72,'#161717'),(1,'#090a0a')])
    layers = [box(0,0,w,h,34,'url(#edge)'),box(1,1,w-2,h-7,33,'url(#bevel)'),
              box(2.3,3.2,w-4.6,h-12,32,'url(#shell)'),box(2.3,3.2,w-4.6,h-12,32,'url(#grain)','opacity=".43"')]
    return spec,''.join(layers)


def dial():
    # The entire cap is one unbroken surface. Its shallow bowl reflects the softbox on the bottom right.
    g = gradient('seat',[(0,'#0a0b0c'),(.5,'#252627'),(1,'#626364')])
    g += gradient('edgecap',[(0,'#b3b4b4'),(.22,'#626567'),(.72,'#373839'),(1,'#68696b')])
    g += gradient('bowl',[(0,'#424345'),(.24,'#505255'),(.54,'#67696c'),(.8,'#797b7d'),(1,'#929395')],
                  'x1=".26" y1=".048" x2=".75" y2=".94"')
    g += '''<radialGradient id="ground" cx=".41" cy=".32" r=".8"><stop stop-color="#1a1a1b" stop-opacity=".28"/><stop offset=".57" stop-color="#252626" stop-opacity=".19"/><stop offset=".95" stop-color="#282a2b" stop-opacity="0"/></radialGradient>
    <radialGradient id="lip"><stop offset=".7" stop-color="#303031" stop-opacity="0"/><stop offset=".93" stop-color="#262628" stop-opacity=".05"/><stop offset=".979" stop-color="#191a1b" stop-opacity=".16"/><stop offset="1" stop-color="#111112" stop-opacity=".34"/></radialGradient>
    <radialGradient id="soft" cx=".69" cy=".84" r=".6"><stop stop-color="#f7f8f6" stop-opacity=".13"/><stop offset="1" stop-color="#fafafa" stop-opacity="0"/></radialGradient>'''
    layers=[circle(141,'url(#seat)'),circle(139,'#111213'),circle(136.6,'#08090a'),
            circle(132.8,'url(#edgecap)'),circle(131.6,'url(#bowl)'),circle(131.6,'url(#ground)'),
            circle(131.6,'url(#soft)'),circle(131.6,'url(#lip)'),circle(131.6,'url(#grain)',.94)]
    # Hairline reference marks, embedded in the same material.
    for angle in (0,90,180,270):
        layers.append(f'<g transform="rotate({angle})">' +
                      box(-1.5,-118,3,13.5,1.5,'#161718','opacity=".4"')+
                      box(-1,-117.4,2,12,1,'#e5e5e2','opacity=".93"')+'</g>')
    return g,''.join(layers)


def static_lcd(menu):
    def width(s):
        return sum(1 if ord(c)<128 else 2 for c in s)
    def fit(s,limit):
        if width(s)<=limit:return s
        out=''
        for c in s:
            if width(out+c)>=limit:break
            out+=c
        return out+'~'
    def pad(s,n):
        return s+' '*(n-width(s))
    zh=menu['lang']=='zh'
    apps=[a['label'] for a in menu['items']]
    if menu['md']:apps.append(menu['readLabel'])
    if apps:apps.append('English' if zh else '中文')
    title=menu['label']
    if not apps:
        lines=[fit(title,23)]+[fit(row,23) for row in menu['lcd']]+(['> 返回','  首页'] if zh else ['> back','  home'])
    else:
        right=f"01/{len(apps):02d}"
        lines=[pad(fit(title,22-len(right)),23-len(right))+right]
        small=all(width(a)<=10 for a in apps)
        def entry(i):
            if i>=len(apps):return ''
            return ('>' if i==0 else ' ')+fit(apps[i],10 if small else 22)
        if small:
            lines.extend(pad(entry(i),12)+entry(i+1) for i in range(0,min(10,len(apps)),2))
        else:
            lines.extend(entry(i) for i in range(min(5,len(apps))))
    path,extra=[],[]
    for row,text in enumerate(lines):
        assert width(text)<=23,text
        col=0
        for ch in text:
            wide=ord(ch)>=128
            unit=3 if wide else 4
            size=unit-.25
            x0=20+col*24+(5 if wide else 0)
            y0=row*40+(9 if wide else 12)
            if ch not in FONT:
                extra.append(f'<text x="{x0}" y="{y0+30}" font-size="34" fill="{ON}">{html.escape(ch)}</text>')
            w=12 if wide else 5
            for y,bits in enumerate(FONT.get(ch,())):
                for x in range(w):
                    if bits & (1<<(w-1-x)):
                        path.append(f'M{x0+unit*x} {y0+unit*y}h{size}v{size}h-{size}z')
            col+=2 if wide else 1
    return f'<path fill="{ON}" d="{"".join(path)}"/>'+''.join(extra)


def make(apps, mobile=False, cover=False):
    w,h,cx,cy=(668,680,334,476) if mobile else (960,344,794,169)
    spec,case = body(w,h)
    dg,pad = dial()
    art = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           '<title>SweerItTer / Projects</title><defs>',spec,dg,grain(),
           f'<pattern id="inactive" patternUnits="userSpaceOnUse" x="0" y="0" width="4" height="4"><rect width="3.75" height="3.75" fill="{OFF}"/></pattern></defs>',
           case,box(25,27,618,284,17,'url(#gasket)'),box(26.5,28.5,615,280,16,'#111212'),
           box(28.5,30,611,276.5,15,'url(#slope)'),box(36.5,38.5,595,259,8,'#0c0e0e'),
           '<g transform="translate(40 42)">',box(0,0,588,252,5,BASE),box(0,0,588,252,5,'url(#inactive)'),
           static_lcd(apps) if cover else '','</g>',
           f'<g transform="translate({cx} {cy})">',pad,'</g></svg>']
    return ''.join(art)


def build(apps,english):
    (ASSETS/"console-en.svg").write_text(make(english,cover=True),encoding="utf-8")
    for name, mobile, cover in [('console',False,True),('shell',False,False),('portrait',True,False)]:
        (ASSETS/(name+'.svg')).write_text(make(apps,mobile,cover),encoding='utf-8')
