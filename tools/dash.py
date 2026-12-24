"""The dashboard visitors can code: instrument cluster + screen, 640 x 320 units each.
Classes digi / sign / map / cp / vid on #dash switch the parts on (css/site.css)."""
from math import sin, cos, radians
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
at = lambda cx, cy, r, a: (cx + r * sin(radians(a)), cy - r * cos(radians(a)))


def dial(cx, cy, top, step, red=None):
    ticks = ''
    for a in range(-120, 121, 10):
        big = (a + 120) % 40 == 0 if step == 40 else (a + 120) % 30 == 0
        x1, y1 = at(cx, cy, 108, a); x2, y2 = at(cx, cy, 90 if big else 99, a)
        ticks += f'<path d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}" stroke="{"#ff5a4f" if red and a >= red else "#e9f1f6"}" stroke-width="{4 if big else 2}"/>'
    nums = ''
    for v in range(0, top + 1, step):
        x, y = at(cx, cy, 71, -120 + 240 * v / top)
        nums += f'<text x="{f(x)}" y="{f(y + 6.5)}" font-size="{18 if step == 40 else 22}">{v}</text>'
    return (f'<circle cx="{cx}" cy="{cy}" r="126" fill="url(#chrome)"/><circle cx="{cx}" cy="{cy}" r="117" fill="#0a1015"/>{ticks}'
            f'<g fill="#e9f1f6" text-anchor="middle" font-weight="600">{nums}</g>')


def ring(cx, cy, val, big, small):
    (x1, y1), (x2, y2) = at(cx, cy, 108, -120), at(cx, cy, 108, 120)
    d = f'M{f(x1)} {f(y1)}A108 108 0 1 1 {f(x2)} {f(y2)}'
    return (f'<circle cx="{cx}" cy="{cy}" r="126" fill="url(#glow)"/><path d="{d}" fill="none" stroke="#17425c" stroke-width="15"/>'
            f'<path class="fill" d="{d}" pathLength="240" style="--v:{val}" fill="none" stroke="#5cc2f2" stroke-width="15"/>'
            f'<g fill="#fff" text-anchor="middle"><text x="{cx}" y="{cy + 24}" font-size="76" font-weight="700" class="wide">{big}</text>'
            f'<text x="{cx}" y="{cy + 56}" font-size="22" font-weight="600" fill="#a9d6ee">{small}</text></g>')


def needle(cx, cy, val, cls):
    return (f'<g class="nd {cls}" style="--a:{val - 120}deg;transform-origin:{cx}px {cy}px"><path class="an" d="M{cx - 4} {cy + 20}L{cx - 1.6} {cy - 98}h3.2L{cx + 4} {cy + 20}Z" fill="#ff4b3e"/>'
            f'<path class="di" d="M{cx - 4} {cy - 84}h8v-34h-8Z" fill="#fff"/></g>')


cluster = f'''<svg class="glass" viewBox="0 0 640 320" aria-hidden="true">
          <defs><linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#f4f8fa"/><stop offset=".45" stop-color="#7f929e"/><stop offset="1" stop-color="#2b3a44"/></linearGradient>
          <radialGradient id="glow"><stop offset=".3" stop-color="#0c2c41"/><stop offset="1" stop-color="#071824"/></radialGradient>
          <linearGradient id="lane" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#5cc2f2" stop-opacity="0"/><stop offset="1" stop-color="#5cc2f2" stop-opacity=".75"/></linearGradient></defs>
          <g class="an">{dial(150, 162, 240, 40)}{dial(490, 162, 8, 1, 90)}
            <text x="150" y="222" fill="#9fb3bf" font-size="18" text-anchor="middle">km/h</text><text x="490" y="222" fill="#9fb3bf" font-size="18" text-anchor="middle">x1000</text>
            <rect x="284" y="124" width="72" height="104" rx="5" fill="#9aa79b"/><g fill="#161d18" text-anchor="middle" font-weight="600"><text x="320" y="160" font-size="22">10:42</text><text x="320" y="188" font-size="18">21 °C</text><text x="320" y="216" font-size="22">D</text></g>
          </g>
          <g class="di">{ring(150, 162, 48, '48', 'km/h')}{ring(490, 162, 54, '1.8', 'x1000')}
            <path d="M308 132 270 286M332 132 370 286" stroke="url(#lane)" stroke-width="6" fill="none"/>
            <path d="M298 236c0-15 5-26 8-28 5-3 23-3 28 0 3 2 8 13 8 28v18h-44Z" fill="#dce8ef"/><path d="M304 224c1-6 3-10 5-11 4-2 18-2 22 0 2 1 4 5 5 11Z" fill="#0c2c41"/><path d="M300 238h9v6h-9Zm31 0h9v6h-9Z" fill="#ff4b3e"/>
            <text x="320" y="306" fill="#fff" font-size="22" font-weight="600" text-anchor="middle">D</text>
          </g>
          {needle(150, 162, 48, 'n1')}{needle(490, 162, 54, 'n2')}
          <g class="an"><circle cx="150" cy="162" r="15" fill="#1c262d"/><circle cx="490" cy="162" r="15" fill="#1c262d"/></g>
          <g class="fs"><circle cx="320" cy="78" r="35" fill="#fff"/><circle cx="320" cy="78" r="29" fill="none" stroke="#e5281f" stroke-width="9"/><text x="320" y="88" font-size="28" font-weight="700" text-anchor="middle" fill="#0a1015">50</text></g>
        </svg>'''

