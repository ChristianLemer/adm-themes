# Head Office's walls: tall windows with their blinds, the glass entrance, columns, framed charts, the clock, the board of the
# month, the letter box, a pendant lamp, a glass award.
from workplace_kit import *

def window(far=False):  # 36 wide; the pane is the app's, u 3..33, z 14..92
    ring('smooth', rect(1.4, 34.6, 11.6, 94.4), rect(3.4, 32.6, 14.4, 91.6), .5, 3, ALU)
    box('smooth', 17.3, 18.7, .95, 2.6, 14, 92, ALU, b_(far, .25)); box('smooth', 3, 33, .95, 2.4, 33, 34.2, ALU, b_(far, .2))
    box('smooth', .6, 35.4, .5, 6, 9.6, 11.8, TOP, b_(far, .4), jit=.01); box('smooth', 2, 34, 1.2, 4.6, 91.4, 95, '#f2f4f5', b_(far, .4), jit=.01)
    for k in range(3 if far else 9): bx(3.2, 32.8, 2.8, 4.2, 90.6-k*(3.6 if far else 1.3), 91-k*(3.6 if far else 1.3), '#e6eaed')  # the blind, drawn up
    if not far: tube('smooth', [(31.6, 4.2, 91), (31.6, 4.4, 60)], .14, 4, '#ffffff', smooth=False)
def gate(far=False):  # 64 x 60: a glass front, its opening u 16..48 under z 47
    for u0, u1 in ((3, 16), (48, 61)):
        ring('smooth', rect(u0, u1, 0, 48), rect(u0+1.4, u1-1.4, 1.8, 46.4), 1, 6, ALU); bx(u0+1.4, u1-1.4, 2.6, 3.4, 1.8, 46.4, '#a9c8da')
        for z in (22, 25): bx(u0+1.4, u1-1.4, 3.4, 3.65, z, z+1.4, '#eef4f8')
    box('smooth', 2, 62, .6, 9, 47.4, 50.4, ALU, b_(far, .4)); box('smooth', 3, 61, 1, 7.6, 50.4, 58.6, NAVY, b_(far, .5), jit=0)
    lit(19, 45, 7.6, 8.1, 53.4, 55.8, '#e8f3ff', .5); bx(16, 48, .5, 14, 0, .5, GREYD)
    box('smooth', 53, 56.4, 5.8, 7.4, 24, 30, INK, b_(far, .3), jit=0); lit(53.8, 55.6, 7.4, 7.6, 27.6, 28.8, GREEN, .55)  # the badge reader
def leaf(far=False):  # 16 x 47, hinged at u 0: a glass door
    ring('smooth', rect(0, 16, .4, 46.6), rect(1.3, 14.7, 3.4, 45.2), .5, 2.4, ALU); bx(1.3, 14.7, 1.1, 1.8, 3.4, 45.2, '#b4d0e0')
    for z in (22, 25): bx(1.3, 14.7, 1.8, 2, z, z+1.4, '#eef4f8')
    tube('smooth', [(12.8, 2.4, 16), (12.8, 4, 16), (12.8, 4, 32), (12.8, 2.4, 32)], .5, 5 if far else 8, GREYD, smooth=False)
def pilaster(far=False):  # 14 x 8 x 124: a white column, its steel skirting, a light up its middle
    for a, b in ((4.9, 12), (12, 36), (36, 88), (88, 112), (112, 118.7)): box('smooth', 1, 13, .2, 6, a, b, '#f0f2f4', 0, jit=0)  # cut, so the shade of its foot and head stays there
    box('smooth', .5, 13.5, .2, 6.8, 0, 5, GREYD, b_(far, .3)); box('smooth', .5, 13.5, .2, 6.8, 118.6, 123.6, ALU, b_(far, .4), jit=.01)
    with ext(e=.4): bx(6.2, 7.8, 5.9, 6.3, 60, 112, '#eaf4ff')
def censer(far=False):  # 10 x 10 x 20: a pendant lamp on its arm
    tube('smooth', [(5, .4, 18.8), (5, 5, 19.2), (5, 5.4, 12)], .4, 5 if far else 7, INK, n=2 if far else 4); box('smooth', 3.6, 6.4, .2, 1, 17, 19.8, INK, b_(far, .2))
    lathe('smooth', [(4.5, 6.6), (4.5, 7.6), (3.4, 10.6), (1, 12.2)], 10 if far else 20, (5, 5.4, 0), NAVY)
    with ext(e=.6): lathe('smooth', [(.2, 5.9), (3.2, 6.1), (4, 6.9), (3.8, 7.3)], 8 if far else 16, (5, 5.4, 0), '#fff4dc')
