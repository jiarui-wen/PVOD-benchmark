from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
import os; os.chdir(REPO)
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Ellipse, Polygon, Wedge
from matplotlib.lines import Line2D

plt.rcParams.update({'font.family': 'Liberation Sans', 'pdf.fonttype': 42})
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.bf': 'Liberation Sans:bold'})
INK, INK2, LINE = '#111111', '#2e2e2e', '#a8a8a8'
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN = '#2f6fb3', '#4b5bab', '#1d8a8a', '#6b7a90', '#3f8fb8', '#1f6f8b'
T = {BLUE: '#e6eff8', ORANGE: '#e9ebf6', AQUA: '#e0f1f0', YELLOW: '#eef0f4', MAGENTA: '#e3f0f7', GREEN: '#e1edf2'}
NAVY = '#1f3a5f'
TL = {NAVY: '#dbe2ec', BLUE: '#dce8f5', MAGENTA: '#dcecf5', AQUA: '#d8eeec', ORANGE: '#e2e5f4'}
W, H = 12.0, 7.98
S = 1.55
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

def rbox(x, y, w, h, fc='white', ec=LINE, lw=0.8, ls='-', r=0.08, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))

def txt(x, y, s, fs=7.5, c=INK, w='normal', ha='center', va='center', z=5, ls=1.25, fam=None):
    kw = {'fontfamily': fam} if fam else {}
    ax.text(x, y, s, fontsize=fs * S, color=c, fontweight=w, ha=ha, va=va, zorder=z, linespacing=ls, **kw)

def panel(x, y, w, h, num, title, color):
    rbox(x, y, w, h, fc='white', ec='#9e9e9e', lw=0.9, ls=(0, (4, 3)), r=0.12)
    ax.add_patch(Rectangle((x + 0.15, y + h - 0.39), 0.05, 0.26, fc=color, ec='none', zorder=4))
    txt(x + 0.28, y + h - 0.26, title, fs=7.4, w='bold', ha='left', c=INK, fam='Inter')

def card(x, y, w, h, title, body='', color=BLUE, fs=7, tfs=7.4):
    rbox(x, y, w, h, fc=T[color], ec=color, lw=0.8, r=0.06, z=2)
    if body:
        txt(x + w / 2, y + h - 0.17, title, fs=tfs, w='bold')
        txt(x + w / 2, y + (h - 0.3) / 2, body, fs=fs, c=INK2)
    else:
        txt(x + w / 2, y + h / 2, title, fs=tfs, w='bold')

def chevron(x, y, direction='right', color=YELLOW, s=0.13):
    span = s + 0.11
    if direction == 'right': bx, by, bw, bh = x - 0.03, y - s - 0.03, span + 0.06, 2 * s + 0.06
    elif direction == 'left': bx, by, bw, bh = x - span - 0.03, y - s - 0.03, span + 0.06, 2 * s + 0.06
    else: bx, by, bw, bh = x - s - 0.03, y - span - 0.03, 2 * s + 0.06, span + 0.06
    ax.add_patch(Rectangle((bx, by), bw, bh, fc='white', ec='none', zorder=5.5))
    for k in range(2):
        if direction == 'right':
            dx = k * 0.11; pts = [(x + dx, y + s), (x + dx + s, y), (x + dx, y - s)]
        elif direction == 'left':
            dx = -k * 0.11; pts = [(x + dx, y + s), (x + dx - s, y), (x + dx, y - s)]
        else:  # down
            dy = -k * 0.11; pts = [(x - s, y + dy), (x, y + dy - s), (x + s, y + dy)]
        ax.add_line(Line2D([p[0] for p in pts], [p[1] for p in pts], color=color, lw=2.2, solid_capstyle='round', zorder=6))

# ---------------- simple drawn icons ----------------
def icon_db(cx, cy, c=BLUE, s=0.18):
    ax.add_patch(Rectangle((cx - s, cy - s), 2 * s, 2 * s * 0.9, fc=T[c], ec=c, lw=1, zorder=5))
    for yy in [cy - s, cy - s * 0.1, cy + s * 0.8]:
        ax.add_patch(Ellipse((cx, yy), 2 * s, s * 0.6, fc=T[c], ec=c, lw=1, zorder=6))
def icon_sun(cx, cy, c=MAGENTA, s=0.1):
    ax.add_patch(Circle((cx, cy), s, fc=c, ec='none', zorder=6))
    for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
        ax.add_line(Line2D([cx + 1.5 * s * np.cos(a), cx + 2.2 * s * np.cos(a)], [cy + 1.5 * s * np.sin(a), cy + 2.2 * s * np.sin(a)], color=c, lw=1.2, zorder=6))