icon = lambda y, c, d: f'<rect x="12" y="{y}" width="46" height="46" rx="12" fill="{c}"/><path d="{d}" transform="translate(23 {y + 11})" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
bars = ''.join(f'<rect x="{548 + i * 13}" y="{262 - h / 2}" width="7" height="{h}" rx="3.5"/>' for i, h in enumerate((18, 38, 26, 46, 22)))
screen = f'''<div class="glass scr"><svg viewBox="0 0 640 320" aria-hidden="true">
          <defs><clipPath id="mp"><rect x="72" y="12" width="310" height="296" rx="12"/></clipPath></defs>
          <g class="old" fill="#8fa3af" font-size="20" font-weight="600"><path d="M0 0h62v320H0Z" fill="#131c22"/><path d="M0 80h62M0 160h62M0 240h62" stroke="#070d12" stroke-width="3"/><g text-anchor="middle"><text x="31" y="47">NAV</text><text x="31" y="127">FM</text><text x="31" y="207">CD</text><text x="31" y="287">TEL</text></g></g>
          <g class="fc"><path d="M0 0h70v320H0Z" fill="#0f3c57"/><text x="35" y="34" fill="#fff" font-size="21" font-weight="700" text-anchor="middle">10:42</text>
            {icon(56, '#22b455', 'M3 4c0-1 1-2 2-2h3l2 6-3 2c1 4 3 6 7 7l2-3 6 2v3c0 1-1 2-2 2C10 21 3 14 3 4Z')}{icon(116, '#2f8fd0', 'M12 22s8-7 8-13a8 8 0 0 0-16 0c0 6 8 13 8 13Zm0-10.500a2.500 2.500 0 1 1 0-5 2.500 2.500 0 0 1 0 5Z')}{icon(176, '#e2475c', 'M8 18V5l12-2v13M8 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm12-2a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z')}
            <g fill="#fff"><rect x="21" y="262" width="12" height="12" rx="3"/><rect x="38" y="262" width="12" height="12" rx="3"/><rect x="21" y="279" width="12" height="12" rx="3"/><rect x="38" y="279" width="12" height="12" rx="3"/></g></g>
          <g clip-path="url(#mp)"><path d="M72 12h310v296H72Z" fill="#172129"/>
            <g class="nomap"><path d="M72 71h310M72 130h310M72 189h310M72 248h310M134 12v296M196 12v296M258 12v296M320 12v296" stroke="#22303a" stroke-width="2"/><g fill="#a9bac5" font-size="22" font-weight="600" text-anchor="middle"><text x="227" y="154">Nuk ka hartë</text><text x="227" y="182">për këtë vend</text></g></g>
            <g class="fm"><path d="M72 12h310v296H72Z" fill="#dfe9e4"/><path d="M72 12h120l-30 70-90 40Zm210 296 24-86 76-30v116Z" fill="#c4ddc6"/><path d="M60 226c60-26 84 8 130-10s52-66 104-62 60-26 100-34" fill="none" stroke="#9fcbe6" stroke-width="11"/>
              <g fill="none" stroke="#fff" stroke-width="8"><path d="M60 96 178 128 250 90 392 104M124 320 178 128 168 0M250 90 268 0M250 90 300 210 392 236M300 210 262 320M178 128 214 206 300 210M214 206 140 262 60 268"/></g>
              <path d="M392 40 250 90 214 206 262 320" fill="none" stroke="#f2b84b" stroke-width="10"/>
              <path class="route" d="M140 262 214 206 250 90 392 40" pathLength="1" fill="none" stroke="#1786d8" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
              <circle cx="140" cy="262" r="17" fill="#fff"/><path d="m140 250 9 21-9-5-9 5Z" fill="#1786d8"/>
              <g fill="#17303f" font-size="23" font-weight="700"><text x="92" y="66">Podujevë</text><text x="276" y="288">Prishtinë</text></g></g></g>
          <rect x="394" y="12" width="234" height="196" rx="12" fill="#172129"/>
          <g class="novid"><path d="M493 76h12v44h-12Zm24 0h12v44h-12Z" fill="#6f8593"/><g fill="#a9bac5" font-size="21" font-weight="600" text-anchor="middle"><text x="511" y="156">Video ndalet</text><text x="511" y="182">gjatë lëvizjes</text></g></g>
          <rect x="394" y="220" width="234" height="88" rx="12" fill="#172129"/>
          <text class="old" x="511" y="271" fill="#a9bac5" font-size="21" font-weight="600" text-anchor="middle">Pa telefon</text>
          <g class="fc"><rect x="394" y="220" width="234" height="88" rx="12" fill="#1d5a80"/><g fill="#fff"><text x="412" y="258" font-size="22" font-weight="700">iPhone</text><text x="412" y="286" font-size="20" font-weight="500">i lidhur</text>{bars}</g></g>
        </svg><video id="dvid" src="video/demo.mp4" muted loop playsinline preload="none" tabindex="-1" aria-hidden="true"></video></div>'''
