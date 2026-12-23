from svg import INK, KLAP, MUTED, PANEL, PAPER, VERID_LIGHT, bar, check, circ, klap, ln, logo, p, panel, pill, t, verid


def fig_hello_world():
    x, y, w, h = 340, 172, 520, 290
    out = panel(x, y, w, h, r=16)
    out += ln(x, y + 44, x + w, y + 44, sw=1.5, op=0.16)
    for i in range(3):
        out += circ(x + 26 + i * 20, y + 22, 5.5, fill=PAPER if i == 0 else 'none', sw=1.5, sop=0.5)
    out += t(x + w / 2, y + 27, '~/bicudo.dev', size=12, anchor='middle', fill=MUTED)
    rows = [
        ('$', 'whoami', MUTED),
        ('', 'victor bicudo · builder', PAPER),
        ('$', 'echo "hello, world"', MUTED),
        ('', 'hello, world', PAPER),
    ]
    for i, (prompt, cmd, color) in enumerate(rows):
        ry = y + 96 + i * 42
        if prompt:
            out += t(x + 32, ry, prompt, size=18, fill=MUTED)
        out += t(x + 56, ry, cmd, size=18, fill=color, weight=600 if color == PAPER else 500)
    out += f'<rect x="{x + 204}" y="{y + 207}" width="12" height="24" fill="{PAPER}" filter="url(#glow)"/>'
    return out, 'From lost to building products'


def keycap(x, y, label, filled=False):
    fill = PAPER if filled else PANEL
    color = INK if filled else PAPER
    out = panel(x, y, 64, 64, r=12, fill=fill, sop=0 if filled else 0.18)
    out += f'<rect x="{x + 7}" y="{y + 5}" width="50" height="46" rx="9" fill="none" stroke="{INK if filled else "#fff"}" stroke-opacity="{0.25 if filled else 0.1}" stroke-width="1.5"/>'
    out += t(x + 32, y + 35, label, size=20, anchor='middle', fill=color, weight=600)
    return out


def fig_developer_of_the_future():
    out = ''
    rows = [
        (196, ['Q', 'W', 'E', 'R', 'T', 'Y'], 'typing · 1995'),
        (290, ['{', '}', '(', ')', ';', '=&gt;'], 'coding · 2031'),
    ]
    for y, keys, label in rows:
        for i, key in enumerate(keys):
            out += keycap(300 + i * 78, y, key)
        out += ln(790, y + 32, 830, y + 32, sw=1.5, op=0.5)
        out += t(844, y + 37, label, size=15, fill=MUTED)
    out += f'<rect x="456" y="384" width="220" height="64" rx="12" fill="{PAPER}" filter="url(#sh)"/>'
    out += t(566, 423, 'judgment', size=20, anchor='middle', fill=INK, weight=700)
    out += ln(790, 416, 830, 416, sw=1.5, op=0.5)
    out += t(844, 421, 'the key that matters', size=15, fill=PAPER, weight=600)
    return out, 'Code is becoming a commodity'


