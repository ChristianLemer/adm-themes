# Head Office's stores and clutter: filing cabinets, binders, archive boxes, the printer, lamps and plants, the coffee corner,
# the glass towers outside.
from workplace_kit import *

COLS = [NAVY, ACC, GREYD, NAVY, '#8e3b46', PAPER]
def row(u0, u1, z, h, d, far, v=1.4, b=.25):  # binders side by side
    u = u0
    while u < u1-2.6:
        w = 5.8 if far else 2.9; w = min(w, u1-u)
        if R.random() < .93: binder(u, v, z, w-.2, d, h+R.random()*.5, COLS[R.randrange(6)], far, b)
        u += w
def shelf(b=False, far=False):  # 64 x 10 x 42: filing cabinets under a shelf of binders; b: binders and a plant over cupboards
    R.seed(21+b); n = 4
    box('smooth', .4, 63.6, .4, 1, 0, 42, GREY, 0)
    for k in range(n):
        u = .4+k*15.8; box('smooth', u+.1, u+15.7, 1, 8.6, 1, 26 if not b else 14, GREY, b_(far, .3), jit=.02); bx(u+.6, u+15.2, 1.4, 8, 0, 1, INK)
        for j in range(3 if not b else 1):
            z = 1.4+j*8.2; h = 7.8 if not b else 12.2; box('smooth', u+.7, u+15.1, 8.4, 9.2, z, z+h, ALU, b_(far, .2), jit=.02)
            box('smooth', u+5.6, u+10.2, 9.2, 9.8, z+h-3.4, z+h-2.7, GREYD, b_(far, .12)); bx(u+6, u+9.8, 9.2, 9.4, z+h-2.2, z+h-1, PAPER)
    T = 26 if not b else 14; box('smooth', 0, 64, .4, 9.6, T, T+1, TOP, b_(far, .25), jit=.01)
    for u in (0, 31.4, 62.8): box('smooth', u, u+1.2, .4, 9, T+1, 41, ALU, b_(far, .15), jit=.01)
    box('smooth', 0, 64, .4, 9.2, 40.8, 42, ALU, b_(far, .2), jit=.01)
    if not b: row(1.6, 31, 27, 10.6, 6.4, far, b=0); row(33, 48, 27, 10.6, 6.4, far, b=0); pot(56, 5, 27, 3.2, 4.6, POT, far); leafy(56, 5, 30.6, 3.9, 9.4, 14, far)
    else:
        box('smooth', 1.2, 62.8, .6, 8.8, 27.4, 28.4, ALU, 0, jit=.01); row(1.6, 31, 15, 10.4, 6.4, far, b=0); row(33, 62, 15, 10.4, 6.4, far, b=0); row(1.6, 20, 28.4, 10.4, 6.4, far, b=0); row(40, 62, 28.4, 10.4, 6.4, far, b=0)
        box('smooth', 21.4, 30.4, 1.6, 8, 28.4, 35, KRAFT, b_(far, .2)); pot(36, 4.8, 28.4, 2.4, 3.4, NAVY, far); leafy(36, 4.8, 31, 3, 7.6, 12, far, 9)
@clear
def archive(far=False):  # 32 x 6 x 40
    R.seed(6); box('smooth', 0, 32, .2, .9, 0, 40, GREY, 0)
    for u in (0, 30.8): box('smooth', u, u+1.2, .2, 5.8, 0, 40, ALU, b_(far, .2))
    for z in (1, 13.6, 26.2, 38.6): bx(1.2, 30.8, .6, 5.6, z, z+1.2, ALU)
    for z in (2.2, 14.8, 27.4): row(1.6, 30.6, z, 9.6, 4, far, 1.1, 0)
def abox(u, v, z, w, d, h, rz=0, far=False):  # an archive box, its lid, its label
    with at(tr(u, v, z), rot('z', rz)):
        box('smooth', -w/2, w/2, -d/2, d/2, 0, h-1.6, KRAFT, b_(far, .15), jit=.04); box('smooth', -w/2-.3, w/2+.3, -d/2-.3, d/2+.3, h-1.8, h, '#dccab0', b_(far, .2), jit=.03); bx(-w*.24, w*.24, d/2, d/2+.18, h*.16, h*.54, PAPER)
        if not far: bx(-w*.16, w*.16, d/2+.18, d/2+.28, h*.3, h*.38, INK)