def icon_panel(cx, cy, c=BLUE, s=0.2):
    ax.add_patch(Polygon([(cx - s, cy - s * 0.5), (cx + s * 0.7, cy - s * 0.5), (cx + s, cy + s * 0.4), (cx - s * 0.7, cy + s * 0.4)], fc=c, ec='white', lw=0.8, zorder=6))
    for f in [0.33, 0.66]:
        ax.add_line(Line2D([cx - s + f * 0.3 * s * 2 + (f * 1.4 - 0.47) * s, cx - s * 0.7 + f * 1.7 * s], [cy - s * 0.5, cy + s * 0.4], color='white', lw=0.6, zorder=7))
    ax.add_line(Line2D([cx - s, cx + s], [cy - 0.05 * s, cy - 0.05 * s], color='white', lw=0.6, zorder=7))
def icon_cloud(cx, cy, c=INK2, s=0.11):
    for dx, dy, r in [(-s, 0, s), (0, s * 0.5, s * 1.2), (s, 0, s)]:
        ax.add_patch(Circle((cx + dx, cy + dy), r, fc='#eeeeee', ec=c, lw=0.8, zorder=6))
    ax.add_patch(Rectangle((cx - s, cy - s), 2 * s, s, fc='#eeeeee', ec='none', zorder=7))
    ax.add_line(Line2D([cx - 2 * s, cx + 2 * s], [cy - s, cy - s], color=c, lw=0.8, zorder=7))
def icon_funnel(cx, cy, c=AQUA, s=0.18):
    ax.add_patch(Polygon([(cx - s, cy + s), (cx + s, cy + s), (cx + s * 0.2, cy - s * 0.1), (cx + s * 0.2, cy - s), (cx - s * 0.2, cy - s * 0.7), (cx - s * 0.2, cy - s * 0.1)], fc=T[c], ec=c, lw=1, zorder=6))
def icon_calendar(cx, cy, c=MAGENTA, s=0.18):
    ax.add_patch(Rectangle((cx - s, cy - s), 2 * s, 1.8 * s, fc='white', ec=c, lw=1, zorder=6))
    ax.add_patch(Rectangle((cx - s, cy + 0.5 * s), 2 * s, 0.3 * s, fc=c, ec=c, lw=1, zorder=6))
    for i in range(3):
        for j in range(2):
            ax.add_patch(Rectangle((cx - 0.75 * s + i * 0.55 * s, cy - 0.75 * s + j * 0.6 * s), 0.35 * s, 0.35 * s, fc=T[c], ec='none', zorder=7))
def icon_clock(cx, cy, c=YELLOW, s=0.17):
    ax.add_patch(Circle((cx, cy), s, fc='white', ec=c, lw=1.2, zorder=6))
    ax.add_line(Line2D([cx, cx], [cy, cy + 0.7 * s], color=INK, lw=1, zorder=7))
    ax.add_line(Line2D([cx, cx + 0.5 * s], [cy, cy], color=INK, lw=1, zorder=7))
def icon_net(cx, cy, c=BLUE, s=0.18):
    L = [[(-s, 0.6 * s), (-s, -0.6 * s)], [(0, s), (0, 0), (0, -s)], [(s, 0)]]
    for a, b in zip(L[:-1], L[1:]):
        for p in a:
            for q in b:
                ax.add_line(Line2D([cx + p[0], cx + q[0]], [cy + p[1], cy + q[1]], color=c, lw=0.6, zorder=6))
    for layer in L:
        for p in layer:
            ax.add_patch(Circle((cx + p[0], cy + p[1]), 0.05, fc='white', ec=c, lw=1, zorder=7))
def icon_bell(cx, cy, c=ORANGE, s=0.2):
    xx = np.linspace(-1, 1, 60); yy = np.exp(-xx ** 2 * 5)
    ax.add_patch(Polygon(list(zip(cx + xx * s, cy - 0.6 * s + yy * 1.2 * s)) + [(cx + s, cy - 0.6 * s), (cx - s, cy - 0.6 * s)], fc=T[c], ec=c, lw=1, zorder=6))
    ax.add_line(Line2D([cx - 0.55 * s, cx - 0.55 * s], [cy - 0.6 * s, cy + 0.5 * s], color=c, lw=0.8, ls=':', zorder=7))
    ax.add_line(Line2D([cx + 0.55 * s, cx + 0.55 * s], [cy - 0.6 * s, cy + 0.5 * s], color=c, lw=0.8, ls=':', zorder=7))