def fig_entrepreneurs():
    x, y, w = 250, 168, 500
    rows = [('support tickets', '6h', '1h'), ('landing page', '3d', '4h'), ('first draft', '2d', '2h'), ('market research', '1w', '1d')]
    out = panel(x, y, w, 70 + len(rows) * 48, r=14)
    cols = [x + 28, x + 300, x + 410]
    for c, label in zip(cols, ['task', 'before', 'with AI']):
        out += t(c, y + 40, label.upper(), size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += ln(x, y + 58, x + w, y + 58, sw=1.5, op=0.14)
    for i, (task, before, after) in enumerate(rows):
        ry = y + 92 + i * 48
        out += t(cols[0], ry, task, size=16, mono=False)
        out += t(cols[1], ry, before, size=16, fill=MUTED)
        out += t(cols[2], ry, after, size=16, weight=700)
        if i < len(rows) - 1:
            out += ln(x + 20, ry + 20, x + w - 20, ry + 20, sw=1, op=0.08)
    bx, by = 820, 212
    out += p(f'M{bx} {by} h170 a16 16 0 0 1 16 16 v40 a16 16 0 0 1 -16 16 h-130 l-22 20 v-20 h-18 a16 16 0 0 1 -16 -16 v-40 a16 16 0 0 1 16 -16 Z', sw=1.5, dash='4 6', op=0.5)
    out += t(bx + 77, by + 41, 'is AI good?', size=16, anchor='middle', fill=MUTED)
    out += ln(bx - 6, by + 36, bx + 160, by + 36, sw=2, op=0.6)
    out += t(bx + 77, by + 150, 'not a column', size=14, anchor='middle', fill=MUTED)
    out += t(bx + 77, by + 172, 'in the spreadsheet', size=14, anchor='middle', fill=MUTED)
    return out, 'They just have a spreadsheet'


def fig_ai_job_apocalypse():
    x0, y0, x1, y1 = 300, 168, 880, 452
    out = ln(x0, y1, x1, y1, sw=1.5, op=0.4) + ln(x0, y0, x0, y1, sw=1.5, op=0.4)
    out += t(x1, y1 + 30, 'time →', size=13, anchor='end', fill=MUTED)
    out += p(f'M{x0 + 10} {y0 + 30} C{x0 + 200} {y0 + 50} {x0 + 300} {y1 - 70} {x1 - 20} {y1 - 30}', sw=2.5, dash='6 8', op=0.6)
    out += p(f'M{x0 + 10} {y1 - 30} C{x0 + 220} {y1 - 40} {x0 + 340} {y0 + 90} {x1 - 20} {y0 + 20}', sw=3.5)
    cx, cy = 590, 312
    out += circ(cx, cy, 7, fill=PAPER, sw=0) + circ(cx, cy, 16, sw=1.5, op=0.4)
    out += ln(x1 + 10, y0 + 20, x1 + 40, y0 + 20, sw=1.5, op=0.5) + t(x1 + 52, y0 + 25, 'demand', size=15, weight=600)
    out += ln(x1 + 10, y1 - 30, x1 + 40, y1 - 30, sw=1.5, op=0.5) + t(x1 + 52, y1 - 25, 'cost per task', size=15, fill=MUTED)
    out += t(cx + 26, cy + 44, "Jevons' paradox", size=13, fill=MUTED)
    return out, 'Cheaper work creates more of it'


def fig_fail_fast():
    steps = ['Discovery', 'Spec', '/docs', 'Tests', 'Code', 'E2E']
    gap, w, y = 158, 132, 300
    x0 = 600 - gap * (len(steps) - 1) / 2
    out = ''
    for i, s in enumerate(steps):
        cx = x0 + i * gap
        if i:
            out += ln(cx - gap + w / 2 + 4, y, cx - w / 2 - 6, y, sw=2, arrow=True, op=0.7)
            rx = cx - gap / 2
            out += circ(rx, y - 54, 13, fill=PANEL, sw=1.5, sop=0.5) + check(rx - 7, y - 54, 0.62, sw=2.2)
        out += pill(cx, y, w, 50, s, filled=s == 'Spec', size=15)
    out += t(600, y - 92, 'review at every step', size=13, anchor='middle', fill=MUTED)
    code, spec = x0 + 4 * gap, x0 + gap
    out += p(f'M{code} {y + 28} C{code} {y + 130} {spec} {y + 130} {spec} {y + 34}', sw=2, dash='5 7', arrow=True, op=0.8)
    out += t((code + spec) / 2, y + 128, 'fail fast · back to the spec', size=14, anchor='middle', fill=PAPER, weight=600)
    return out, "Don't start with the code"


def fig_klap():
    out = ''
    out += f'<circle cx="840" cy="330" r="112" fill="{PANEL}" stroke="#fff" stroke-opacity="0.16" stroke-width="1.5" filter="url(#sh)"/>'
    out += t(840, 272, 'merchant wallet', size=15, weight=600, anchor='middle')
    out += f'<circle cx="808" cy="336" r="28" fill="{KLAP}"/><circle cx="808" cy="336" r="19" fill="none" stroke="{INK}" stroke-opacity="0.35" stroke-width="1.5"/>'
    for cx, cy in [(868, 310), (864, 368)]:
        out += f'<circle cx="{cx}" cy="{cy}" r="23" fill="none" stroke="{PAPER}" stroke-opacity="0.45" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="15" fill="none" stroke="{PAPER}" stroke-opacity="0.25" stroke-width="1.5"/>'
    out += f'<circle cx="400" cy="330" r="46" fill="{PANEL}" stroke="#fff" stroke-opacity="0.16" stroke-width="1.5"/>'
    out += t(400, 335, 'payer', size=15, weight=600, anchor='middle')
    out += ln(446, 330, 720, 330, sw=2.5, arrow=True)
    out += f'<circle cx="583" cy="330" r="5" fill="{PAPER}" filter="url(#glow)"/>'
    out += t(583, 362, 'USDC · direct', size=13, fill=MUTED, anchor='middle')
    out += ln(583, 236, 583, 316, sw=1.5, dash='3 6', op=0.45)
    out += panel(493, 160, 180, 76, r=14)
    out += klap(515, 177, 42)
    out += t(560, 194, 'Klap', size=18, weight=700, mono=False)
    out += t(560, 217, 'observes', size=13, fill=MUTED)
    out += t(583, 430, 'never holds the funds', size=14, fill=PAPER, weight=600, anchor='middle')
    return out, 'Payments go straight to the merchant'


def fig_klap_lessons():
    states = [('created', 250), ('pending', 455), ('confirming', 660), ('paid', 865)]
    y = 270
    out = t(150, y - 70, 'charge.status', size=14, fill=MUTED)
    out += klap(150, y - 120, 30)
    for i, (s, cx) in enumerate(states):
        if i:
            out += ln(states[i - 1][1] + 72, y, cx - 78, y, sw=2, arrow=True, op=0.7)
        out += pill(cx, y, 140, 50, s, filled=s == 'paid', size=15)
    out += p(f'M455 {y + 26} V{y + 92}', sw=1.5, dash='4 6', arrow=True, op=0.6)
    out += pill(455, y + 120, 140, 46, 'expired', size=14, dash='4 5')
    out += p(f'M660 {y - 26} C660 {y - 80} 600 {y - 80} 600 {y - 34}', sw=1.5, arrow=True, op=0.5)
    out += t(632, y - 74, 'reorg', size=12, fill=MUTED, anchor='middle')
    wx, wy = 690, y + 82
    out += panel(wx, wy, 300, 92, r=14)
    out += t(wx + 22, wy + 32, 'webhook evt_8f2c', size=14, weight=600)
    out += t(wx + 22, wy + 56, 'delivered ×2', size=13, fill=MUTED)
    out += t(wx + 22, wy + 76, 'applied ×1', size=13, weight=600)
    out += circ(wx + 262, wy + 46, 16, fill=PAPER, sw=0) + check(wx + 254, wy + 46, 0.7, sw=2.6, color=INK)
    return out, 'The state machine is where bugs hide'


def fig_webhook():
    sx, rx, y = 250, 790, 190
    out = panel(sx, y, 200, 96, r=14)
    out += t(sx + 24, y + 40, 'sender', size=16, weight=700, mono=False)
    out += t(sx + 24, y + 66, 'at-least-once', size=13, fill=MUTED)
    out += panel(rx, y, 230, 150, r=14)
    out += t(rx + 24, y + 40, 'your endpoint', size=16, weight=700, mono=False)
    out += t(rx + 24, y + 70, 'evt_8f2c', size=14, weight=600)
    out += t(rx + 24, y + 94, 'delivered ×2', size=13, fill=MUTED)
    out += t(rx + 24, y + 118, 'applied ×1', size=13, weight=600)
    out += circ(rx + 192, y + 100, 16, fill=PAPER, sw=0) + check(rx + 184, y + 100, 0.7, sw=2.6, color=INK)
    out += ln(sx + 206, y + 30, rx - 10, y + 30, sw=2, dash='6 8', arrow=True, op=0.55)
    out += t((sx + rx) / 2 + 100, y + 18, 'attempt 1 · timeout 8s', size=13, anchor='middle', fill=MUTED)
    out += ln(sx + 206, y + 70, rx - 10, y + 70, sw=2.5, arrow=True)
    out += t((sx + rx) / 2 + 100, y + 96, 'attempt 2 · same id', size=13, anchor='middle', weight=600)
    ty = 420
    marks = ['0', '5m', '30m', '2h', '24h']
    x0, gap = 300, 150
    out += ln(x0, ty, x0 + gap * (len(marks) - 1), ty, sw=1.5, op=0.35)
    for i, m in enumerate(marks):
        cx = x0 + i * gap
        out += circ(cx, ty, 7, fill=PAPER if i < 2 else PANEL, sw=1.5, sop=0.6)
        out += t(cx, ty + 32, m, size=13, anchor='middle', fill=PAPER if i < 2 else MUTED, weight=600)
    out += t(x0, ty - 26, 'retry schedule', size=12, fill=MUTED, extra='letter-spacing="1"')
    return out, 'Delivered twice, applied once'


def fig_deny():
    x, y, w, h = 250, 160, 430, 230
    out = panel(x, y, w, h, r=16)
    out += t(x + 28, y + 42, 'AGENT WANTS TO RUN', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += panel(x + 28, y + 62, w - 56, 52, r=10, fill='#0e0e0e', shadow=False)
    out += t(x + 48, y + 95, '$ rm -rf ./build', size=16, weight=600)
    out += pill(x + 110, y + 170, 150, 46, 'Allow', size=15)
    out += pill(x + 290, y + 170, 150, 46, 'Deny', filled=True, size=15)
    cases = ['timeout', 'crash', 'failed write', 'no answer']
    out += t(780, 196, 'when unsure', size=13, fill=MUTED)
    for i, c in enumerate(cases):
        cy = 236 + i * 56
        out += pill(840, cy, 150, 40, c, size=13, dash='4 5')
        out += ln(922, cy, 962, cy, sw=1.8, arrow=True, op=0.7)
        out += t(974, cy + 5, 'deny', size=14, weight=700)
    return out, 'Any uncertainty denies'


def fig_design_system():
    x, y, w, h = 250, 170, 360, 250
    out = panel(x, y, w, h, r=16)
    out += t(x + 28, y + 42, 'tokens.json', size=16, weight=700)
    rows = [('"ink"', '#0F121B'), ('"radius.md"', '12px'), ('"space.4"', '16px'), ('"text.primary"', '7:1')]
    for i, (k, v) in enumerate(rows):
        ry = y + 92 + i * 38
        out += t(x + 28, ry, k, size=14, fill=MUTED)
        out += t(x + w - 28, ry, v, size=14, anchor='end', weight=600)
    outs = ['CSS variables', 'TS constants', 'Rust constants', 'Tailwind theme']
    for i, o in enumerate(outs):
        cy = 200 + i * 62
        out += p(f'M{x + w + 8} {y + h / 2} C{x + w + 90} {y + h / 2} {x + w + 90} {cy} {780} {cy}', sw=1.8, arrow=True, op=0.6)
        out += pill(880, cy, 190, 44, o, size=14)
    out += t(880, 470, 'CI fails if stale', size=13, anchor='middle', fill=MUTED)
    return out, 'One source, generated everywhere'


def fig_visible_not_final():
    out = ''
    xs = [250, 520, 790]
    w, y, h = 250, 200, 170
    titles = ['seen', 'credited', 'settled']
    subs = [['transfer detected', 'newest block,', 'can still be replaced'],
            ['status: confirmed', '12 blocks on Ethereum', '15 on Base, Optimism'],
            ['settlementStatus:', 'completed', 'payout reached wallet']]
    for i, x in enumerate(xs):
        out += panel(x, y, w, h, r=14, sop=0.16 if i < 2 else 0.5, dash='6 6' if i == 0 else None)
        out += t(x + 24, y + 42, titles[i], size=20, weight=700, mono=False)
        for j, line in enumerate(subs[i]):
            out += t(x + 24, y + 78 + j * 26, line, size=14, fill=PAPER if (i == 2 or j == 0) else MUTED, weight=600 if j == 0 else 500)
        if i < 2:
            out += ln(x + w + 6, y + h / 2, xs[i + 1] - 6, y + h / 2, sw=2, arrow=True, op=0.7)
    out += circ(xs[2] + w - 34, y + 36, 16, fill=PAPER, sw=0) + check(xs[2] + w - 42, y + 36, 0.7, sw=2.6, color=INK)
    bx, by = 250, 430
    out += t(bx, by - 20, 'blocks on top of the transfer', size=12, fill=MUTED, extra='letter-spacing="1"')
    for i in range(12):
        out += panel(bx + i * 62, by, 50, 34, r=6, fill=PAPER if i == 0 else PANEL, sop=0.5, shadow=False)
    return out, 'Seen is not settled'


def fig_wrong_amount():
    out = ''
    x, y, w = 250, 190, 560
    out += t(x, y - 14, 'charge 49.01', size=13, fill=MUTED, extra='letter-spacing="1"')
    out += panel(x, y, w, 46, r=10, shadow=False)
    w1 = int(w * 30 / 49.01)
    out += panel(x, y, w1, 46, r=10, fill=PAPER, sop=0, shadow=False)
    out += t(x + w1 / 2, y + 30, '30', size=16, anchor='middle', weight=700, fill=INK)
    out += t(x + w1 + (w - w1) / 2, y + 30, '19.01', size=16, anchor='middle', weight=700)
    out += t(x + w + 24, y + 30, 'transfers add up', size=13, fill=MUTED)
    rows = [('total short, deadline passes', 'underpaid', False),
            ('total reaches 49.01', 'confirmed', True),
            ('total above 49.01', 'confirmed + overpaid', True)]
    for i, (a, b, f) in enumerate(rows):
        ry = 285 + i * 62
        out += panel(250, ry, 810, 46, r=10, shadow=False)
        out += t(274, ry + 30, a, size=15, weight=600)
        out += ln(640, ry + 23, 700, ry + 23, sw=2, arrow=True, op=0.7)
        out += pill(890, ry + 23, 300, 36, b, filled=f, size=15)
    return out, 'Rules before the wrong amount'


def fig_money_float():
    out = ''
    pw, ph, y = 380, 200, 200
    out += panel(250, y, pw, ph, r=14)
    out += t(274, y + 38, 'FLOAT', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += t(274, y + 88, '0.1 + 0.2', size=22, weight=700)
    out += t(274, y + 128, '0.30000000000000004', size=18, weight=600, fill=MUTED)
    out += ln(274, y + 150, 274 + 300, y + 150, sw=1.5, op=0.3)
    out += t(274, y + 178, 'not equal to 0.3', size=14, fill=MUTED)
    x2 = 680
    out += panel(x2, y, pw, ph, r=14, sop=0.5)
    out += t(x2 + 24, y + 38, 'INTEGER MICRO-UNITS', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += t(x2 + 24, y + 88, '100_000 + 200_000', size=20, weight=700)
    out += t(x2 + 24, y + 128, '300_000', size=22, weight=700)
    out += ln(x2 + 24, y + 150, x2 + 24 + 300, y + 150, sw=1.5, op=0.3)
    out += t(x2 + 24, y + 178, '5.25 read as text: 5_250_000', size=14, fill=MUTED)
    out += circ(x2 + pw - 34, y + 36, 16, fill=PAPER, sw=0) + check(x2 + pw - 42, y + 36, 0.7, sw=2.6, color=INK)
    out += t(250, 460, 'USDC / USDT decimals', size=12, fill=MUTED, extra='letter-spacing="1"')
    out += pill(540, 453, 120, 34, '6 on most', size=14)
    out += pill(690, 453, 140, 34, '18 on BNB', size=14, filled=True)
    return out, 'No float touches money'


def fig_email_registered():
    out = ''
    out += pill(340, 250, 190, 44, 'known email', size=15)
    out += pill(340, 370, 190, 44, 'unknown email', size=15)
    out += ln(448, 250, 640, 300, sw=2, arrow=True, op=0.7)
    out += ln(448, 370, 640, 320, sw=2, arrow=True, op=0.7)
    out += panel(650, 230, 410, 160, r=14, sop=0.5)
    out += t(676, 270, 'POST /signup', size=12, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += t(676, 312, '202', size=26, weight=700)
    out += t(676, 346, 'Check your email for a', size=14)
    out += t(676, 368, 'link to finish signing up.', size=14)
    out += t(250, 450, 'same answer either way', size=13, fill=MUTED)
    return out, 'Same answer for everyone'


def fig_measure_stack():
    out = ''
    x0, y0 = 250, 170
    out += t(x0, y0, 'limit', size=12, fill=MUTED, extra='letter-spacing="1"')
    out += t(x0 + 330, y0, 'AppKit', size=14, weight=700, anchor='middle', mono=False)
    out += t(x0 + 490, y0, 'Slint', size=14, weight=700, anchor='middle', mono=False)
    out += t(x0 + 720, y0, '', size=12)
    rows = [
        ('cold start', '≤ 150 ms', '124.4 ms', '158.7 ms', True),
        ('idle memory', '≤ 40 MB', '22.1 MB', '83.7 MB', True),
        ('binary size', '', '0.35 MB', '7.93 MB', None),
    ]
    for i, (name, lim, a, s, ok) in enumerate(rows):
        y = 220 + i * 62
        out += panel(x0 - 10, y - 30, 590, 50, r=10, shadow=False)
        out += t(x0 + 10, y - 1, name, size=15, weight=600)
        out += t(x0 + 150, y - 1, lim, size=13, fill=MUTED)
        out += t(x0 + 330, y - 1, a, size=15, weight=700, anchor='middle')
        out += t(x0 + 490, y - 1, s, size=15, anchor='middle', fill=MUTED)
        if ok:
            out += check(x0 + 400, y - 1, 0.6, sw=2.4)
            out += ln(x0 + 555, y - 8, x0 + 565, y + 2, sw=2, op=0.6) + ln(x0 + 565, y - 8, x0 + 555, y + 2, sw=2, op=0.6)
    out += t(x0, 440, 'limits written first, then measured', size=13, fill=MUTED)
    return out, 'Limits first, then numbers'


def fig_guardrails():
    x, y, w, h = 250, 165, 360, 250
    out = panel(x, y, w, h, r=16)
    out += t(x + 24, y + 38, 'PLANTED IN A TEMP HOME', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    items = ['user hook', 'plugin', 'skill', '"allow" rule', '.claude/settings.json']
    for i, s in enumerate(items):
        ry = y + 78 + i * 34
        out += t(x + 28, ry, s, size=15, weight=700 if i == 3 else 500, fill=PAPER if i == 3 else MUTED)
    out += ln(x + w + 10, y + 125, 700, y + 125, sw=2.2, arrow=True)
    out += panel(710, y + 70, 300, 110, r=14)
    out += t(730, y + 108, 'my approval card', size=16, weight=700, mono=False)
    out += t(730, y + 136, 'still asked', size=14, fill=MUTED)
    out += circ(980, y + 125, 15, fill=PAPER, sw=0) + check(973, y + 125, 0.65, sw=2.6, color=INK)
    out += t(730, y + 210, 'none may fire or load', size=13, fill=MUTED)
    return out, 'Plant it, then check'


def fig_event_seq():
    out = ''
    x0, y = 270, 235
    for i in range(7):
        cx = x0 + i * 80
        known = i < 4
        out += panel(cx - 30, y - 28, 60, 56, r=10, shadow=False, fill=PANEL if known else INK, dash=None if known else '4 5')
        out += t(cx, y + 6, str(41 + i), size=18, weight=700, anchor='middle', fill=PAPER if known else MUTED)
    out += t(x0, y - 52, 'event log, one number per event', size=12, fill=MUTED, extra='letter-spacing="1"')
    out += ln(x0 + 3 * 80 + 36, y + 62, x0 + 3 * 80 + 36, y + 130, sw=2, dash='5 6', op=0.7)
    out += t(x0 + 3 * 80 + 24, y + 136, 'last seen: 44', size=14, anchor='end', weight=700)
    out += p(f'M{x0 + 3 * 80 + 52} {y + 130} L{x0 + 6 * 80 + 10} {y + 130}', sw=2, arrow=True)
    out += t(x0 + 5 * 80, y + 170, 'replay 45 → 47, then live', size=14, anchor='middle', fill=MUTED)
    out += t(x0, 440, '88 KB of state per change  →  small events', size=14, fill=MUTED)
    return out, 'A number on every event'


def fig_canonicalize():
    out = ''
    names = ['~/.ssh/x', '~/.SSH/x', 'symlinked-parent/x']
    for i, s in enumerate(names):
        cy = 205 + i * 66
        out += pill(400, cy, 300, 46, s, size=14, dash='4 5')
        out += p(f'M552 {cy} C620 {cy} 640 290 690 290', sw=1.8, arrow=True, op=0.6)
    out += panel(700, 240, 300, 100, r=14)
    out += t(720, 276, 'resolve first', size=13, fill=MUTED)
    out += t(720, 310, '/Users/me/.ssh/x', size=16, weight=700)
    out += t(850, 400, 'then match: protected', size=14, anchor='middle', fill=MUTED)
    return out, 'Resolve, then check'


def fig_review_bottleneck():
    out = t(250, 180, 'HIGH VS LOW AI ADOPTION, SAME TEAMS', size=12, fill=MUTED, extra='letter-spacing="1.5"')
    rows = [('merged PRs', 98, False), ('PR size', 154, False), ('review time', 91, True)]
    x0, maxw = 250, 480
    for i, (label, v, hot) in enumerate(rows):
        y = 225 + i * 80
        out += t(x0, y, label, size=16, weight=600, mono=False)
        w = maxw * v / 154
        out += bar(x0, y + 16, maxw, h=26, op=0.08)
        out += bar(x0, y + 16, w, h=26, op=0.95 if hot else 0.4)
        out += t(x0 + maxw + 24, y + 38, '+%d%%' % v, size=22, weight=700)
    out += t(250, 475, 'Faros AI, 10,000+ developers', size=13, fill=MUTED)
    return out, 'Review is the bottleneck'


def fig_agent_consumer():
    out = panel(250, 160, 400, 320, r=14)
    out += t(274, 192, 'llms.txt', size=13, fill=MUTED, weight=600)
    lines = [('# Site name', 700, PAPER), ('> One-line summary', 500, MUTED), ('', 500, PAPER),
             ('## Docs', 700, PAPER), ('- [Page](url): note', 500, PAPER), ('- [Page](url): note', 500, PAPER),
             ('', 500, PAPER), ('## Optional', 700, PAPER), ('- [Page](url): note', 500, MUTED)]
    for i, (s, w, c) in enumerate(lines):
        if s:
            out += t(274, 236 + i * 26, s.replace('>', '&gt;'), size=15, weight=w, fill=c)
    out += panel(690, 170, 370, 200, r=14)
    out += t(714, 205, 'error', size=13, fill=MUTED, weight=600)
    jl = ['{', '  "code": "validation_error",', '  "message": "...",', '  "param": "amount"', '}']
    for i, s in enumerate(jl):
        out += t(714, 240 + i * 26, s.replace(' ', '&#160;'), size=15, weight=600 if 'code' in s else 500, fill=PAPER if 'code' in s else MUTED)
    out += pill(800, 420, 160, 44, 'MCP server', size=15)
    out += pill(970, 420, 160, 44, 'OpenAPI', size=15, dash='4 5')
    return out, 'Docs an agent can read'


def fig_second_ai():
    y = 220
    out = panel(250, y, 210, 110, r=14)
    out += t(274, y + 42, 'executor', size=17, weight=700, mono=False)
    out += t(274, y + 72, '"done"', size=15, fill=MUTED)
    out += ln(466, y + 55, 584, y + 55, sw=2.2, arrow=True)
    out += panel(590, y, 230, 110, r=14)
    out += t(614, y + 42, 'verifier', size=17, weight=700, mono=False)
    out += t(614, y + 72, 'fresh context', size=14, fill=MUTED)
    out += ln(826, y + 55, 904, y + 55, sw=2.2, arrow=True)
    out += panel(910, y, 150, 110, r=14)
    out += t(985, y + 52, '~1 in 3', size=22, weight=700, anchor='middle')
    out += t(985, y + 80, 'refuted', size=14, anchor='middle', fill=MUTED)
    out += t(250, 400, '14-day measurement', size=12, fill=MUTED, extra='letter-spacing="1.5"')
    for i in range(3):
        out += bar(250 + i * 130, 418, 120, h=26, op=0.95 if i == 0 else 0.15)
    return out, 'A second AI checks'


def fig_where_wrong():
    rows = [('made-up packages', 'look it up first'), ('last year\'s API', 'check the changelog'),
            ('unsafe but working', 'ask where input goes'), ('tests that can\'t fail', 'break the code')]
    out = t(260, 180, 'AI FAILURE', size=12, fill=MUTED, extra='letter-spacing="1.5"')
    out += t(700, 180, 'WHAT REVIEW CATCHES', size=12, fill=MUTED, extra='letter-spacing="1.5"')
    for i, (a, b) in enumerate(rows):
        cy = 235 + i * 72
        out += pill(430, cy, 360, 48, a, size=15, dash='4 5')
        out += ln(620, cy, 678, cy, sw=1.8, arrow=True, op=0.7)
        out += pill(870, cy, 340, 48, b, filled=True, size=15)
    return out, 'Where AI gets it wrong'


def fig_working_from_sao_paulo():
    out = ''
    x0, x1, y = 270, 1040, 300
    out += t(x0, 190, 'one day, three time zones', size=12, fill=MUTED, extra='letter-spacing="1"')
    out += ln(x0 + 100, 250, x0 + 100, 400, sw=1, op=0.2)
    def px(h):
        return x0 + 100 + h * 70
    labels = [('Europe', 250, 0.0, 4.5), ('São Paulo', 310, 2.0, 6.5), ('US', 370, 4.0, 8.5)]
    for name, yy, a, b in labels:
        out += t(x0, yy + 5, name, size=15, weight=700, mono=False)
        out += bar(px(0), yy - 9, px(9) - px(0), h=18, op=0.08)
        out += bar(px(a), yy - 9, px(b) - px(a), h=18, op=0.55)
    out += panel(px(4.0) - 4, 232, px(4.5) - px(4.0) + 8, 164, r=8, fill=PANEL, sop=0.9, shadow=False, dash='5 5')
    out += t(px(4.25), 428, 'overlap = calls', size=13, anchor='middle', weight=600)
    out += t(px(0), 456, 'everything else: written, with context', size=13, fill=MUTED)
    return out, 'Overlap for calls, writing for the rest'


def fig_ten_years_of_frontend():
    out = ''
    pts = [('2016', 'jQuery'), ('2018', 'React'), ('2019', 'Hooks'), ('2023', 'App Router'), ('2026', 'AI agents')]
    x0, gap, y = 300, 175, 310
    out += ln(x0, y, x0 + gap * 4, y, sw=1.5, op=0.35)
    for i, (yr, lab) in enumerate(pts):
        cx = x0 + i * gap
        last = i == 4
        out += circ(cx, y, 9, fill=PAPER if last else PANEL, sw=2)
        out += t(cx, y - 34, yr, size=15, anchor='middle', weight=700)
        out += t(cx, y + 44, lab, size=14, anchor='middle', fill=PAPER if last else MUTED, weight=600)
    out += t(x0, 200, 'frontend, 2016 - 2026', size=12, fill=MUTED, extra='letter-spacing="1"')
    out += t(x0, 420, 'React Hooks: Feb 2019  ·  App Router stable: May 2023', size=13, fill=MUTED)
    return out, 'Ten years of frontend'


def fig_micro_frontends_or_monorepo():
    out = ''
    out += panel(270, 190, 360, 230, r=14)
    out += t(294, 226, 'MICRO FRONTENDS', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += pill(375, 310, 130, 44, 'account', size=13)
    out += pill(525, 310, 130, 44, 'checkout', size=13)
    out += ln(445, 330, 445, 352, sw=1, op=0)
    out += t(294, 396, 'deploys independently', size=13, fill=MUTED)
    out += panel(690, 190, 360, 230, r=14)
    out += t(714, 226, 'MONOREPO', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += panel(714, 250, 312, 100, r=10, fill='#0e0e0e', shadow=False)
    out += t(734, 282, 'apps/web', size=14, weight=600)
    out += t(734, 306, 'packages/ui', size=14, fill=MUTED)
    out += t(734, 330, 'turbo.json', size=14, fill=MUTED)
    out += t(714, 396, 'shares code, one release', size=13, fill=MUTED)
    out += t(660, 312, 'or', size=15, anchor='middle', weight=700, mono=False)
    return out, 'Where code lives vs how it ships'


def fig_uptime_is_a_frontend_job():
    out = ''
    out += t(270, 205, '99.9% / 30 days', size=13, fill=MUTED, extra='letter-spacing="1"')
    out += t(270, 290, '43.2', size=84, weight=700)
    out += t(520, 290, 'min', size=26, fill=MUTED)
    out += t(270, 330, 'of downtime allowed', size=15, fill=MUTED)
    out += bar(270, 372, 500, h=12, op=0.2)
    out += bar(270, 372, 12, h=12, op=1)
    out += t(270, 412, '43,200 min x 0.1%', size=13, fill=MUTED)
    out += panel(800, 215, 250, 150, r=14)
    out += t(824, 250, 'API: 200 OK', size=14, weight=600)
    out += t(824, 285, 'Pay button: broken', size=14, weight=600)
    out += ln(824, 305, 1026, 305, sw=1, op=0.2)
    out += t(824, 335, 'only the browser sees it', size=12, fill=MUTED)
    return out, 'Up on the server, down for the user'


def fig_flashcards():
    x, y, w, h = 250, 160, 430, 300
    out = panel(x, y, w, h, r=18)
    out += t(x + 28, y + 40, 'DUE TODAY · 12', size=11, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += t(x + w / 2, y + 112, 'glean', size=40, anchor='middle', weight=700, mono=False)
    out += t(x + w / 2, y + 146, '/ɡliːn/', size=16, anchor='middle', fill=MUTED)
    out += t(x + w / 2, y + 182, 'to gather bit by bit', size=15, anchor='middle')
    labels = ['Again', 'Hard', 'Good', 'Easy']
    for i, lab in enumerate(labels):
        out += pill(x + 66 + i * 100, y + 250, 86, 38, lab, filled=(lab == 'Good'), size=13)
    cx = 760
    out += panel(cx, 200, 260, 190, r=14, dash='5 6', shadow=False)
    out += t(cx + 24, 236, 'AI tutor', size=16, weight=700, mono=False)
    for i, line in enumerate(['writes cards', 'checks sentences', 'coaches weak spots']):
        out += check(cx + 26, 268 + i * 34, 0.6, sw=2.2)
        out += t(cx + 54, 274 + i * 34, line, size=13)
    out += t(cx + 24, 376, 'never touches intervals', size=12, fill=MUTED)
    out += ln(x + w + 12, 310, cx - 12, 310, sw=1.6, dash='4 6', op=0.5)
    return out, 'SM-2 schedules, AI coaches'


def fig_murmur():
    out = ''
    tracks = [('You', 'microphone', 200), ('Others', 'system audio', 300)]
    heights = [10, 22, 34, 18, 40, 26, 12, 30, 44, 20, 14, 36, 24, 16, 38, 22, 10, 28]
    for label, src, cy in tracks:
        out += t(250, cy - 30, label, size=15, weight=700, mono=False)
        out += t(250, cy - 12, src, size=12, fill=MUTED)
        for i, hgt in enumerate(heights):
            hh = hgt * (0.8 if label == 'You' else 1)
            out += f'<rect x="{252 + i * 13}" y="{cy + 20 - hh / 2}" width="7" height="{hh}" rx="3.5" fill="{PAPER}" opacity="0.75"/>'
    out += ln(500, 250, 560, 250, sw=2, arrow=True, op=0.7)
    out += pill(660, 250, 190, 50, 'on-device ASR', size=14)
    out += ln(760, 250, 815, 250, sw=2, arrow=True, op=0.7)
    out += panel(820, 190, 200, 120, r=14)
    out += t(842, 224, 'meeting.md', size=14, weight=700)
    for i, wdt in enumerate([140, 110, 150, 90]):
        out += bar(842, 242 + i * 16, wdt, h=7, op=0.25)
    out += p('M920 316 L920 400', sw=1.8, dash='5 6', arrow=True, op=0.6)
    out += t(920, 430, 'text only → summary CLI', size=13, anchor='middle', fill=MUTED)
    out += panel(250, 380, 470, 64, r=12, dash='5 6', shadow=False)
    out += t(274, 418, '.m4a stays in ~/MeetingNotes', size=14, weight=600)
    return out, 'The audio stays on the Mac'


def fig_stablecoins_questions():
    out = t(250, 180, 'SAME PARSEUNITS CALL, TWO NETWORKS', size=12, fill=MUTED, weight=600, extra='letter-spacing="1.5"')
    out += panel(250, 205, 380, 150, r=14)
    out += t(274, 245, 'Ethereum', size=16, weight=700, mono=False)
    out += t(274, 280, 'decimals() = 6', size=15, weight=600)
    out += t(274, 312, 'parseUnits(\'49.90\', 6)', size=14, fill=MUTED)
    out += circ(590, 330, 16, fill=PAPER, sw=0) + check(582, 330, 0.7, sw=2.6, color=INK)
    out += panel(680, 205, 380, 150, r=14, dash='6 6')
    out += t(704, 245, 'BNB Chain', size=16, weight=700, mono=False)
    out += t(704, 280, 'decimals() = 18', size=15, weight=600)
    out += t(704, 312, 'parseUnits(\'49.90\', 6)', size=14, fill=MUTED)
    out += t(704, 338, 'wrong by 10^12', size=13, weight=600)
    out += t(250, 410, 'read decimals() per network', size=14, fill=MUTED)
    out += t(250, 440, 'and store it with the address', size=14, fill=MUTED)
    return out, 'Decimals differ by network'


def fig_fake_recruiters():
    out = panel(250, 180, 420, 270, r=14)
    out += t(274, 220, 'take-home-test/', size=16, weight=700)
    out += t(274, 262, 'package.json', size=14, weight=600)
    out += t(298, 290, '"postinstall": "node …"', size=13, fill=MUTED)
    out += t(274, 332, '.vscode/tasks.json', size=14, weight=600)
    out += t(298, 360, '"runOn": "folderOpen"', size=13, fill=MUTED)
    out += t(274, 402, 'src/ …', size=14, fill=MUTED)
    out += t(274, 430, 'read first, run later', size=13, weight=600)
    out += ln(690, 315, 760, 315, sw=2, arrow=True, op=0.7)
    out += panel(780, 200, 280, 230, r=14, dash='6 6')
    out += t(800, 236, 'VM or container', size=16, weight=700, mono=False)
    out += t(800, 280, 'no SSH keys', size=14)
    out += t(800, 312, 'no .env files', size=14)
    out += t(800, 344, 'no browser profile', size=14)
    out += t(800, 376, 'no wallets', size=14)
    return out, 'Read it before you run it'


def fig_open_standards():
    x, y, w, row = 250, 218, 700, 58
    cols = [x + 62, x + 86, x + 420]
    out = verid(x, 150, 38)
    out += t(x + 76, 176, 'permission.dmn', size=17, weight=600)
    out += t(x + w, 176, '1 rule changed', size=14, fill=MUTED, anchor='end')
    out += panel(x, y, w, row * 4, r=14)
    out += t(x + 31, y + 36, 'U', size=16, weight=700, anchor='middle')
    out += t(cols[1], y + 36, 'you want to build on', size=14, fill=MUTED)
    out += t(cols[2], y + 36, 'permission', size=14, fill=MUTED)
    rows = [
        ('1', "someone's code", 'ask the owner', 'same'),
        ('2', 'an open standard', 'ask a vendor', 'removed'),
        ('2', 'an open standard', 'not needed', 'added'),
    ]
    for i, (number, subject, answer, state) in enumerate(rows):
        top = y + row * (i + 1)
        base = top + 36
        color = MUTED if state == 'removed' else PAPER
        if state == 'added':
            out += f'<path d="M{x} {top} h{w} v{row - 14} a14 14 0 0 1 -14 14 h-{w - 28} a14 14 0 0 1 -14 -14 Z" fill="{VERID_LIGHT}" opacity="0.24"/>'
            out += t(x - 24, base, '+', size=20, weight=700, fill=VERID_LIGHT, anchor='middle')
        if state == 'removed':
            out += t(x - 24, base, '-', size=20, weight=700, fill=MUTED, anchor='middle')
            out += ln(cols[2], base - 5, cols[2] + 122, base - 5, sw=1.5, op=0.7)
        out += ln(x, top, x + w, top, sw=1.5, op=0.14)
        out += t(x + 31, base, number, size=15, fill=MUTED, anchor='middle')
        out += t(cols[1], base, subject, size=17, fill=color, weight=600)
        out += t(cols[2], base, answer, size=17, fill=color, weight=700 if state == 'added' else 500)
    out += ln(cols[0], y, cols[0], y + row * 4, sw=1.5, op=0.14)
    out += ln(cols[2] - 24, y, cols[2] - 24, y + row * 4, sw=1.5, op=0.3)
    return out, 'No permission needed'


def fig_home():
    out = ''
    cards = [(720, 130, -6, 0.45), (760, 155, -2, 0.7), (800, 180, 3, 1)]
    for i, (x, y, rot, op) in enumerate(cards):
        g = panel(0, 0, 280, 330, r=16, shadow=False)
        g += f'<rect x="16" y="16" width="248" height="130" rx="10" fill="{INK}" stroke="#fff" stroke-opacity="0.08"/>'
        g += f'<rect x="16" y="16" width="248" height="130" rx="10" fill="url(#dots)"/>'
        if i == 2:
            g += logo(121, 50, 62)
            g += f'<rect x="16" y="166" width="54" height="22" rx="11" fill="{PAPER}"/>'
            g += t(43, 181, 'blog', size=11, weight=600, fill=INK, anchor='middle')
        g += bar(16, 206, 220, h=12, op=0.75 if i == 2 else 0.3)
        g += bar(16, 228, 170, h=12, op=0.75 if i == 2 else 0.3)
        g += bar(16, 262, 240, op=0.18)
        g += bar(16, 278, 200, op=0.18)
        g += bar(16, 304, 90, op=0.28)
        out += f'<g transform="translate({x} {y}) rotate({rot} 140 165)" opacity="{op}" filter="url(#sh)">{g}</g>'
    return out, 'Notes on building products'


FIGS = {
    'hello-world': fig_hello_world,
    'developer-of-the-future': fig_developer_of_the_future,
    'entrepreneurs-dont-care-about-your-ai-opinion': fig_entrepreneurs,
    'ai-job-apocalypse': fig_ai_job_apocalypse,
    'fail-fast-ai-workflow': fig_fail_fast,
    'klappay': fig_klap,
    'klappay-non-custodial-lessons': fig_klap_lessons,
    'webhook-is-not-a-receipt': fig_webhook,
    'when-in-doubt-deny': fig_deny,
    'design-system-for-ai': fig_design_system,
    'visible-is-not-final': fig_visible_not_final,
    'users-type-the-wrong-amount': fig_wrong_amount,
    'money-is-not-a-float': fig_money_float,
    'email-already-registered': fig_email_registered,
    'measure-before-you-pick-a-stack': fig_measure_stack,
    'test-your-guardrails': fig_guardrails,
    'a-number-on-every-event': fig_event_seq,
    'canonicalize-before-you-check': fig_canonicalize,
    'review-is-the-bottleneck': fig_review_bottleneck,
    'your-next-api-consumer-is-an-agent': fig_agent_consumer,
    'a-second-ai-checks-the-first': fig_second_ai,
    'where-ai-gets-it-wrong': fig_where_wrong,
    'working-from-sao-paulo': fig_working_from_sao_paulo,
    'ten-years-of-frontend': fig_ten_years_of_frontend,
    'micro-frontends-or-monorepo': fig_micro_frontends_or_monorepo,
    'uptime-is-a-frontend-job': fig_uptime_is_a_frontend_job,
    'flashcards-with-an-ai-tutor': fig_flashcards,
    'meeting-notes-on-device': fig_murmur,
    'stablecoins-engineering-questions': fig_stablecoins_questions,
    'fake-recruiters-malware': fig_fake_recruiters,
    'open-standards-are-not-corporate-property': fig_open_standards,
}
