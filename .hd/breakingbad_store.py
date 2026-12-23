# Breaking Bad's stores and clutter: reagent racks, binders, cartons, the blue drum, burners, the canteen, the mesas outside.
from breakingbad_kit import *

def rack(W, D, H, rows, far=False, back=False):
    for u in (.4, W-2): bx(u, u+1.6, .4, 2, 0, H, STEELD); bx(u, u+1.6, D-2, D-.4, 0, H, STEELD)
    if back: bx(1, W-1, .3, .8, 1, H-1, PANEL)
    for z in rows: box('smooth', 0, W, .2, D, z, z+1.1, STEEL, 0 if far else .3, jit=.01)
def shelf(b=False, far=False):  # 64 x 10 x 42
    R.seed(35+b); rows = [2, 15, 28, 40.6]; rack(64, 9.4, 42, rows, far)
    if not far: tube('smooth', [(1.2, .9, 3), (62.8, .9, 40)], .3, 4, STEELD, smooth=False); tube('smooth', [(62.8, .6, 3), (1.2, .6, 40)], .3, 4, STEELD, smooth=False)
    for j, z in enumerate(rows[:3]):
        u = 5
        while u < 58:
            k = (R.randrange(5)+b*2) % 5
            if k < 3: 
                for i in range(R.randrange(2, 4)):
                    if u > 58: break
                    bottle(u, 5.4, z+1.1, 1.9, 7.2+(i % 2)*1.6, [LIQ, WHITE, LIQ, '#2f6fa8'][R.randrange(4)], far); u += 4.7
            elif k == 3 and u < 50: box('smooth', u-1.6, u+7.6, 1.6, 8, z+1.1, z+7, [WHITE, BLUE, GREEN][R.randrange(3)], 0, jit=.02); bx(u+.8, u+5.2, 8, 8.2, z+3, z+5.4, PAPER); u += 11
            else:
                if u < 54: flask(u+1, 5.2, z+1.1, 8, LIQ if R.random() < .7 else YELLOW, far)
                u += 7
            u += R.uniform(.3, 1.8)
@clear
def archive(far=False):  # 32 x 6 x 40: the lab books
    R.seed(56); box('smooth', 0, 32, .2, 1, 0, 40, PANEL, 0)
    for u in (0, 30.8): box('smooth', u, u+1.2, .2, 5.8, 0, 40, WHITE, 0 if far else .2)
    for z in (1, 13.6, 26.2, 38.6): bx(1.2, 30.8, .6, 5.6, z, z+1.2, WHITE)
    for z in (2.2, 14.8, 27.4):
        u = 1.8
        while u < 27.6:
            w = 3.1 if not far else 6.4; w = min(w, 30.4-u)
            if R.random() < .9: binder(u, 1.2, z, w-.2, 3.9, 9.4+R.random()*.8, [BLUE, GREEN, RED, WHITE, BLUE, K][R.randrange(6)], far, 0)
            u += w
def carton(u, v, z, w, d, h, col=WHITE, rz=0, far=False):
    with at(tr(u, v, z), rot('z', rz)):
        box('smooth', -w/2, w/2, -d/2, d/2, 0, h-1.2, col, 0 if far else .2, jit=.02); box('smooth', -w/2-.3, w/2+.3, -d/2-.3, d/2+.3, h-1.3, h, OFF, 0 if far else .2, jit=.02)
        if not far: bx(-w*.22, w*.22, d/2, d/2+.2, h*.2, h*.62, GREEN); bx(-w*.14, w*.14, d/2+.2, d/2+.3, h*.34, h*.46, WHITE)
def paper_stack(far=False):  # 16 x 14 x 24: sample cartons
    R.seed(3)
    for k in range(5): carton(8+R.uniform(-.5, .5), 7+R.uniform(-.4, .4), k*4.6, 13.4, 11.4, 4.6, WHITE, R.uniform(-.09, .09), far)