def hanging(far=False):  # 26 x 100: the quarter on three framed charts
    for k, (z0, z1) in enumerate(((68, 96), (37, 65), (6, 34))):
        frame(2, 24, z0, z1, 1.6, GREYD, PAPER, far); bx(4.4, 14 if k else 17, 1.6, 2, z1-4.8, z1-3.4, NAVY)
        if k == 0: bars(5, z0+4, (6, 9, 8, 13, 16), 2.4, 1, 1.75, (SKY, SKY, SKY, NAVYL, ACC))
        elif k == 1:
            P = [(5, 48), (9, 51), (13, 49.6), (17, 55), (21, 57.6)]
            for a, b in zip(P, P[1:]): tube('smooth', [(a[0], 2, a[1]), (b[0], 2, b[1])], .4, 5, ACC, smooth=False)
            bx(4.6, 21.4, 1.7, 1.95, 41, 41.6, GREY)
            if not far:
                for u, z in P: disc(u, 2.2, z, .9, .5, NAVY, 'smooth', 10, 0)
        else:
            for q, c in enumerate((NAVY, ACC, SKY)):  # a pie of three parts
                a0, a1 = [(0, 2.6), (2.6, 4.6), (4.6, 2*math.pi)][q]; n = 5 if far else 12
                prism('smooth', [(13, 18)]+[(13+7*math.cos(a0+(a1-a0)*i/n), 18+7*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)], 1.65, 2.1, 0, c, 0)
def hanging_b(far=False):  # a tall planting on its steel trellis
    box('smooth', 3, 23, .4, 8, 1.4, 10, NAVY, b_(far, .6), jit=.01)
    for u in (6, 13, 20): tube('smooth', [(u, 1.4, 10), (u, 1.4, 97)], .4, 4 if far else 6, GREYD, smooth=False)
    for z in range(20, 98, 19): tube('smooth', [(4, 1.6, z), (22, 1.6, z)], .35, 4 if far else 6, GREYD, smooth=False)
    R.seed(12); n = 34 if far else 120
    for k in range(n):
        t = (k+.5)/n; z = 10+t*84; w = 9.4*(1-.35*t); u = 13+R.uniform(-w, w); v = R.uniform(1.8, 5.6-t*2); s = R.uniform(1.6, 2.5)*(1.6 if far else 1); a = R.uniform(-1, 1)
        D = np.array((math.sin(a), .35, -math.cos(a)*.8)); D /= np.linalg.norm(D); S_ = np.cross(D, (0, 1, 0)); S_ /= np.linalg.norm(S_); C = np.array((u, v, z)); P = [C-D*s, C+S_*s*.6, C+D*s, C-S_*s*.6, C+(0, .7, 0)]
        V = [(p[0], -max(.7, p[1]), p[2]) for p in P]; F = [(4, 0, 1), (4, 1, 2), (4, 2, 3), (4, 3, 0)]; n_ = np.cross(np.subtract(V[0], V[4]), np.subtract(V[1], V[4])); F = F if n_[1] < 0 else [f[::-1] for f in F]
        add('leather', V, F, [(V[i][0]*TILE, V[i][2]*TILE) for f in F for i in f], (LEAF_, LEAFD, '#6aa56a')[k % 3], .1)
def clock(far=False):  # 36 x 3 x 36 behind the manager, clear of the chair: a big clock on its steel foot
  with at(tr(0, -1.7, 0)):
    box('smooth', 10, 30, -.2, 5, 0, 1.2, INK, 0 if far else .4, jit=0); box('smooth', 17.6, 22.4, .2, 2, 1, 7, GREYD, 0 if far else .3, jit=0)
    with at(tr(0, 0, 2.2)):
        n = 14 if far else 36; cyl('smooth', (20, 1.2, 18), 15, 1.8, n, .4, INK, 'v'); disc(20, 2.2, 18, 13.6, .5, '#fbfbf8', 'smooth', n, 0)
        for k in range(12):
            a = k*math.pi/6
            with at(tr(20, 2.45, 18), rot('y', a)): bx(-.35 if k % 3 else -.55, .35 if k % 3 else .55, 0, .3, 10 if k % 3 else 8.8, 12.6, INK)
        for a, l, w in ((-1.05, 7.4, .55), (1.05, 10.4, .4)):
            with at(tr(20, 2.7, 18), rot('y', a)): bx(-w, w, 0, .3, -1.6, l, INK)
        disc(20, 3, 18, 1, .4, ACC, 'smooth', 10, 0)