def paper_stack(far=False):  # 16 x 14 x 24
    abox(8, 7, 0, 13.6, 11.6, 8, 0, far); abox(7.8, 7.1, 8, 13.4, 11.4, 8, .04, far); abox(8.2, 6.9, 16, 13, 11, 7.6, -.05, far)
def books(far=False):  # 20 x 14 x 18
    for k, c in enumerate((NAVY, ACC, GREYD)): binder(1.4+k*5.8, 1.6, 0, 5.4, 10.4, 16.4, c, far)
def scroll_pile(far=False):  # 36 x 10 x 14: files lying in a pile
    for u, z, w, c, a in ((9.6, 0, 15, NAVY, .05), (25.4, 0, 15, GREY, -.08), (17, 3.4, 15, ACC, .1), (22, 6.8, 14, '#8e3b46', -.12), (19, 10.2, 13, NAVY, .06)):
        with at(tr(u, 5, z), rot('z', a)):
            box('smooth', -w/2, w/2, -4, 4, 0, 3.2, c, b_(far, .3), jit=.03)
            if not far: bx(-w/2+.3, w/2-.3, 4, 4.12, .6, 2.6, PAPER)
def loose_a(far=False): paper(5, 9, 7, 9.6, 0, .16, 0 if far else 5)
def loose_b(far=False): paper(4, 7, 5.6, 8, 0, .2, 0 if far else 3); paper(4.2, 18, 5.4, 8, 0, -.25, 0 if far else 3)
def crate(far=False):  # 28 x 24 x 24: the floor's printer
    box('smooth', 3, 25, 3, 21, 1.4, 17, '#e9ebed', b_(far, .7), jit=.01); [cyl('smooth', (u, v, .7), .7, 1.2, 8, .1, INK, 'u') for u in (5, 23) for v in (5, 19)]
    for z in (2.6, 7): box('smooth', 4.4, 23.6, 20.6, 21.6, z, z+3.8, ALU, b_(far, .25), jit=.01); bx(11, 17, 21.6, 22, z+2.6, z+3.2, GREYD)
    bx(5, 20, 20.8, 21.2, 12.2, 15.6, INK); box('smooth', 6, 19, 17, 22.6, 12.2, 12.8, ALU, 0); paper(12.5, 19.6, 9, 5, 12.8, 0, 0)
    box('smooth', 2.4, 25.6, 2.4, 19.4, 17, 18.4, GREYD, b_(far, .3), jit=.01); box('smooth', 3, 25, 2.6, 18, 18.4, 22, '#e2e5e8', b_(far, .8), jit=.01)
    with at(tr(21, 20.6, 17), rot('x', -.6)): box('smooth', -4, 4, -.2, .7, -1, 4, INK, b_(far, .25), jit=0); lit(-3.2, 3.2, .7, .85, .2, 3.4, SCRW, .4)
def candles(far=False):  # 24 x 24 x 18: a planter on the left, a low lamp on its table
    box('smooth', 9.4, 22.6, 5.4, 18.6, 7, 8, TOP, b_(far, .3), jit=.01); [bx(u, u+.9, v, v+.9, 0, 7, GREYD) for u in (10.2, 20.9) for v in (6.2, 16.9)]
    lathe('smooth', [(2.4, 0), (2.4, .4), (.4, .8), (.4, 4)], 8 if far else 14, (16, 12, 8), BRASS)
    with ext(e=.5): lathe('smooth', [(3.8, 3.4), (2.6, 9.4), (.1, 9.4)], 8 if far else 18, (16, 12, 8), WARM, jit=0)
    pot(5, 12, 0, 3.6, 5.6, NAVY, far); leafy(5, 12, 4.4, 4.2, 12, 16, far, 2)
