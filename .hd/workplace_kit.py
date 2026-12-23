# Workplace's shared parts: the office's colours, a monitor, a mug, a plant, a phone, a lamp's shade, bars of a chart.
from breakingbad_kit import *

NAVY, NAVYL, SKY, ACC = '#26395a', '#3d5a86', '#9dbbd8', '#2f6db5'
TOP, EDGE, GREY, GREYD, ALU = '#eceae4', '#c9c4b8', '#b9c0c8', '#7f8994', '#cfd5da'
INK, FELT, WAL, WALD = '#23272e', '#5d7393', '#6b4a34', '#4a3224'
LEAF_, LEAFD, POT, CHARC = '#4f8a55', '#356640', '#e8e6e0', '#3a414c'
SCRW, WARM, KRAFT, BRASS = '#cfe6ff', '#ffe9c4', '#cbb594', '#b8975a'

def b_(far, b): return 0 if far else b
def monitor(u, v, z, w, h, k=0, far=False):  # a thin screen on a flat foot, its face at v + 1.9
    box('smooth', u-3.4, u+3.4, v-2, v+2, z, z+.5, ALU, b_(far, .2)); box('smooth', u-.8, u+.8, v-1.2, v-.3, z+.5, z+6, ALU, 0)
    box('smooth', u-w/2, u+w/2, v-.4, v+1.3, z+3, z+3+h, INK, b_(far, .4), jit=0); screen(u-w/2+.8, u+w/2-.8, z+3.8, z+2.2+h, v+1.9, k, SCRW, .6, INK)
def mug(u, v, z, col='#ffffff', far=False):
    lathe('smooth', [(1.2, 0), (1.35, .3), (1.35, 3), (1.1, 3), (1.05, 2.5)], 6 if far else 12, (u, v, z), col, jit=0)
    if not far: cyl('smooth', (u, v, z+2.45), 1.05, .2, 10, 0, '#3a2116'); tube('smooth', [(u+1.2, v, z+2.5), (u+2.3, v, z+2.2), (u+2.2, v, z+1), (u+1.2, v, z+.7)], .22, 5, col, 3)
def mouse(u, v, z): sdf('smooth', lambda X: smax(ell(X, (u, -v, z+.1), (1, 1.6, 1)), z-X[2], .1), (u-1.4, -v-2, z-.2), (u+1.4, -v+2, z+1.5), .2, INK, ratio=.3)
def phone(u, v, z, far=False):  # a desk phone, its handset on the left
    with at(tr(u, v, z), rot('x', .16)):
        box('smooth', -3.4, 3.4, -2.8, 2.8, .2, 1.3, INK, b_(far, .3), jit=0); box('smooth', -3.1, -1.4, -2.8, 2.8, 1.2, 2.3, '#30353d', b_(far, .5), jit=0)
        if not far:
            lit(-.7, 2.8, -2.2, -.7, 1.3, 1.45, SCRW, .3)
            for i in range(9): bx(-.6+(i % 3)*1.2, .2+(i % 3)*1.2, -.1+(i//3)*.9, .5+(i//3)*.9, 1.3, 1.55, GREY)
def leafy(u, v, z, r, h, n=16, far=False, seed=4):  # a bush of broad leaves from one foot
    R.seed(seed); n = max(6, n//2) if far else n
    for k in range(n):
        a = k*2.39996; q = math.sqrt((k+.6)/n); t = h*(1.02-.55*q)*R.uniform(.88, 1.06); x, y = math.cos(a), math.sin(a); w = r*R.uniform(.24, .32)
        A = np.array((u+x*r*.12, v+y*r*.12, z)); B = np.array((u+x*r*q*.75, v+y*r*q*.75, z+t*.62)); C = np.array((u+x*r*q*1.05, v+y*r*q*1.05, z+t*.98)); D = np.array((u+x*r*min(1, q*1.25+.12), v+y*r*min(1, q*1.25+.12), z+t*.86)); s = np.array((-y, x, 0))*w
        if not far: tube('leather', [tuple(A), tuple((A+B)/2+(0, 0, .4)), tuple(B)], .16, 4, LEAFD, 2)
        P = [B, C-s, D, C+s]; mid = (B+D)/2+np.array((0, 0, w*.35)); col = LEAF_ if k % 3 else LEAFD
        V = [(p[0], -p[1], p[2]) for p in (*P, mid)]; F = [(4, 0, 1), (4, 1, 2), (4, 2, 3), (4, 3, 0)]; F += [f[::-1] for f in F]
        add('leather', V, F, [(V[i][0]*TILE, V[i][1]*TILE) for f in F for i in f], col, .12)
def pot(u, v, z, r, h, col=POT, far=False):
    lathe('smooth', [(r*.72, 0), (r, h), (r*.86, h), (r*.84, h-.8), (.05, h-.8)], 8 if far else 18, (u, v, z), col, jit=.02)
def bars(u0, z0, hs, w, gap, v, cols):  # a bar chart proud of a south face
    for i, h in enumerate(hs): bx(u0+i*(w+gap), u0+i*(w+gap)+w, v-.1, v+.25, z0, z0+h, cols[i % len(cols)])
def frame(u0, u1, z0, z1, v, col=INK, face=PAPER, far=False, w=.8):  # a picture frame on the wall
    box('smooth', u0, u1, .3, v, z0, z1, col, b_(far, .25), jit=0); bx(u0+w, u1-w, v-.2, v+.15, z0+w, z1-w, face)