def banner(far=False):  # 24 x 30: a flip chart leaning on its easel: the front legs behind the board, along it, the third behind
    with at(tr(0, 2.4, 0), rot('x', -.11)):
        for u in (3, 20): tube('smooth', [(u+.5, .6, 28), (u-.4, .6, .3)], .5, 5 if far else 7, GREYD, smooth=False)
        box('smooth', 1.4, 22.6, 1.2, 2.2, 8, 29.6, ALU, b_(far, .3), jit=0); bx(2.4, 21.6, 2.2, 2.5, 8.8, 27.8, PAPER); box('smooth', 5, 19, 2, 3, 27.6, 29.2, GREYD, b_(far, .2)); bx(3, 21, 2.2, 3.2, 7.4, 8.2, ALU)
        bx(4.4, 13, 2.5, 2.7, 24.4, 25.6, NAVY); bars(5, 11, (4, 6.4, 5.4, 9.6), 2.6, 1.4, 2.6, (SKY, SKY, NAVYL, ACC))
    tube('smooth', [(12, 0, 26), (12, -1.4, .2)], .5, 5, GREYD, smooth=False)
def honours(far=False):  # 72 x 96: the board of the month; its title and four fields left plain, the app writes on them
    box('smooth', 1, 71, .3, 2.6, 3, 93, GREYD, b_(far, .8), jit=0); bx(3, 69, 2.6, 2.9, 5, 91, '#f4f6f8'); bx(6, 68, 2.9, 3.4, 77.6, 89, NAVY)
    n = 8 if far else 18
    for k in range(4):
        z1 = 96-(11.5+8.5*k)*2; z0 = z1-14.6; z = (z0+z1)/2; bx(18.4, 68, 2.9, 3.4, z0, z1, NAVY); cyl('smooth', (11, 3.2, z), 5.8, .9, n, .1, (ACC, NAVYL, BRASS, GREEN)[k], 'v')
        if k == 0: prism('smooth', [(7.8, z), (9.2, z+1.3), (10.4, z+.1), (13.4, z+3), (14.6, z+1.8), (10.4, z-2.6)], 3.6, 4.2, 0, '#ffffff', 0)  # shipped: a tick
        elif k == 1: bx(10.5, 11.5, 3.6, 4.2, z-.4, z+3.6, '#ffffff'); bx(10.5, 14, 3.6, 4.1, z-.7, z+.3, '#ffffff')  # the longest: a clock's hands
        elif k == 2: prism('smooth', [(11.8, z+4), (8.4, z-.6), (10.8, z-.6), (10.2, z-4), (13.6, z+.9), (11.2, z+.9)], 3.6, 4.2, 0, '#ffffff', 0)  # fast: a bolt
        else: bars(8.2, z-3, (2.6, 4.4, 6.2), 1.4, .7, 3.85, ('#ffffff',))  # the busiest
def mailbox(far=False):  # 20 x 19 x 32: a navy letter box on its foot
    box('smooth', 3, 17, 4, 15, 0, 1.6, GREYD, b_(far, .3)); box('smooth', 7, 13, 7, 12, 1.6, 9, GREYD, b_(far, .3)); box('smooth', 1.6, 18.4, 2.4, 16, 9, 31, NAVY, b_(far, 1.2), jit=0)
    box('smooth', 4, 16, 15.6, 16.8, 25, 28, ALU, b_(far, .3)); bx(5, 15, 16.8, 17, 26, 27, INK); bx(5, 15, 16, 16.4, 13, 21.4, PAPER)
    if far: return
    for k in range(3): bx(6, 14-(k % 2)*2, 16.4, 16.55, 14.6+k*2, 15.3+k*2, GREYD)
    cyl('smooth', (10, 16.2, 11), .8, .8, 10, .1, BRASS, 'v')
def seal(far=False):  # 1..11 x 3 x 20, its back on the desk's front, the top at z 11.5: a framed certificate hung there
    bx(1.4, 10.6, 0, 1, .8, 8.8, BRASS); bx(2, 10, 1, 1.15, 1.4, 8.2, '#fbfbf8'); bx(3.2, 8.8, 1.15, 1.25, 6.6, 7.4, INK)
    for k in range(2): bx(3, 9-k*2, 1.15, 1.25, 5.4-k, 5.7-k, '#9aa3ad')
    disc(7.8, 1.2, 3, 1, .3, '#b3262e', 'smooth', 6, 0)

T_ = {'WINDOW': (window, 700, 200), 'GATE': (gate, 900, 400), 'LEAF': (leaf, 300, 150), 'PILASTER': (pilaster, 300, 120), 'CENSER': (censer, 700, 300), 'HANGING': (hanging, 1100, 400), 'HANGING_B': (hanging_b, 1100, 420),
      'COG_MECH': (clock, 900, 660), 'BANNER': (banner, 700, 300), 'HONOURS': (honours, 1100, 600), 'MAILBOX': (mailbox, 900, 220), 'SEAL': (seal, 160, 160)}
PIECES = dict(T_)
FARS = {n: (lambda f: lambda: f(True))(T_[n][0]) for n in T_}