def books(far=False):  # 20 x 14 x 18
    for k, c in enumerate((BLUE, GREEN, RED)): binder(1.4+k*5.8, 1.6, 0, 5.4, 10.4, 16.4, c, far)
def scroll_pile(far=False):  # 36 x 10 x 14: binders lying where they were put down
    for u, z, w, c, a in ((9.6, 0, 15, BLUE, .05), (25.4, 0, 15, WHITE, -.08), (17, 3.8, 15, GREEN, .1), (22, 7.6, 14, WHITE, -.12)):
        with at(tr(u, 5, z), rot('z', a)):
            box('smooth', -w/2, w/2, -4, 4, 0, 3.6, c, 0 if far else .3, jit=.03)
            bx(-w/2+.3, w/2-.3, 4, 4.12, .7, 2.9, PAPER) if not far else None
def loose_a(far=False):  # 10 x 20: a clipboard on the floor
    with at(tr(5, 9, 0), rot('z', .16)):
        box('smooth', -3.6, 3.6, -5, 5, 0, .35, K, 0, jit=0); box('smooth', -3, 3, -3.6, 4.4, .35, .5, PAPER, 0, jit=0); box('smooth', -1.2, 1.2, -5, -3.8, .35, .9, STEEL, 0)
        if not far:
            for k in range(4): box('smooth', -2.2, 2.2-(k % 2), -2.4+k*1.5, -2+k*1.5, .5, .58, '#7d888e', 0)
def loose_b(far=False): paper(4, 7, 5.6, 8, 0, .2, 0 if far else 3); paper(4.2, 18, 5.4, 8, 0, -.25, 0 if far else 3)
def crate(far=False):  # 28 x 24 x 24: a blue drum, its ribs, bung and label
    n = 14 if far else 30
    lathe('smooth', [(10.4, 0), (10.8, .4), (10.8, 7), (11.3, 7.6), (10.8, 8.2), (10.8, 14.8), (11.3, 15.4), (10.8, 16), (10.8, 22.6), (11.1, 23), (10.8, 23.4), (10.2, 23.4), (10.1, 22.7), (.1, 22.7)], n, (14, 12, 0), BLUE, jit=.01)
    with at(tr(14, 12, 0)):
        box('smooth', -4.6, 4.6, 9.8, 11.1, 8.8, 14.2, WHITE, 0, jit=0)
        with at(tr(-2, 11.2, 11.5), rot('y', math.pi/4)): box('smooth', -1.4, 1.4, 0, .25, -1.4, 1.4, YELLOW, 0, jit=0)
        if not far:
            for k in range(3): bx(.6, 3.9-(k % 2)*.8, 11.1, 11.25, 9.9+k*1.3, 10.4+k*1.3, K)
            cyl('smooth', (5, -4, 23), 1.6, .8, 12, .15, STEEL); cyl('smooth', (-5, 3, 22.95), 1, .6, 10, .1, STEEL)
def burner(u, v, z, h, r, far=False):  # a Bunsen burner: foot, collar, barrel
    lathe('smooth', [(r*2.4, 0), (r*2.4, .5), (r*1.1, 1.3), (r, 1.6), (r, h), (r*.8, h), (r*.75, h-.6)], 7 if far else 14, (u, v, z), STEEL); cyl('smooth', (u, v, z+h*.36), r*1.35, h*.14, 7 if far else 12, .1, STEELD)
def candles(far=False):  # 24 x 24 x 18: three burners on their tray
    box('smooth', 1.6, 22.4, 7, 17, 0, 1.6, STEELD, 0 if far else .4)
    for k in range(3):
        burner(5.4+k*6.6, 12, 1.6, 8.6, 1.1, far); flame(5.4+k*6.6, 12, 10.1, 6.4-(k == 1), 1.15, far)
        if not far: tube('leather', [(5.4+k*6.6, 10.8, 3), (5.4+k*6.6, 8.4, 2.6), (5.4+k*6.6, 7.4, 1.9)], .4, 5, RED)