def brazier(far=False):  # u 2..16, 14 x 26: a floor lamp
    lathe('smooth', [(4.4, 0), (4.4, .8), (.9, 1.4), (.55, 2), (.55, 17)], 9 if far else 18, (9, 7, 0), GREYD)
    with ext(e=.55): lathe('smooth', [(.5, 15.6), (4.6, 16), (5.6, 17), (4.4, 25), (.1, 25.2)], 9 if far else 20, (9, 7, 0), WARM, jit=0)
    for z, r in ((16.4, 5.3), (24.8, 4.6)): lathe('smooth', [(r, -.3), (r+.35, 0), (r, .3)], 9 if far else 20, (9, 7, z), BRASS)
def recaff(far=False):  # 32 x 16 x 36: the coffee machine on its cupboard
    b = b_(far, .5); bx(2, 30, 1.6, 13, 0, 1.4, INK); box('smooth', 1.6, 30.4, 1.2, 13.4, 1.4, 14, GREY, b, jit=.01); box('smooth', 1, 31, 1, 14.4, 14, 15.4, TOP, b, jit=.01)
    for u in (2.4, 16.4): box('smooth', u, u+13.2, 13.2, 14, 2, 13.4, ALU, b_(far, .2), jit=.01); bx(u+(10.6 if u < 9 else 1.4), u+(11.6 if u < 9 else 2.4), 14, 14.6, 6, 10, GREYD)
    box('smooth', 5, 21, 2, 11, 15.4, 34, INK, b, jit=0); box('smooth', 5.4, 20.6, 10.6, 13.6, 15.4, 16.8, ALU, b_(far, .2)); box('smooth', 5, 21, 10.6, 12.6, 26, 34, '#30353d', b_(far, .3), jit=0); lit(7, 15, 12.6, 12.85, 28, 32.4, SCRW, .4)
    box('smooth', 10.6, 15.4, 11, 12.8, 23.6, 26, ALU, b_(far, .3)); mug(13, 12, 16.8, '#ffffff', far)
    for k in range(3): lathe('smooth', [(1.2, 0), (1.35, 3), (1.1, 3), (1, .5)], 6 if far else 12, (24.4, 8, 15.4+k*2.2), '#ffffff', jit=0)
    lathe('smooth', [(1.6, 0), (1.6, 7), (1.2, 7.6)], 6 if far else 12, (28, 5, 15.4), BRASS)
def feet(us, vs, h, far=False):
    for u in us:
        for v in vs: tube('smooth', [(u, v, 0), (u, v, h)], .7, 4 if far else 8, ALU, smooth=False)
def bench(far=False): feet((5, 46, 87), (2.6, 6.4), 6.4, far); box('cloth' if not far else 'smooth', 1, 91, .8, 8.2, 6.4, 8.8, NAVYL, b_(far, .8), jit=.01)
def table(far=False):  # 92 x 22 x 21
    feet((6, 86), (4, 18), 14.6, far); bx(3, 89, 2.4, 19.6, 13.8, 14.6, GREYD); box('smooth', 1, 91, 1, 21, 14.6, 16.2, TOP, b_(far, .6), jit=.01)
    for u, v in ((13, 6), (22, 15), (58, 6), (76, 15)): mug(u, v, 16.2, '#ffffff' if u % 2 else NAVY, far)
    lathe('smooth', [(2.6, 0), (4.6, 1.8), (4.3, 1.8), (2.4, .5)], 8 if far else 18, (45, 11, 16.2), ALU)  # a bowl of fruit
    for k, c in enumerate(('#c8453a', '#7fa84a', '#e0a63a')): a = k*2.1; lathe('smooth', [(.05, 0), (1.1, .5), (1.4, 1.4), (1.1, 2.3), (.05, 2.6)], 6 if far else 10, (45+1.7*math.cos(a), 11+1.7*math.sin(a), 17), c)
    if far: return
    box('smooth', 28, 39, 11, 18.6, 16.2, 16.8, ALU, .2, jit=0); paper(66, 12, 6.4, 8, 16.2, .2, 4)
    with at(tr(33.5, 11, 16.8), rot('x', .3)): box('smooth', -5.5, 5.5, -.3, .3, 0, 3.6, ALU, 0, jit=0)
