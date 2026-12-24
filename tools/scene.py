"""The hero drawing: logo chip, cables and OBD plug. All numbers are units in a 900 x 720 box."""
X, Y, S = 150, 246, 300                       # chip face
GAP, PIN, CRIMP = 8, 26, 15                   # as in the logo; crimp = metal sleeve on the cable end
TOP = [X + 45 + 7.8 + i * 27.8 for i in range(8)]
SIDE = [Y + 66 + 8 + i * 28.6 for i in range(6)]
FAR = 2700                                    # cables run on past the edge of any screen
PY = 634                                      # height of the plug axis
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')


def cable(d, color, kind):
    return (f'<g class="cb {kind} {color}"><path class="e" d="{d}"/><path class="b" d="{d}"/>'
            f'<path class="h" d="{d}" transform="translate(-1.3 -1.9)"/></g>')


def wires():
    out = []
    # left pins: a tidy loom that loops under the chip into the plug
    col = ['cm', 'cw', 'cd', 'cb', 'cg', 'cd']
    x0 = X - GAP - PIN - CRIMP + 3
    for j, y in enumerate(SIDE):
        k = 5 - j
        xl, yb, r1, r2 = x0 - 36 - k * 14, PY - 32.5 + k * 13, 34, 34 + k * 13
        out.append(cable(f'M{f(x0)} {f(y)}H{f(xl + r1)}A{r1} {r1} 0 0 0 {f(xl)} {f(y + r1)}V{f(yb - r2)}'
                         f'A{r2} {r2} 0 0 0 {f(xl + r2)} {f(yb)}H215', col[j], 'in'))
    # right pins: slack cables towards the edge
    col = ['cw', 'cd', 'cm', 'cb', 'cd', 'cg']
    ends = [(286, 318), (356, 300), (372, 400), (446, 404), (470, 516), (540, 486)]
    x0 = X + S + GAP + PIN + CRIMP - 3
    for j in (1, 4, 0, 2, 3, 5):
        y, (a, b) = SIDE[j], ends[j]
        out.append(cable(f'M{f(x0)} {f(y)}C{x0 + 70} {f(y)} {x0 + 70} {a} {x0 + 170} {a}S{x0 + 330} {b} {x0 + 470} {b}'
                         f'S{x0 + 760} {a} {x0 + 960} {a}H{FAR}', col[j], 'out'))
    # top pins: rise and bend to the right
    col = ['cd', 'cb', 'cw', 'cm', 'cd', 'cg', 'cb', 'cm']
    drift = [14, -10, 34, 6, 44, 20, -8, 30]
    y0 = Y - GAP - PIN - CRIMP + 3
    for i in (0, 2, 4, 1, 3, 6, 5, 7):
        x, ye = TOP[i], 30 + i * 18.5
        r = min(y0 - ye - 1, 118)
        xs = x + r
        out.append(cable(f'M{f(x)} {f(y0)}V{f(ye + r)}A{f(r)} {f(r)} 0 0 1 {f(xs)} {f(ye)}H{f(520 + i * 8)}'
                         f'C{620 + i * 8} {f(ye)} {660} {f(ye + drift[i])} 780 {f(ye + drift[i])}S1080 {f(ye)} 1240 {f(ye)}H{FAR}', col[i], 'out'))
    return ''.join(out)


def crimps():
    o = ''
    for x in TOP:
        y = Y - GAP - PIN - CRIMP
        o += f'<g class="cr"><rect x="{f(x - 7.5)}" y="{y}" width="15" height="{CRIMP}" rx="2"/><path d="M{f(x - 7.5)} {y + 5}h15m-15 5h15"/></g>'
    for y in SIDE:
        for x in (X - GAP - PIN - CRIMP, X + S + GAP + PIN):
            o += f'<g class="cr"><rect x="{x}" y="{f(y - 7.5)}" width="{CRIMP}" height="15" rx="2"/><path d="M{x + 5} {f(y - 7.5)}v15m5-15v15"/></g>'
    return o


def pins():
    r = lambda x, y, w, h, c: f'<rect class="pin {c}" x="{f(x)}" y="{f(y)}" width="{w}" height="{h}"/>'
    return (''.join(r(X - GAP - PIN, y - 7.8, PIN, 15.6, 'pl') for y in reversed(SIDE))
            + ''.join(r(x - 7.8, Y - GAP - PIN, 15.6, PIN, 'pt') for x in TOP)
            + ''.join(r(X + S + GAP, y - 7.8, PIN, 15.6, 'pr') for y in SIDE))