def icon_gauge(cx, cy, c=MAGENTA, s=0.2):
    ax.add_patch(Wedge((cx, cy - 0.4 * s), s, 0, 180, fc=T[c], ec=c, lw=1, zorder=6))
    ax.add_line(Line2D([cx, cx + 0.6 * s * np.cos(0.9)], [cy - 0.4 * s, cy - 0.4 * s + 0.6 * s * np.sin(0.9)], color=INK, lw=1.2, zorder=7))
def icon_bars(cx, cy, c=GREEN, s=0.2):
    for i, hh in enumerate([0.5, 0.9, 0.7, 1.3]):
        ax.add_patch(Rectangle((cx - s + i * 0.5 * s, cy - 0.7 * s), 0.35 * s, hh * s, fc=c, ec='none', zorder=6))
    ax.add_line(Line2D([cx - 1.1 * s, cx + 1.1 * s], [cy - 0.7 * s, cy - 0.7 * s], color=INK, lw=0.8, zorder=7))
def icon_mag(cx, cy, c=GREEN, s=0.13):
    ax.add_patch(Circle((cx - 0.2 * s, cy + 0.2 * s), s, fc='white', ec=c, lw=1.4, zorder=6))
    ax.add_line(Line2D([cx + 0.5 * s, cx + 1.3 * s], [cy - 0.5 * s, cy - 1.3 * s], color=c, lw=2, zorder=6))

# ================= ROW 1 =================
y1, h1 = 5.18, 2.75
# 1 Data
panel(0.15, y1, 3.35, h1, 1, 'DATA', BLUE)
icon_sun(0.62, y1 + 1.93); icon_panel(0.62, y1 + 1.62)
txt(0.95, y1 + 1.85, 'PVOD\n10 stations\n15-min data', fs=6.6, ha='left')
cards = [('7 NWP', 'irradiance,\ntemp., RH,\nwind, pres.', BLUE),
         ('4 local', 'temp.,\npressure,\nwind', AQUA),
         ('Power', 'observed\noutput', ORANGE)]
for i, (tt, bb, cc) in enumerate(cards):
    card(0.27 + i * 1.02, y1 + 0.33, 0.96, 1.05, tt, bb, cc, fs=5.6, tfs=6.4)
txt(1.77, y1 + 0.16, 'local irradiance excluded', fs=6.0, c=INK2)
icon_db(2.95, y1 + 1.8)
chevron(3.42, y1 + h1 / 2, 'right')
# 2 Cleaning & windows
panel(3.68, y1, 3.62, h1, 2, 'CLEANING & WINDOWS', AQUA)
steps = ['Invalid times removed', 'Duplicates removed', 'Negatives invalid', 'No gap filling']
for i, s_ in enumerate(steps):
    yy = y1 + 2.05 - i * 0.36
    rbox(3.92, yy - 0.15, 1.95, 0.3, fc=T[AQUA], ec=AQUA, lw=0.7, r=0.05, z=2)
    txt(4.02, yy, s_, fs=6.1, ha='left')
    pass
icon_funnel(6.95, y1 + 2.35)
rbox(5.98, y1 + 0.2, 1.2, 1.8, fc='white', ec=LINE, lw=0.7, r=0.05, z=2)
txt(6.58, y1 + 1.75, 'Window', fs=6.6, w='bold')
for k in range(8):
    ax.add_patch(Rectangle((6.06 + k * 0.105, y1 + 1.2), 0.085, 0.18, fc=T[BLUE], ec=BLUE, lw=0.4, zorder=4))
ax.add_patch(Rectangle((6.06 + 8 * 0.105 + 0.06, y1 + 1.2), 0.085, 0.18, fc=ORANGE, ec=ORANGE, lw=0.4, zorder=4))
txt(6.58, y1 + 0.7, '96 past\nsteps →\ntarget', fs=6.0, c=INK2)
rbox(3.92, y1 + 0.2, 1.95, 0.5, fc='white', ec=LINE, lw=0.7, r=0.05, z=2)
txt(4.9, y1 + 0.45, 'rebuild verified\nagainst original set', fs=5.9, c=INK2)
chevron(7.32, y1 + h1 / 2, 'right')
# 3 Protocol
panel(7.57, y1, 4.28, h1, 3, 'LEAKAGE-FREE PROTOCOL', MAGENTA)
icon_calendar(11.5, y1 + 2.4)
segs = [('Train', 0.3, NAVY, '<1\nApr'), ('Val', 0.14, BLUE, '1–14\nApr'), ('Fit', 0.15, MAGENTA, '15–30\nApr'),
        ('Calib', 0.16, AQUA, '1–14\nMay'), ('Test', 0.25, ORANGE, '≥15\nMay')]