def brazier(far=False):  # u 2..16, 14 x 26: a floor burner, tall blue flame
    box('smooth', 2.6, 15.4, .8, 13.2, 0, 2, IRON, 0 if far else .4); lathe('smooth', [(4.6, 2), (4.4, 4), (2.6, 5), (2.4, 15), (3.4, 16), (3.6, 18), (2.9, 18), (2.6, 16.6)], 9 if far else 18, (9, 7, 0), STEEL)
    cyl('smooth', (9, 7, 8), 3, 2, 9 if far else 16, .3, STEELD); flame(9, 7, 17, 8.6, 2.3, far)
    for k in range(0 if far else 4): a = .8+k*math.pi/2; flame(9+1.7*math.cos(a), 7+1.7*math.sin(a), 17, 4.6, .9)
def recaff(far=False):  # 32 x 16 x 36: the canteen's counter machine: red header, a yellow oval, steel under it
    b = 0 if far else .6
    bx(2, 30, 1.6, 13, 0, 2, K); box('smooth', 2.6, 29.4, 1.4, 13, 2, 27, CHROME, b, jit=.01); box('smooth', 1, 31, 1, 14.4, 27, 35.6, RED, b, jit=0)
    P = [(16+6.6*math.cos(2*math.pi*k/20), 31.3+3*math.sin(2*math.pi*k/20)) for k in range(20)]; prism('smooth', P, 14, 14.9, 0, YELLOW, 0)
    prism('smooth', [(14.3, 33.1), (17.3, 33.1), (16.9, 29.6), (14.7, 29.6)], 14.7, 15.3, 0, RED, 0)
    box('smooth', 5.4, 26.6, 11.8, 13.6, 13, 25, IRON, b, jit=0); bx(5, 27, 13, 15.6, 12, 13.2, STEELD); box('smooth', 5.4, 26.6, 13, 13.8, 3.6, 10.6, WHITE, b, jit=.01); bx(13.6, 18.4, 13.8, 14.6, 7.6, 8.8, K)
    if far: return
    for k in range(3): cyl('smooth', (10+k*6, 14, 22.4), .8, 3, 10, .1, CHROME); lit(9.4+k*6, 10.6+k*6, 13.6, 14, 24, 24.8, [RED, GREEN, YELLOW][k], .5)
    for k in (0, 2): lathe('smooth', [(.9, 0), (1.3, 3.8), (1.1, 3.8), (.9, 3.2)], 12, (10+k*6, 14.2, 13.2), YELLOW)
def feet(us, vs, h, far=False):
    for u in us:
        for v in vs: tube('smooth', [(u, v, 0), (u, v, h)], .8, 4 if far else 8, STEEL, smooth=False)
def bench(far=False): feet((5, 46, 87), (2.6, 6.4), 6.4, far); box('smooth', 1, 91, .8, 8.2, 6.4, 8.6, RED, 0 if far else .8, jit=.01)
def table(far=False):  # 92 x 22 x 21
    feet((6, 86), (4, 18), 14.6, far); bx(3, 89, 2.4, 19.6, 13.8, 14.6, STEELD); box('smooth', 1, 91, 1, 21, 14.6, 16.4, YELLOW, 0 if far else .7, jit=.01)
    for k, u in enumerate((14, 38, 62, 80)):
        v = 8 if k % 2 else 13; box('smooth', u-6.4, u+6.4, v-4.4, v+4.4, 16.4, 17.1, RED, 0 if far else .3, jit=0)
        lathe('smooth', [(1.2, 0), (1.6, 3.8), (1.5, 3.8), (1.1, 3)], 6 if far else 12, (u+4, v-1.4, 17.1), WHITE)
        if not far:
            sub = (u-2.6, v+.4, 17.1); lathe('leather', [(2.1, 0), (2.2, .8), (2, .9)], 12, sub, '#c98a4a'); cyl('leather', (u-2.6, v+.4, 18.2), 2.25, .5, 12, .1, '#5a3420'); lathe('leather', [(2.2, 1.4), (1.9, 2.3), (1, 2.8), (.1, 2.9)], 12, sub, '#d69a56'); bx(u+1.2, u+3, v+1.4, v+3.6, 17.1, 18.9, WHITE)
