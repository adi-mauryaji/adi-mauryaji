"""Builds the measured panels: the two architecture diagrams and their number strips.

Run from the repo root:  python3 assets/src/build_panels.py
Numbers come from assets/src/bench.json, so a workflow can rewrite that file
and re-run this script to refresh the SVGs.

Design rule: every number stays readable at every moment. Animation only adds
motion on top of a composition that is already complete at t=0, so a visitor
who lands mid-loop never sees a half-drawn panel.
"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

SRC = Path(__file__).resolve().parent
OUT = SRC.parent

# ---------------------------------------------------------------- THEME
VIOLET, CYAN, GREEN, AMBER = "#a78bfa", "#22d3ee", "#4ade80", "#fbbf24"
TEXT, MUTED, BG, BORDER = "#e6edf3", "#8b949e", "#0d1117", "#30363d"
PANEL, TRACK = "#11161d", "#1c2129"
SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, 'DejaVu Sans Mono', monospace"
HUE = {"violet": VIOLET, "cyan": CYAN, "green": GREEN, "amber": AMBER,
       "text": TEXT, "muted": MUTED}

data = json.loads((SRC / "bench.json").read_text())
rag = json.loads((SRC / "rag.json").read_text())


# ---------------------------------------------------------------- CASCADE
def cascade():
    """Three tiers, one travelling request, and the measured routing split.

    One honest bar instead of three: on CLINC150 the keyword tier never fired,
    so per-tier shares would have shown a 0%. The bar reports what was measured.
    """
    w, h = 1200, 352
    dur = 5.0
    spine_y = 152
    x0, x1 = 44, 1156
    panels = [(120, 420), (450, 750), (780, 1080)]
    tiers = data["tiers"]

    keys = [(0.00, x0), (0.08, 120), (0.22, 420), (0.27, 450),
            (0.41, 750), (0.46, 780), (0.63, 1080), (0.72, x1), (1.00, x1)]
    dot_times = ";".join(f"{k:.4f}" for k, _ in keys)
    dot_vals = ";".join(str(v) for _, v in keys)
    windows = [(0.08, 0.22), (0.27, 0.41), (0.46, 0.63)]

    def pulse(a, b, lo, hi):
        t = f"0;{a - 0.02:.4f};{a:.4f};{b:.4f};{b + 0.02:.4f};1"
        v = f"{lo};{lo};{hi};{hi};{lo};{lo}"
        return (f'<animate attributeName="opacity" values="{v}" keyTimes="{t}" '
                f'dur="{dur}s" repeatCount="indefinite" calcMode="linear"/>')

    p = []
    add = p.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Request cascade: keyword rules, then a sentence encoder, then a '
        f'local Gemma model only when the cheaper tiers are unsure. On CLINC150, 83 percent of '
        f'requests were answered before the model loaded.">')
    add('<style>')
    add(f'    text {{ font-family: {SANS}; }}')
    add(f'    .m {{ font-family: {MONO}; }}')
    add('    .lbl { letter-spacing: 1.6px; text-transform: uppercase; }')
    add('    .live { animation: lv 2.4s ease-in-out infinite; }')
    add('    @keyframes lv { 0%,100% { opacity: .35 } 50% { opacity: 1 } }')
    add('  </style>')
    add('  <defs><filter id="glow" x="-120%" y="-400%" width="340%" height="900%">'
        '<feGaussianBlur stdDeviation="7"/></filter></defs>')
    add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG}" stroke="{BORDER}"/>')

    add(f'<text class="m lbl" x="40" y="40" font-size="13" fill="{MUTED}">request cascade</text>')
    tag = data["tag"]
    add(f'<circle class="live" cx="{1160 - len(tag) * 7.9 - 14:.0f}" cy="35" r="4" fill="{GREEN}"/>')
    add(f'<text class="m" x="1160" y="40" font-size="13" fill="{MUTED}" text-anchor="end">'
        f'{escape(tag)}</text>')
    add(f'<text class="m" x="40" y="80" font-size="16" fill="{MUTED}">'
        f'<tspan fill="{VIOLET}">&#187;</tspan> &#8220;{escape(data["query"])}&#8221;</text>')

    add(f'<line x1="{x0}" y1="{spine_y}" x2="{x1}" y2="{spine_y}" stroke="{BORDER}" stroke-width="2"/>')
    add(f'<circle cx="{x0}" cy="{spine_y}" r="4" fill="{BORDER}"/>')
    add(f'<path d="M{x1 - 10} {spine_y - 6} L{x1} {spine_y} L{x1 - 10} {spine_y + 6}Z" fill="{BORDER}"/>')

    for i, ((px, pxr), t) in enumerate(zip(panels, tiers)):
        c = HUE[t["color"]]
        pw = pxr - px
        add(f'<rect x="{px}" y="104" width="{pw}" height="96" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
        add(f'<rect x="{px}" y="104" width="{pw}" height="96" rx="12" fill="none" stroke="{c}" '
            f'stroke-width="1.6" opacity="0">{pulse(windows[i][0], windows[i][1], 0, 1)}</rect>')
        add(f'<rect x="{px}" y="104" width="4" height="96" rx="2" fill="{c}" opacity=".55"/>')
        add(f'<text x="{px + 24}" y="140" font-size="18" font-weight="600" fill="{c}">'
            f'{escape(t["name"])}</text>')
        add(f'<text x="{px + 24}" y="166" font-size="13" fill="{MUTED}">{escape(t["desc"])}</text>')
        if t["note"]:
            add(f'<text class="m" x="{pxr - 24}" y="140" font-size="14" fill="{TEXT}" '
                f'text-anchor="end">{escape(t["note"])}</text>')

    add(f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" '
        f'keyTimes="0;0.04;0.70;0.76;1" dur="{dur}s" repeatCount="indefinite"/>'
        f'<circle cy="{spine_y}" r="9" fill="{CYAN}" opacity=".5" filter="url(#glow)">'
        f'<animate attributeName="cx" values="{dot_vals}" keyTimes="{dot_times}" dur="{dur}s" '
        f'repeatCount="indefinite" calcMode="linear"/></circle>'
        f'<circle cy="{spine_y}" r="5" fill="{TEXT}">'
        f'<animate attributeName="cx" values="{dot_vals}" keyTimes="{dot_times}" dur="{dur}s" '
        f'repeatCount="indefinite" calcMode="linear"/></circle></g>')

    # the measured routing split, as one bar
    r = data["routing"]
    bx, bw, by = 120, 960, 258
    cut = bw * r["share"] / 100
    lc, rc = HUE[r["left_color"]], HUE[r["right_color"]]
    add(f'<text class="m lbl" x="{bx}" y="242" font-size="11" fill="{MUTED}">where requests end</text>')
    add(f'<rect x="{bx}" y="{by}" width="{bw}" height="14" rx="7" fill="{TRACK}"/>')
    add(f'<path d="M{bx + 7} {by}h{cut - 7}v14h{-(cut - 7)}a7 7 0 0 1 0-14z" fill="{lc}"/>')
    add(f'<path d="M{bx + cut + 2} {by}h{bw - cut - 9}a7 7 0 0 1 0 14h{-(bw - cut - 9)}z" fill="{rc}"/>')
    add(f'<text class="m" x="{bx}" y="294" font-size="14" fill="{lc}">{escape(r["left_label"])}</text>')
    add(f'<text class="m" x="{bx + bw}" y="294" font-size="14" fill="{rc}" text-anchor="end">'
        f'{escape(r["right_label"])}</text>')

    add(f'<text class="m" x="600" y="330" font-size="13" fill="{MUTED}" text-anchor="middle">'
        f'{escape(data["note"])}</text>')
    add('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- STRIP
def strip(d, tagline="measured, not guessed"):
    w, h = 1200, 180
    cells = d["cells"]
    n = len(cells)
    left, right = 40, 1160
    cw = (right - left) / n

    p = []
    add = p.append
    labels = ", ".join(f'{c["value"]} {c["label"]}' for c in cells)
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Measured numbers: {escape(labels)}.">')
    add(f'''<style>
    text {{ font-family: {SANS}; }}
    .m {{ font-family: {MONO}; }}
    .lbl {{ letter-spacing: 1.6px; text-transform: uppercase; }}
    .live {{ animation: lv 2.4s ease-in-out infinite; }}
    @keyframes lv {{ 0%,100% {{ opacity: .35 }} 50% {{ opacity: 1 }} }}
  </style>
  <defs>
    <linearGradient id="sweep" x1="-0.4" y1="0" x2="0" y2="0">
      <stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{VIOLET}" stop-opacity=".10"/>
      <stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
      <animate attributeName="x1" values="-0.4;1.0" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0;1.4" dur="7s" repeatCount="indefinite"/>
    </linearGradient>
  </defs>''')

    add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG}" stroke="{BORDER}"/>')
    add(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="13" fill="url(#sweep)"/>')

    add(f'<circle class="live" cx="46" cy="32" r="4" fill="{GREEN}"/>')
    add(f'<text class="m lbl" x="60" y="37" font-size="13" fill="{MUTED}">{escape(tagline)}</text>')
    add(f'<text class="m" x="1160" y="37" font-size="13" fill="{MUTED}" text-anchor="end">'
        f'measured {escape(d["generated"])}</text>')

    for i, c in enumerate(cells):
        cx = left + cw * (i + 0.5)
        add(f'<text class="m" x="{cx:.0f}" y="100" font-size="38" font-weight="700" '
            f'fill="{HUE[c["color"]]}" text-anchor="middle">{escape(c["value"])}</text>')
        add(f'<text x="{cx:.0f}" y="126" font-size="15" fill="{MUTED}" text-anchor="middle">'
            f'{escape(c["label"])}</text>')
        if i:
            add(f'<line x1="{left + cw * i:.0f}" y1="62" x2="{left + cw * i:.0f}" y2="134" '
                f'stroke="{BORDER}"/>')

    add(f'<text class="m" x="600" y="162" font-size="13" fill="{MUTED}" text-anchor="middle">'
        f'{escape(d["hardware"])}</text>')
    add('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- PIPELINE
def pipeline():
    """Four searches run at once, a fusion ranks them, a reranker re-ranks them.

    Drawn as converge-then-continue, so it reads as a different shape from the
    cascade: that one is a fallback chain, this one is parallel work merging.
    """
    w, h = 1200, 420
    dur = 6.0
    lanes, stages = rag["lanes"], rag["stages"]
    lx, lw = 120, 330                      # lane panels
    lh, gap = 56, 10
    bus, join = 88, 478                    # the vertical rails on either side
    tops = [104 + i * (lh + gap) for i in range(len(lanes))]
    mids = [t + lh / 2 for t in tops]
    axis = (mids[0] + mids[-1]) / 2

    def pulse(a, b, lo, hi):
        t = f"0;{a - 0.02:.4f};{a:.4f};{b:.4f};{b + 0.02:.4f};1"
        v = f"{lo};{lo};{hi};{hi};{lo};{lo}"
        return (f'<animate attributeName="opacity" values="{v}" keyTimes="{t}" '
                f'dur="{dur}s" repeatCount="indefinite" calcMode="linear"/>')

    p = []
    add = p.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Hybrid retrieval: dense, BM25 keyword, entity graph and citation '
        f'hop searches run concurrently, a weighted reciprocal rank fusion merges them, a '
        f'cross-encoder reranks the top 40 and lifts recall at 1 from 0.667 to 0.817, and the '
        f'answer cites its sources.">')
    add('<style>')
    add(f'    text {{ font-family: {SANS}; }}')
    add(f'    .m {{ font-family: {MONO}; }}')
    add('    .lbl { letter-spacing: 1.6px; text-transform: uppercase; }')
    add('    .live { animation: lv 2.4s ease-in-out infinite; }')
    add('    @keyframes lv { 0%,100% { opacity: .35 } 50% { opacity: 1 } }')
    add('  </style>')
    add('  <defs><filter id="glow2" x="-200%" y="-200%" width="500%" height="500%">'
        '<feGaussianBlur stdDeviation="7"/></filter></defs>')
    add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG}" stroke="{BORDER}"/>')

    # header
    add(f'<text class="m lbl" x="40" y="40" font-size="13" fill="{MUTED}">hybrid retrieval</text>')
    tag = rag["scale"]
    add(f'<circle class="live" cx="{1160 - len(tag) * 7.9 - 14:.0f}" cy="35" r="4" fill="{GREEN}"/>')
    add(f'<text class="m" x="1160" y="40" font-size="13" fill="{MUTED}" text-anchor="end">'
        f'{escape(tag)}</text>')
    add(f'<text class="m" x="40" y="80" font-size="16" fill="{MUTED}">'
        f'<tspan fill="{VIOLET}">&#187;</tspan> &#8220;{escape(rag["query"])}&#8221;</text>')

    # rails: in from the left, out to the fusion
    add(f'<path d="M60 {axis}H{bus}" stroke="{BORDER}" stroke-width="2" fill="none"/>')
    add(f'<circle cx="60" cy="{axis}" r="4" fill="{BORDER}"/>')
    for x in (bus, join):
        add(f'<line x1="{x}" y1="{mids[0]}" x2="{x}" y2="{mids[-1]}" stroke="{BORDER}" stroke-width="2"/>')
    add(f'<path d="M{join} {axis}H510" stroke="{BORDER}" stroke-width="2" fill="none"/>')

    for t, m, ln in zip(tops, mids, lanes):
        c = HUE[ln["color"]]
        add(f'<line x1="{bus}" y1="{m}" x2="{lx}" y2="{m}" stroke="{BORDER}" stroke-width="2"/>')
        add(f'<line x1="{lx + lw}" y1="{m}" x2="{join}" y2="{m}" stroke="{BORDER}" stroke-width="2"/>')
        add(f'<rect x="{lx}" y="{t}" width="{lw}" height="{lh}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>')
        add(f'<rect x="{lx}" y="{t}" width="{lw}" height="{lh}" rx="10" fill="none" stroke="{c}" '
            f'stroke-width="1.6" opacity="0">{pulse(0.06, 0.34, 0, 1)}</rect>')
        add(f'<rect x="{lx}" y="{t}" width="4" height="{lh}" rx="2" fill="{c}" opacity=".55"/>')
        add(f'<text x="{lx + 18}" y="{t + 24}" font-size="16" font-weight="600" fill="{c}">'
            f'{escape(ln["name"])}</text>')
        add(f'<text class="m" x="{lx + lw - 16}" y="{t + 24}" font-size="14" fill="{TEXT}" '
            f'text-anchor="end">{escape(ln["lat"])}</text>')
        add(f'<text x="{lx + 18}" y="{t + 44}" font-size="13" fill="{MUTED}">{escape(ln["sub"])}</text>')
        add(f'<text class="m" x="{lx + lw - 16}" y="{t + 44}" font-size="13" fill="{MUTED}" '
            f'text-anchor="end">{escape(ln["metric"])}</text>')

        # one request per lane, all four moving at once, folding onto the axis
        kt = "0;0.06;0.34;0.40;0.46;0.50;1"
        cx = f"{bus};{bus};{lx + lw};{join};{join};510;510"
        cy = f"{m};{m};{m};{m};{axis};{axis};{axis}"
        anim = (f'<animate attributeName="cx" values="{cx}" keyTimes="{kt}" dur="{dur}s" '
                f'repeatCount="indefinite" calcMode="linear"/>'
                f'<animate attributeName="cy" values="{cy}" keyTimes="{kt}" dur="{dur}s" '
                f'repeatCount="indefinite" calcMode="linear"/>')
        add(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" '
            f'keyTimes="0;0.03;0.05;0.49;0.50;1" dur="{dur}s" repeatCount="indefinite"/>'
            f'<circle r="8" fill="{c}" opacity=".55" filter="url(#glow2)">{anim}</circle>'
            f'<circle r="4.5" fill="{TEXT}">{anim}</circle></g>')

    # the three stages the merged request passes through
    x = 510
    spans, windows = [], [(0.48, 0.56), (0.60, 0.74), (0.78, 0.88)]
    for st, win in zip(stages, windows):
        c = HUE[st["color"]]
        sw = st["w"]
        y = axis - 28
        spans.append((x, x + sw))
        add(f'<rect x="{x}" y="{y}" width="{sw}" height="56" rx="10" fill="{PANEL}" stroke="{BORDER}"/>')
        add(f'<rect x="{x}" y="{y}" width="{sw}" height="56" rx="10" fill="none" stroke="{c}" '
            f'stroke-width="1.6" opacity="0">{pulse(win[0], win[1], 0, 1)}</rect>')
        add(f'<text x="{x + sw / 2:.0f}" y="{y + 24}" font-size="16" font-weight="600" fill="{c}" '
            f'text-anchor="middle">{escape(st["name"])}</text>')
        add(f'<text class="m" x="{x + sw / 2:.0f}" y="{y + 44}" font-size="13" fill="{MUTED}" '
            f'text-anchor="middle">{escape(st["sub"])}</text>')
        x += sw + 30
        if x < 1160:
            add(f'<line x1="{x - 30}" y1="{axis}" x2="{x - 8}" y2="{axis}" stroke="{BORDER}" stroke-width="2"/>')
            add(f'<path d="M{x - 12} {axis - 5} L{x - 4} {axis} L{x - 12} {axis + 5}Z" fill="{BORDER}"/>')

    # the merged request, continuing through the stages
    kt = "0;0.48;0.56;0.60;0.74;0.78;0.88;1"
    cxs = (f'{spans[0][0]};{spans[0][0]};{spans[0][1]};{spans[1][0]};{spans[1][1]};'
           f'{spans[2][0]};{spans[2][1]};{spans[2][1]}')
    anim = (f'<animate attributeName="cx" values="{cxs}" keyTimes="{kt}" dur="{dur}s" '
            f'repeatCount="indefinite" calcMode="linear"/>')
    add(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" '
        f'keyTimes="0;0.47;0.49;0.88;0.90;1" dur="{dur}s" repeatCount="indefinite"/>'
        f'<circle cy="{axis}" r="9" fill="{CYAN}" opacity=".5" filter="url(#glow2)">{anim}</circle>'
        f'<circle cy="{axis}" r="5" fill="{TEXT}">{anim}</circle></g>')

    add(f'<text class="m" x="600" y="398" font-size="13" fill="{MUTED}" text-anchor="middle">'
        f'{escape(rag["note"])}</text>')
    add('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- MOBILE
# A 1200-unit panel squeezed into a 343 px phone column renders its 13 px type
# at about 4 px. These redraw the same content stacked on a 440-unit canvas,
# which lands near 0.78x instead, and the README picks them with <picture>.
MW, PAD = 440, 16


def _lines(text, limit=64):
    """Break a meta line on its own separators so it fits the narrow canvas."""
    parts = [p for p in re.split(r"\s+·\s+|;\s+", text) if p]
    out, cur = [], ""
    for part in parts:
        cand = part if not cur else cur + "  ·  " + part
        if len(cand) <= limit or not cur:
            cur = cand
        else:
            out.append(cur)
            cur = part
    if cur:
        out.append(cur)
    return out


def _open(w, h, label):
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'role="img" aria-label="{label}">']
    p.append('<style>')
    p.append(f'    text {{ font-family: {SANS}; }}')
    p.append(f'    .m {{ font-family: {MONO}; }}')
    p.append('    .lbl { letter-spacing: 1.4px; text-transform: uppercase; }')
    p.append('    .live { animation: lv 2.4s ease-in-out infinite; }')
    p.append('    @keyframes lv { 0%,100% { opacity: .35 } 50% { opacity: 1 } }')
    p.append('  </style>')
    p.append('  <defs><filter id="g" x="-300%" y="-300%" width="700%" height="700%">'
             '<feGaussianBlur stdDeviation="5"/></filter></defs>')
    p.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG}" stroke="{BORDER}"/>')
    return p


def _pulse(a, b, lo, hi, dur):
    t = f"0;{a - 0.02:.4f};{a:.4f};{b:.4f};{b + 0.02:.4f};1"
    v = f"{lo};{lo};{hi};{hi};{lo};{lo}"
    return (f'<animate attributeName="opacity" values="{v}" keyTimes="{t}" '
            f'dur="{dur}s" repeatCount="indefinite" calcMode="linear"/>')


def _dot(cx, cy, c, r, anim):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r + 4}" fill="{c}" opacity=".5" filter="url(#g)">{anim}</circle>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TEXT}">{anim}</circle>')


def cascade_mobile():
    w, dur = MW, 5.0
    tiers = data["tiers"]
    ph, gap, top = 72, 26, 74
    tops = [top + i * (ph + gap) for i in range(3)]
    bot = tops[-1] + ph
    bar_lab, bar_y = bot + 34, bot + 46
    lab_y, note_y = bot + 86, bot + 118
    notes = _lines(data["note"])
    h = note_y + 18 * len(notes)

    p = _open(w, h, "Request cascade: keyword rules, then a sentence encoder, then a local Gemma "
                    "model only when the cheaper tiers are unsure. On CLINC150, 83 percent of "
                    "requests were answered before the model loaded.")
    add = p.append
    add(f'<text class="m lbl" x="{PAD}" y="32" font-size="11" fill="{MUTED}">request cascade</text>')
    tag = "on-device  \u00b7  no network"
    add(f'<circle class="live" cx="{w - PAD - len(tag) * 6.6 - 12:.0f}" cy="28" r="3.5" fill="{GREEN}"/>')
    add(f'<text class="m" x="{w - PAD}" y="32" font-size="11" fill="{MUTED}" text-anchor="end">'
        f'{escape(tag)}</text>')
    add(f'<text class="m" x="{PAD}" y="58" font-size="13" fill="{MUTED}">'
        f'<tspan fill="{VIOLET}">&#187;</tspan> &#8220;{escape(data["query"])}&#8221;</text>')

    rail = PAD + 2
    add(f'<line x1="{rail}" y1="66" x2="{rail}" y2="{bot}" stroke="{BORDER}" stroke-width="2"/>')
    windows = [(0.06, 0.26), (0.32, 0.52), (0.58, 0.78)]
    for i, (t, tier) in enumerate(zip(tops, tiers)):
        c = HUE[tier["color"]]
        add(f'<rect x="{PAD}" y="{t}" width="{w - 2 * PAD}" height="{ph}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>')
        add(f'<rect x="{PAD}" y="{t}" width="{w - 2 * PAD}" height="{ph}" rx="10" fill="none" stroke="{c}" '
            f'stroke-width="1.5" opacity="0">{_pulse(*windows[i], 0, 1, dur)}</rect>')
        add(f'<rect x="{PAD}" y="{t}" width="4" height="{ph}" rx="2" fill="{c}" opacity=".7"/>')
        add(f'<text x="{PAD + 18}" y="{t + 29}" font-size="15" font-weight="600" fill="{c}">'
            f'{escape(tier["name"])}</text>')
        add(f'<text x="{PAD + 18}" y="{t + 51}" font-size="12" fill="{MUTED}">{escape(tier["desc"])}</text>')
        if tier["note"]:
            add(f'<text class="m" x="{w - PAD - 14}" y="{t + 29}" font-size="12" fill="{TEXT}" '
                f'text-anchor="end">{escape(tier["note"])}</text>')
        if i < 2:
            my = t + ph + gap / 2
            add(f'<path d="M{rail - 4} {my - 4} L{rail} {my + 3} L{rail + 4} {my - 4}Z" fill="{BORDER}"/>')

    keys = [(0.00, 66), (0.06, tops[0]), (0.26, tops[0] + ph), (0.32, tops[1]),
            (0.52, tops[1] + ph), (0.58, tops[2]), (0.78, bot), (0.88, bar_y), (1.00, bar_y)]
    anim = (f'<animate attributeName="cy" values="{";".join(str(v) for _, v in keys)}" '
            f'keyTimes="{";".join(f"{k:.4f}" for k, _ in keys)}" dur="{dur}s" '
            f'repeatCount="indefinite" calcMode="linear"/>')
    add(f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.04;0.86;0.92;1" '
        f'dur="{dur}s" repeatCount="indefinite"/>{_dot(rail, 66, CYAN, 4.5, anim)}</g>')

    r = data["routing"]
    bw = w - 2 * PAD
    cut = bw * r["share"] / 100
    lc, rc = HUE[r["left_color"]], HUE[r["right_color"]]
    add(f'<text class="m lbl" x="{PAD}" y="{bar_lab}" font-size="10" fill="{MUTED}">where requests end</text>')
    add(f'<rect x="{PAD}" y="{bar_y}" width="{bw}" height="14" rx="7" fill="{TRACK}"/>')
    add(f'<path d="M{PAD + 7} {bar_y}h{cut - 7}v14h{-(cut - 7)}a7 7 0 0 1 0-14z" fill="{lc}"/>')
    add(f'<path d="M{PAD + cut + 2} {bar_y}h{bw - cut - 9}a7 7 0 0 1 0 14h{-(bw - cut - 9)}z" fill="{rc}"/>')
    add(f'<text class="m" x="{PAD}" y="{lab_y}" font-size="12" fill="{lc}">'
        f'{escape(r["left_label_short"])}</text>')
    add(f'<text class="m" x="{w - PAD}" y="{lab_y}" font-size="12" fill="{rc}" text-anchor="end">'
        f'{escape(r["right_label"])}</text>')
    for i, line in enumerate(notes):
        add(f'<text class="m" x="{w / 2}" y="{note_y + 18 * i}" font-size="10" fill="{MUTED}" '
            f'text-anchor="middle">{escape(line)}</text>')
    add('</svg>')
    return "\n".join(p)


def pipeline_mobile():
    w, dur = MW, 6.0
    lanes, stages = rag["lanes"], rag["stages"]
    lh, lgap, ltop = 64, 14, 76
    ltops = [ltop + i * (lh + lgap) for i in range(len(lanes))]
    lbot = ltops[-1] + lh
    merge = lbot + 18
    sh, sgap, stop = 58, 16, merge + 24
    stops = [stop + i * (sh + sgap) for i in range(len(stages))]
    notes = _lines(rag["note"])
    note_y = stops[-1] + sh + 30
    h = note_y + 18 * len(notes)

    p = _open(w, h, "Hybrid retrieval: dense, BM25 keyword, entity graph and citation hop searches "
                    "run concurrently, a weighted reciprocal rank fusion merges them, a cross-encoder "
                    "reranks the top 40 and lifts recall at 1 from 0.667 to 0.817, and the answer "
                    "cites its sources.")
    add = p.append
    add(f'<text class="m lbl" x="{PAD}" y="32" font-size="11" fill="{MUTED}">hybrid retrieval</text>')
    tag = "4 searches, at once"
    add(f'<circle class="live" cx="{w - PAD - len(tag) * 6.6 - 12:.0f}" cy="28" r="3.5" fill="{GREEN}"/>')
    add(f'<text class="m" x="{w - PAD}" y="32" font-size="11" fill="{MUTED}" text-anchor="end">'
        f'{escape(tag)}</text>')
    add(f'<text class="m" x="{PAD}" y="58" font-size="12" fill="{MUTED}">'
        f'<tspan fill="{VIOLET}">&#187;</tspan> &#8220;{escape(rag["query"])}&#8221;</text>')

    # all four light up together: the concurrency is the point
    for t, ln in zip(ltops, lanes):
        c = HUE[ln["color"]]
        add(f'<rect x="{PAD}" y="{t}" width="{w - 2 * PAD}" height="{lh}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>')
        add(f'<rect x="{PAD}" y="{t}" width="{w - 2 * PAD}" height="{lh}" rx="10" fill="none" stroke="{c}" '
            f'stroke-width="1.5" opacity="0">{_pulse(0.06, 0.30, 0, 1, dur)}</rect>')
        add(f'<rect x="{PAD}" y="{t}" width="4" height="{lh}" rx="2" fill="{c}" opacity=".7"/>')
        add(f'<text x="{PAD + 18}" y="{t + 26}" font-size="14" font-weight="600" fill="{c}">'
            f'{escape(ln["name"])}</text>')
        add(f'<text class="m" x="{w - PAD - 14}" y="{t + 26}" font-size="12" fill="{TEXT}" '
            f'text-anchor="end">{escape(ln["lat"])}</text>')
        add(f'<text x="{PAD + 18}" y="{t + 48}" font-size="11.5" fill="{MUTED}">{escape(ln["sub"])}</text>')
        add(f'<text class="m" x="{w - PAD - 14}" y="{t + 48}" font-size="11.5" fill="{MUTED}" '
            f'text-anchor="end">{escape(ln["metric"])}</text>')
        anim = (f'<animate attributeName="cx" values="{PAD + 26};{PAD + 26};{w - PAD - 26};{w - PAD - 26}" '
                f'keyTimes="0;0.06;0.30;1" dur="{dur}s" repeatCount="indefinite" calcMode="linear"/>')
        add(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" '
            f'keyTimes="0;0.04;0.07;0.29;0.31;1" dur="{dur}s" repeatCount="indefinite"/>'
            f'{_dot(PAD + 26, t + lh / 2, c, 4, anim)}</g>')

    cx = w / 2
    add(f'<line x1="{PAD + 40}" y1="{merge}" x2="{w - PAD - 40}" y2="{merge}" stroke="{BORDER}" stroke-width="2"/>')
    add(f'<path d="M{cx - 6} {merge} L{cx + 6} {merge} L{cx} {merge + 10}Z" fill="{BORDER}"/>')

    windows = [(0.40, 0.52), (0.58, 0.70), (0.76, 0.88)]
    for i, (t, st) in enumerate(zip(stops, stages)):
        c = HUE[st["color"]]
        add(f'<rect x="{PAD}" y="{t}" width="{w - 2 * PAD}" height="{sh}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>')
        add(f'<rect x="{PAD}" y="{t}" width="{w - 2 * PAD}" height="{sh}" rx="10" fill="none" stroke="{c}" '
            f'stroke-width="1.5" opacity="0">{_pulse(*windows[i], 0, 1, dur)}</rect>')
        add(f'<text x="{cx}" y="{t + 25}" font-size="15" font-weight="600" fill="{c}" '
            f'text-anchor="middle">{escape(st["name"])}</text>')
        add(f'<text class="m" x="{cx}" y="{t + 45}" font-size="12" fill="{MUTED}" '
            f'text-anchor="middle">{escape(st["sub"])}</text>')
        if i < len(stages) - 1:
            my = t + sh + sgap / 2
            add(f'<path d="M{cx - 5} {my - 4} L{cx + 5} {my - 4} L{cx} {my + 4}Z" fill="{BORDER}"/>')

    keys = [(0.00, merge), (0.34, merge), (0.40, stops[0]), (0.52, stops[0] + sh),
            (0.58, stops[1]), (0.70, stops[1] + sh), (0.76, stops[2]), (0.88, stops[2] + sh),
            (1.00, stops[2] + sh)]
    anim = (f'<animate attributeName="cy" values="{";".join(str(v) for _, v in keys)}" '
            f'keyTimes="{";".join(f"{k:.4f}" for k, _ in keys)}" dur="{dur}s" '
            f'repeatCount="indefinite" calcMode="linear"/>')
    add(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" '
        f'keyTimes="0;0.33;0.36;0.88;0.92;1" dur="{dur}s" repeatCount="indefinite"/>'
        f'{_dot(cx, merge, CYAN, 5, anim)}</g>')

    for i, line in enumerate(notes):
        add(f'<text class="m" x="{cx}" y="{note_y + 18 * i}" font-size="10" fill="{MUTED}" '
            f'text-anchor="middle">{escape(line)}</text>')
    add('</svg>')
    return "\n".join(p)


def strip_mobile(d, tagline):
    """Four numbers as a 2 x 2 grid instead of one wide row."""
    w = MW
    cells = d["cells"]
    foot = _lines(d["hardware"])
    rows = [(86, 110), (164, 188)]
    h = 196 + 6 + 18 * len(foot) + 14
    half = w / 2

    p = _open(w, h, "Measured: " + ", ".join(f'{c["value"]} {c["label"]}' for c in cells) + ".")
    add = p.append
    add(f'<circle class="live" cx="{PAD + 6}" cy="28" r="3.5" fill="{GREEN}"/>')
    add(f'<text class="m lbl" x="{PAD + 18}" y="32" font-size="10" fill="{MUTED}">{escape(tagline)}</text>')
    add(f'<text class="m" x="{w - PAD}" y="32" font-size="10" fill="{MUTED}" text-anchor="end">'
        f'measured {escape(d["generated"])}</text>')
    add(f'<line x1="{half}" y1="52" x2="{half}" y2="196" stroke="{BORDER}"/>')
    add(f'<line x1="{PAD}" y1="124" x2="{w - PAD}" y2="124" stroke="{BORDER}"/>')
    for i, c in enumerate(cells):
        cx = half / 2 + (i % 2) * half
        vy, ly = rows[i // 2]
        add(f'<text class="m" x="{cx}" y="{vy}" font-size="31" font-weight="700" fill="{HUE[c["color"]]}" '
            f'text-anchor="middle">{escape(c["value"])}</text>')
        add(f'<text x="{cx}" y="{ly}" font-size="12" fill="{MUTED}" text-anchor="middle">'
            f'{escape(c["label"])}</text>')
    for i, line in enumerate(foot):
        add(f'<text class="m" x="{half}" y="{218 + 18 * i}" font-size="10" fill="{MUTED}" '
            f'text-anchor="middle">{escape(line)}</text>')
    add('</svg>')
    return "\n".join(p)


BUILD = (("cascade.svg", cascade),
         ("bench.svg", lambda: strip(data)),
         ("retrieval.svg", pipeline),
         ("ragbench.svg", lambda: strip(rag, "measured, not asserted")),
         ("cascade-sm.svg", cascade_mobile),
         ("bench-sm.svg", lambda: strip_mobile(data, "measured, not guessed")),
         ("retrieval-sm.svg", pipeline_mobile),
         ("ragbench-sm.svg", lambda: strip_mobile(rag, "measured, not asserted")))

for name, fn in BUILD:
    svg = fn()
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"wrote {name}  ({len(svg)} bytes)")

wide = "".join(f'<img src="{n}" width="828"><br><br>' for n, _ in BUILD if "-sm" not in n)
narrow = "".join(f'<img src="{n}" width="343"><br><br>' for n, _ in BUILD if "-sm" in n)
(OUT / "preview.html").write_text(
    '<!doctype html><meta charset="utf-8"><title>panels</title>'
    f'<body style="margin:0;background:{BG};padding:24px;font-family:{SANS};display:flex;gap:40px;'
    'align-items:flex-start">'
    f'<div style="width:828px">{wide}</div><div style="width:343px">{narrow}</div></body>',
    encoding="utf-8")
print("wrote preview.html  — desktop and phone side by side")