xs, tw = 7.85, 3.8
for n, f, c, d in segs:
    w_ = tw * f
    ax.add_patch(Rectangle((xs, y1 + 1.5), w_ - 0.05, 0.38, fc=TL[c], ec=c, lw=0.9, zorder=3))
    txt(xs + w_ / 2, y1 + 1.69, n, fs=6.2, c=INK, w='bold')
    txt(xs + w_ / 2, y1 + 1.29, d, fs=5.4, c=INK2, ls=1.05)
    xs += w_
txt(7.85, y1 + 2.08, 'Shared boundaries, all stations', fs=6.4, ha='left')
card(7.85, y1 + 0.2, 1.85, 0.9, 'Pooled fitting', 'target + 4\nneighbours', BLUE, fs=6.0, tfs=6.4)
card(9.8, y1 + 0.2, 1.85, 0.9, 'Target only', 'calibration\nand test', ORANGE, fs=6.0, tfs=6.4)
chevron(10.2, y1 - 0.02, 'down')

# ================= ROW 2 =================
y2, h2 = 2.15, 2.8
# 4 Tasks (right)
panel(8.55, y2, 3.3, h2, 4, 'FORECAST TASKS', YELLOW)
icon_clock(11.5, y2 + h2 - 0.25)
for i, (lab, sub) in enumerate([('15 min', 'h = 1'), ('1 h', 'h = 4'), ('4 h', 'h = 16')]):
    rbox(8.72 + i * 1.02, y2 + 1.7, 0.92, 0.6, fc=T[YELLOW], ec=YELLOW, lw=0.8, r=0.05, z=2)
    txt(9.18 + i * 1.02, y2 + 2.1, lab, fs=6.8, w='bold'); txt(9.18 + i * 1.02, y2 + 1.85, sub, fs=5.8, c=INK2)
rbox(8.72, y2 + 0.25, 2.96, 1.32, fc='white', ec=LINE, lw=0.7, r=0.05, z=2)
txt(8.82, y2 + 1.4, 'Input', fs=6.4, w='bold', ha='left')
# mini input schematic
px, py = 8.85, y2 + 0.55
ax.add_patch(Rectangle((px, py + 0.38), 1.6, 0.3, fc=T[BLUE], ec=BLUE, lw=0.5, zorder=3))
ax.add_patch(Rectangle((px, py + 0.2), 1.6, 0.16, fc=T[AQUA], ec=AQUA, lw=0.5, zorder=3))
ax.add_patch(Rectangle((px, py + 0.06), 1.6, 0.12, fc=T[ORANGE], ec=ORANGE, lw=0.5, zorder=3))
ax.add_patch(Rectangle((px + 1.62, py + 0.38), 0.45, 0.3, fc=T[BLUE], ec=BLUE, lw=0.5, zorder=3))
ax.add_patch(Rectangle((px + 1.62, py + 0.06), 0.45, 0.3, fc='white', ec=LINE, lw=0.5, hatch='////', zorder=3))
ax.add_patch(Circle((px + 2.3, py + 0.12), 0.06, fc=ORANGE, ec='none', zorder=4))
txt(px + 0.8, py - 0.15, 'past 96', fs=5.8, c=INK2); txt(px + 1.85, py - 0.15, 'future h', fs=5.8, c=BLUE)
txt(px + 2.45, py + 0.32, 'target', fs=5.8, c=ORANGE)
txt(px + 1.85, py + 0.84, 'NWP', fs=5.8, c=BLUE)
chevron(8.53, y2 + h2 / 2, 'left', s=0.1)
# 5 Models (middle)
panel(3.72, y2, 4.68, h2, 5, 'FORECASTING MODELS', BLUE)
icon_net(7.85, y2 + h2 - 0.27)
txt(3.92, y2 + 2.18, 'Point', fs=6.6, w='bold', ha='left', c=BLUE)
pts = [('Persistence', ''), ('Smart persist.', 'clear-sky index'), ('LightGBM', 'tabular'),
       ('GRU', '2 layers'), ('E1', 'TCN–BiGRU–Att.'), ('Ablations', 'power / weather')]
for i, (a, b) in enumerate(pts):
    col, row = i % 2, i // 2
    x0, y0 = 3.92 + col * 1.47, y2 + 1.5 - row * 0.56
    rbox(x0, y0, 1.4, 0.5, fc=T[BLUE], ec=BLUE, lw=0.7, r=0.05, z=2)
    txt(x0 + 0.7, y0 + (0.33 if b else 0.25), a, fs=6.2, w='bold');
    if b: txt(x0 + 0.7, y0 + 0.13, b, fs=5.5, c=INK2)