def tower(k, far=False):  # glass towers on the horizon, about 1190 high, at a fifth of their size
    GL, GL2, MU, LIT_ = ('#6f8ea8', '#86a5bb', '#5e7688')[k], ('#8fb0c6', '#a3bfd0', '#7892a4')[k], '#c4ced6', '#ffe3ae'; R.seed(80+k)
    def block(u0, u1, v0, v1, z0, z1, floors, cols):
        box('smooth', u0, u1, v0, v1, z0, z1, GL, 0, jit=.02)
        for i in range(1, floors): z = z0+(z1-z0)*i/floors; box('smooth', u0-2, u1+2, v0-2, v1+2, z-3, z+3, MU, 0, jit=.02)
        if far: return
        for i in range(cols+1): u = u0+(u1-u0)*i/cols; box('smooth', u-2, u+2, v1, v1+4, z0, z1, MU, 0, jit=.02); box('smooth', u-2, u+2, v0-4, v0, z0, z1, MU, 0, jit=.02)
        for i in range(cols+1): v = v0+(v1-v0)*i/cols; box('smooth', u1, u1+4, v-2, v+2, z0, z1, MU, 0, jit=.02); box('smooth', u0-4, u0, v-2, v+2, z0, z1, MU, 0, jit=.02)
        for _ in range(floors*2):
            i = R.randrange(floors); j = R.randrange(cols); q = R.randrange(4); z = z0+(z1-z0)*(i+.5)/floors; h = (z1-z0)/floors*.3
            with ext(e=.3):
                c = LIT_ if R.random() < .6 else GL2
                if q < 2: u = u0+(u1-u0)*(j+.5)/cols; w = (u1-u0)/cols*.4; box('smooth', u-w, u+w, *((v1, v1+1.5) if q else (v0-1.5, v0)), z-h, z+h, c, 0)
                else: v = v0+(v1-v0)*(j+.5)/cols; w = (v1-v0)/cols*.4; box('smooth', *((u1, u1+1.5) if q == 2 else (u0-1.5, u0)), v-w, v+w, z-h, z+h, c, 0)
    with at(sc(.2)):
        if k == 0: block(-90, 90, -80, 80, 0, 760, 12, 4); block(-64, 64, -56, 56, 760, 1090, 6, 3); box('smooth', -40, 40, -36, 36, 1090, 1130, MU, 0); box('smooth', -3, 3, -3, 3, 1130, 1190, GREYD, 0)
        elif k == 1: block(-110, 10, -70, 70, 0, 1140, 18, 3); block(10, 100, -60, 60, 0, 820, 13, 2)
        else:
            block(-70, 70, -70, 70, 0, 1000, 16, 4); V = [(-70, -70, 1000), (70, -70, 1000), (70, 70, 1000), (-70, 70, 1000), (-70, -70, 1010), (70, -70, 1180), (70, 70, 1180), (-70, 70, 1010)]; F = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
            add('smooth', V, F, [(V[i][0]*.005, V[i][2]*.005) for f in F for i in f], GL2, .01)

T_ = {'SHELF': (shelf, 4200, 1300), 'SHELF_ARCHIVE': (archive, 2200, 500), 'PAPER_STACK': (paper_stack, 500, 160), 'BOOKS': (books, 500, 120), 'SCROLL_PILE': (scroll_pile, 600, 140), 'LOOSE_A': (loose_a, 90, 30), 'LOOSE_B': (loose_b, 110, 30),
      'CRATE': (crate, 1200, 420), 'CANDLES': (candles, 1400, 440), 'BRAZIER': (brazier, 900, 440), 'RECAFF': (recaff, 1400, 540), 'BENCH': (bench, 400, 160), 'TABLE': (table, 2600, 860)}
PIECES = {**T_, 'SHELF_B': (lambda: shelf(True), 4400, 1300), **{f'TOWER_{k}': ((lambda k: lambda: tower(k))(k), 2200, 640) for k in range(3)}}
FARS = {**{n: (lambda f: lambda: f(far=True))(T_[n][0]) for n in T_}, 'SHELF_B': lambda: shelf(True, True), **{f'TOWER_{k}': (lambda k: lambda: tower(k, True))(k) for k in range(3)}}