def mesa(k, far=False):  # what stands on the horizon, at a fifth of its size. The app sinks most of it under the plain: the cliffs are its top fifteenth, the scree under them runs out wide
    R.seed(505+k); n = 12 if far else 26
    def rock(cu, cv, r, h, su=1., sv=1.):
        wob = [1+.13*math.sin(3*2*math.pi*i/n+k)+.07*math.sin(5*2*math.pi*i/n+2*k)+R.uniform(-.055, .055) for i in range(n)]
        P = [(3.6, 0, 0), (3.1, .6, 0), (2.45, .8, 0), (1.8, .885, 0), (1.3, .925, 0), (1.06, .94, 1), (1.0, .96, 1), (1.05, .961, 2), (.99, .977, 2), (1.03, .978, 1), (.97, .992, 3), (1.0, .993, 3), (.95, 1, 3)]
        C = ['#7d5f42', '#a8623c', '#bd8456', '#dcc8a2']
        for (r0, z0, _), (r1, z1, c) in zip(P, P[1:]):
            V = []; F = []; UV = []; L = max(z0, .5)
            for q, z in ((r0, z0), (r1, z1)):
                m = 1 if z > .93 else .45  # the scree smooths the cliffs' folds
                V += [(cu+su*r*q*(1+(wob[i]-1)*m)*math.cos(2*math.pi*i/n), cv+sv*r*q*(1+(wob[i]-1)*m)*math.sin(2*math.pi*i/n), h*z) for i in range(n)]
            for i in range(n): F.append((i, (i+1) % n, n+(i+1) % n, n+i))
            for f in F: UV += [((V[i][0]+V[i][1])*.006, V[i][2]*.006) for i in f]
            V, F, UV = fix(V, F, UV); add('stone', V, F, UV, C[c], .04)
        top = [(cu+su*r*.95*wob[i]*math.cos(2*math.pi*i/n), cv+sv*r*.95*wob[i]*math.sin(2*math.pi*i/n), h) for i in range(n)]
        add('stone', top, [tuple(range(n))], [(x*.006, y*.006) for x, y, _ in top], '#cdb088', .03)
    with at(sc(.2)):
        if k == 0: rock(0, 0, 170, 1150, 1.3, .8)
        elif k == 1: rock(-60, 0, 92, 1190); rock(130, 50, 62, 1110)
        else: rock(0, 0, 125, 1130, 1., 1.25); rock(-150, -60, 46, 1185)

T_ = {'SHELF': (shelf, 6000, 1100), 'SHELF_ARCHIVE': (archive, 2200, 500), 'PAPER_STACK': (paper_stack, 700, 160), 'BOOKS': (books, 500, 120), 'SCROLL_PILE': (scroll_pile, 500, 120), 'LOOSE_A': (loose_a, 120, 50), 'LOOSE_B': (loose_b, 110, 30),
      'CRATE': (crate, 1400, 640), 'CANDLES': (candles, 2100, 950), 'BRAZIER': (brazier, 1100, 420), 'RECAFF': (recaff, 1300, 300), 'BENCH': (bench, 300, 120), 'TABLE': (table, 2700, 430)}
PIECES = {**T_, 'SHELF_B': (lambda: shelf(True), 6000, 1100), **{f'TOWER_{k}': ((lambda k: lambda: mesa(k))(k), 1400, 640) for k in range(3)}}
FARS = {**{n: (lambda f: lambda: f(far=True))(T_[n][0]) for n in T_}, 'SHELF_B': lambda: shelf(True, True), **{f'TOWER_{k}': (lambda k: lambda: mesa(k, True))(k) for k in range(3)}}