txt(6.92, y2 + 2.18, 'Probabilistic', fs=6.6, w='bold', ha='left', c=ORANGE)
pr = [('NGBoost (E2)', 'Gaussian'), ('LightGBM-QR', '10 quantiles'), ('Gauss. pers.', 'reference')]
for i, (a, b) in enumerate(pr):
    y0 = y2 + 1.5 - i * 0.56
    rbox(6.92, y0, 1.25, 0.5, fc=T[ORANGE], ec=ORANGE, lw=0.7, r=0.05, z=2)
    if b:
        txt(7.545, y0 + 0.33, a, fs=6.0, w='bold'); txt(7.545, y0 + 0.13, b, fs=5.5, c=INK2)
    else:
        txt(7.545, y0 + 0.215, a, fs=6.4, w='bold', ls=1.0)
txt(3.92, y2 + 0.15, 'Same settings at all horizons', fs=5.8, c=INK2, ha='left')
chevron(3.74, y2 + h2 / 2, 'left', s=0.1)
# 6 Calibration (left)
panel(0.15, y2, 3.45, h2, 6, 'CALIBRATION', MAGENTA)
icon_gauge(3.2, y2 + h2 - 0.27)
card(0.3, y2 + 1.35, 1.5, 0.9, 'Gaussian scale', 'σ → α̂σ\nE2-G | E2-S', MAGENTA, fs=5.9, tfs=6.3)
card(1.9, y2 + 1.35, 1.5, 0.9, 'Conformal QR', 'widen by Q̂\nCQR | CQR-S', MAGENTA, fs=5.9, tfs=6.3)
txt(0.3, y2 + 1.16, 'Global vs. solar groups', fs=6.0, ha='left')
for i, (lab, c, tc) in enumerate([('night\nh ≤ 0°', '#d3dbe6', INK), ('twilight\n0–10°', '#e2e9f2', INK), ('day\nh > 10°', '#f1f7fc', INK)]):
    ax.add_patch(Rectangle((0.3 + i * 1.04, y2 + 0.45), 1.0, 0.52, fc=c, ec='#7f93ad', lw=0.8, zorder=3))
    txt(0.3 + i * 1.04 + 0.5, y2 + 0.71, lab, fs=5.6, c=tc, ls=1.0)
txt(1.85, y2 + 0.2, 'fit on calibration stage', fs=5.8, c=INK2)
chevron(1.85, y2 - 0.02, 'down')

# ================= ROW 3 =================
y3, h3 = 0.12, 1.8
panel(0.15, y3, 11.7, h3, 7, 'EVALUATION ON TEST STAGE', GREEN)
ev = [(icon_bars, 'Point', 'nMAE, nRMSE'),
      (icon_bell, 'Probabilistic', 'CRPS$_q$, PICP,\nMPIW'),
      (icon_clock, 'Horizons', '15 min, 1 h, 4 h\nday / night'),
      (icon_net, 'Ablation', 'input\ncontribution'),
      (icon_gauge, 'Statistics', 'Wilcoxon\n+ Holm'),
      (icon_mag, 'Data quality', 'audit +\nsensitivity')]
cw = 1.83
for i, (ic, a, b) in enumerate(ev):
    x0 = 0.32 + i * (cw + 0.09)
    rbox(x0, y3 + 0.14, cw, 1.21, fc=T[GREEN], ec=GREEN, lw=0.8, r=0.06, z=2)
    ic(x0 + cw / 2, y3 + 1.1, c=[GREEN, ORANGE, YELLOW, BLUE, MAGENTA, GREEN][i]) if ic not in (icon_clock,) else ic(x0 + cw / 2, y3 + 1.1)
    txt(x0 + cw / 2, y3 + 0.72, a, fs=6.8, w='bold')
    txt(x0 + cw / 2, y3 + 0.4, b, fs=6.0, c=INK2)

fig.savefig('figures/Fig1_framework.pdf', bbox_inches='tight')
fig.savefig('figures/Fig1_framework.png', dpi=220, bbox_inches='tight')
print('ok')
# Inter is an OpenType-CFF font; rewrite the PDF with cairo so it is embedded as a valid Type 1C font.
import subprocess, os
subprocess.run(['pdftocairo', '-pdf', 'figures/Fig1_framework.pdf', 'figures/_tmp.pdf'], check=True, stderr=subprocess.DEVNULL)
os.replace('figures/_tmp.pdf', 'figures/Fig1_framework.pdf')
