from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
import os; os.chdir(REPO)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 8, 'pdf.fonttype': 42})
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.bf': 'Liberation Sans:bold'})
INK = '#191919'; INK2 = '#666666'; LINE = '#9a9a9a'
STAGE = {'Training': '#257de0', 'Validation': '#00b894', 'Distribution\nfitting': '#f2a600',
         'Calibration': '#ee7fac', 'Test': '#f47230'}
TINT = {'Training': '#dceafb', 'Validation': '#d4f3ec', 'Distribution\nfitting': '#fdeecb',
        'Calibration': '#fbe2ec', 'Test': '#fde3d6'}

def box(ax, x, y, w, h, text=None, fc='white', ec=LINE, lw=0.8, fs=8, weight='normal', color=INK, r=0.012, align='center'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw))
    if text:
        tx = x + w / 2 if align == 'center' else x + 0.012
        ax.text(tx, y + h / 2, text, ha=align, va='center', fontsize=fs, fontweight=weight, color=color, linespacing=1.3)

def arrow(ax, x1, y1, x2, y2, color=LINE, lw=1.0, style='-|>', ms=8):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                                 shrinkA=0, shrinkB=0))

def tag(ax, x, y, stage, label, w=None):
    w = w or (0.012 + 0.0058 * len(label))
    ax.add_patch(FancyBboxPatch((x, y), w, 0.03, boxstyle='round,pad=0,rounding_size=0.008',
                                fc=TINT[stage], ec=STAGE[stage], lw=0.7))
    ax.text(x + w / 2, y + 0.015, label, ha='center', va='center', fontsize=6.6, color=INK)
    return w

# =====================================================================
# Figure 2: input construction
# =====================================================================
C_NWP, C_LOC, C_PWR, C_FLAG = '#9dc8f7', '#a8e6d6', '#f9b98f', '#d9d9d9'
E_NWP, E_LOC, E_PWR = '#257de0', '#00a888', '#e76624'
groups = [('7 NWP channels', C_NWP, E_NWP, 7), ('4 local met. channels', C_LOC, E_LOC, 4), ('Historical power', C_PWR, E_PWR, 1),
          ('Future-position flag', C_FLAG, '#9a9a9a', 1)]

def draw_input(ax, title, future):
    ax.set_xlim(-30, 104); ax.set_ylim(-1.2, 19); ax.axis('off')
    ax.text(-30, 18.3, title, fontsize=9, fontweight='bold', color=INK, va='center')
    P0, P1 = 0, 60            # past block (96 steps, compressed)
    F1 = 78 if future else P1  # future block end
    heights = {'7 NWP channels': 4.0, '4 local met. channels': 2.6, 'Historical power': 1.3, 'Future-position flag': 1.3}
    y = 13.8
    for name, fc, ec, n in groups:
        if name.startswith('Future') and not future:
            continue
        hg = heights[name]
        if name.startswith('Future'):
            ax.add_patch(Rectangle((P0, y - hg), P1 - P0, hg, fc='white', ec=ec, lw=0.7))
            ax.text((P0 + P1) / 2, y - hg / 2, '0', ha='center', va='center', fontsize=7, color=INK2)
            ax.add_patch(Rectangle((P1, y - hg), F1 - P1, hg, fc=C_FLAG, ec=ec, lw=0.7))
            ax.text((P1 + F1) / 2, y - hg / 2, '1', ha='center', va='center', fontsize=7, color=INK)
        else:
            ax.add_patch(Rectangle((P0, y - hg), P1 - P0, hg, fc=fc, ec=ec, lw=0.7))
            if future:
                if name.startswith('7 NWP'):
                    ax.add_patch(Rectangle((P1, y - hg), F1 - P1, hg, fc=fc, ec=ec, lw=0.7))
                else:
                    ax.add_patch(Rectangle((P1, y - hg), F1 - P1, hg, fc='white', ec=ec, lw=0.7, hatch='////'))
        ax.text(-1.5, y - hg / 2, name, ha='right', va='center', fontsize=7.2, color=INK)
        y -= hg + 0.4
    ay = y - 0.6
    ax.plot([P0, F1 + (6 if not future else 3)], [ay, ay], color=INK2, lw=0.8)
    for xt, lab in [(P0, r'$t_0-95$'), (P1, r'$t_0$')]:
        ax.plot([xt, xt], [ay - 0.3, ay + 0.3], color=INK2, lw=0.8)
        ax.text(xt, ay - 0.7, lab, ha='center', va='top', fontsize=7.2, color=INK)
    tx = F1 if future else P1 + 4
    ax.plot([tx], [ay], marker='*', ms=9, color=E_PWR, zorder=5)
    ax.text(tx + 2.5, ay, (r'target $P_t$, $t=t_0+h$' if future else r'target $P_t$, $t=t_0+1$'),
            ha='left', va='center', fontsize=7.2, color=E_PWR)
    ax.annotate('', xy=(P0, 15.0), xytext=(P1, 15.0), arrowprops=dict(arrowstyle='<->', color=INK2, lw=0.7))
    ax.text((P0 + P1) / 2, 15.5, 'past window: 96 steps (24 h)', ha='center', va='bottom', fontsize=7, color=INK)
    if future:
        ax.annotate('', xy=(P1, 15.0), xytext=(F1, 15.0), arrowprops=dict(arrowstyle='<->', color=E_NWP, lw=0.7))
        ax.text((P1 + F1) / 2, 15.5, '$h$ future steps', ha='center', va='bottom', fontsize=7, color=E_NWP)

fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.0), gridspec_kw=dict(wspace=0.08))
draw_input(axes[0], '(a) 15-min task: 96 × 12 input (past only)', future=False)
draw_input(axes[1], '(b) 1-h and 4-h tasks: (96 + h) × 13 input', future=True)
axes[0].text(-30, -0.4, 'Model variants: full (12 channels) | power only (1) | weather only (11)', fontsize=6.8, va='center', color=INK2)
axes[1].add_patch(Rectangle((-30, -0.9), 3, 1.0, fc='white', ec='#9a9a9a', hatch='////', lw=0.7))
axes[1].text(-26, -0.4, 'not observed at $t_0$; set to 0 after standardization.   h = 4 (1 h) or 16 (4 h)', fontsize=6.8, va='center', color=INK2)
fig.savefig('figures/Fig2_input_construction.pdf', bbox_inches='tight')
fig.savefig('figures/Fig2_input_construction.png', dpi=220, bbox_inches='tight')
plt.close(fig)
print('done')