def scene(face):
    ribs = ''.join(f'<path d="M{x} {PY - 36}v72" stroke="#04121d" stroke-width="4" opacity=".55"/>' for x in (240, 250, 260, 270))
    return f'''<div class="scene" id="scene">
        <svg class="lay" viewBox="0 0 900 720" aria-hidden="true">{wires()}</svg>
        <div class="dots" id="dots" aria-hidden="true"></div>
        <button type="button" class="plug" id="plug" aria-pressed="true" aria-label="Lidhe ose shkëpute kabllin OBD">
          <svg viewBox="190 574 200 120" aria-hidden="true">
            <defs><linearGradient id="gp" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#3b6d8c"/><stop offset=".16" stop-color="#1d4a66"/><stop offset=".75" stop-color="#0f3149"/><stop offset="1" stop-color="#081d2c"/></linearGradient>
            <linearGradient id="gn" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#e6eff4"/><stop offset=".5" stop-color="#a9c0ce"/><stop offset="1" stop-color="#6d8798"/></linearGradient></defs>
            <path d="M196 {PY - 42}h12v84h-12a4 4 0 0 1-4-4v-76a4 4 0 0 1 4-4Zm16-4h12v92h-12Z" fill="#0a1a27"/>
            <rect x="340" y="{PY - 36}" width="46" height="72" rx="4" fill="url(#gn)"/>
            <path d="M352 {PY - 20}h30m-30 13h30m-30 14h30m-30 13h30" stroke="#0a2a40" stroke-width="4" opacity=".7"/>
            <path d="M228 {PY - 50}h104l16 10v80l-16 10h-104a8 8 0 0 1-8-8v-84a8 8 0 0 1 8-8Z" fill="url(#gp)"/>
            {ribs}
            <text x="284" y="{PY + 7}" fill="#fff" font-size="20" font-weight="700">OBD</text>
          </svg>
        </button>
        <svg class="lay front" viewBox="0 0 900 720" aria-hidden="true">
          <defs><linearGradient id="gf" x1="1" y1="0" x2="0" y2="1"><stop stop-color="#0d3049"/><stop offset=".5" stop-color="#1f5478"/><stop offset="1" stop-color="#5f8dab"/></linearGradient>
          <linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".55" stop-color="#d3e0e8"/><stop offset="1" stop-color="#8ea6b5"/></linearGradient>
          <radialGradient id="sh"><stop stop-color="#020c14" stop-opacity=".62"/><stop offset=".62" stop-color="#020c14" stop-opacity=".3"/><stop offset="1" stop-color="#020c14" stop-opacity="0"/></radialGradient></defs>
          <g class="sock">
            <g class="cb jack"><path class="e" d="M452 {PY}C560 {PY} 600 {PY + 26} 720 {PY + 26}S980 {PY - 6} 1180 {PY - 6}H{FAR}"/><path class="b" d="M452 {PY}C560 {PY} 600 {PY + 26} 720 {PY + 26}S980 {PY - 6} 1180 {PY - 6}H{FAR}"/><path class="h" d="M452 {PY}C560 {PY} 600 {PY + 26} 720 {PY + 26}S980 {PY - 6} 1180 {PY - 6}H{FAR}" transform="translate(0 -7)"/></g>
            <path d="M440 {PY - 26}h26a6 6 0 0 1 6 6v40a6 6 0 0 1-6 6h-26Z" fill="#0a1a27"/>
            <path d="M372 {PY - 52}h66l12 12v80l-12 12h-66Z" fill="url(#gs)"/><rect x="354" y="{PY - 60}" width="20" height="120" rx="5" fill="url(#gs)"/>
            <path d="M375 {PY - 51}v102" stroke="#6d8798" stroke-width="2"/>
            <circle cx="414" cy="{PY}" r="11" fill="#0a2a40"/><circle class="led" cx="414" cy="{PY}" r="6.5"/>
          </g>
          <ellipse cx="{X + S / 2}" cy="{Y + S + 6}" rx="200" ry="44" fill="url(#sh)"/>
          {crimps()}{pins()}
          <rect x="{X}" y="{Y + 9}" width="{S}" height="{S}" rx="9" fill="#03101a"/>
          <rect x="{X}" y="{Y}" width="{S}" height="{S}" rx="9" fill="url(#gf)"/>
          <rect x="{X + 1.2}" y="{Y + 1.2}" width="{S - 2.4}" height="{S - 2.4}" rx="8" fill="none" stroke="#cfe3ef" stroke-opacity=".38" stroke-width="1.6"/>
          <svg class="logo-face" x="{X}" y="{Y}" width="{S}" height="{S}" viewBox="0 0 620 600" preserveAspectRatio="xMidYMid slice">{face}</svg>
        </svg>
      </div>'''
