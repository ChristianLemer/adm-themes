# Pelion's walls: the view between two Doric columns, the propylon and its bronze doors, half columns, the woven hangings,
# Chiron's medallion, the laurels' stele, the herm that takes the aporiai, a commit's clay seal, the hanging lamp.
from pelion_kit import *

def window():  # 36 wide: two columns under a beam with a red band; the pane is the app's, u 6..30, z 16..86: the sea and an island before it
    for u in (4.4, 31.6): bx(u-3.4, u+3.4, .4, 6.4, 12.6, 15, WHITE, b=.3); doric(u, 3.4, 15, 86.4, 2.5)
    bx(.6, 35.4, .4, 7, 10.6, 12.8, MARBLE, b=.4); bx(.6, 35.4, .4, 6.6, 86.4, 90, MARBLE, b=.3); bx(1, 35, 6.5, 6.9, 87.2, 89.2, RED); bx(0, 36, .4, 7.4, 90, 92.4, WHITE, b=.4)
    if fine(): beads(1.4, 34.6, 87.7, 6.9, .9, 2.6, (WHITE,))
    ring('smooth', rect(5, 31, 15, 87), rect(6.8, 29.2, 16.8, 85.2), .5, 1.6, SHADE)
    bx(6, 30, 1.0, 1.3, 15.6, 40, '#3f88b4'); prism('smooth', [(9, 39.6), (12, 42.6), (14, 43.6), (17, 48), (19.4, 46.4), (22, 43.4), (26, 41.6), (27.4, 39.6)], 1.0, 1.2, 0, '#6f8a8a', 0)
    if fine():
        for z, a, b in ((37.6, 8, 17), (35, 15, 27), (31.6, 9, 20), (28, 17, 28), (23.6, 8, 22), (19.6, 14, 28)): bx(a, b, 1.3, 1.4, z, z+.4, '#a4d0e2')
        leaves([(8, 3.4, 16), (10, 4.2, 24), (9.4, 4, 32), (12, 4.4, 39)], 9, 1.7); rod([(8, 3.4, 13), (10, 4.2, 24), (9.4, 4, 32), (12, 4.4, 39)], .3, WOODD, 5)
def gate():  # 64 x 60: the propylon, its opening u 16..48 under z 47
    bx(2, 62, .5, 19, 0, 1.4, MARBLE, b=.4)
    for u0, u1 in ((4, 16), (48, 60)): bx(u0, u1, .5, 8, 1.4, 47, SHADE, b=.4); doric((u0+u1)/2, 12.6, 1.4, 46.4, 3.9); bx(u0, u1, 7.8, 17.4, .6, 2.4, WHITE, b=.3)
    bx(2, 62, .5, 17, 46.4, 49, MARBLE, b=.3); bx(2.4, 61.6, .8, 16.6, 49, 52, WHITE); bx(1, 63, .5, 18, 52, 53.4, MARBLE, b=.3); bx(2, 62, 16.9, 17.3, 48.2, 48.8, RED)
    for k in range(7): u = 4.6+k*9.13; bars([(u-1.6, u-.7, 49.2, 51.8), (u-.45, u+.45, 49.2, 51.8), (u+.7, u+1.6, 49.2, 51.8)] if fine() else [(u-1.6, u+1.6, 49.2, 51.8)], 16.5, 17, BLUE)
    pediment(1, 63, .5, 17.6, 53.4, 6.4)
def pediment(*a):
    from pelion_school import pediment as p; p(*a)
def leaf():  # 16 x 47, hinged at u 0: bronze, studded, a ring pull
    bx(0, 16, .4, 2, .4, 46.6, '#b87c34', 'metal', .3)
    for z0, z1 in ((2, 20), (25, 44.6)):
        ring('metal', rect(1.2, 14.8, z0, z1), rect(2.8, 13.2, z0+1.6, z1-1.6), 1.9, 2.7, '#d8a050')
        if fine(): [lathe('metal', [(.65, 0), (.5, .4), (.1, .6)], 7, (u, 2.7, z), '#e6b45c', 'v') for u in (2, 5, 8, 11, 14) for z in (z0+.8, z1-.8)]
    bx(.6, 15.4, 2, 3, 21, 24, '#d8a050', 'metal', .2); ring('metal', circle(12, 21.6, 1.9, 12), circle(12, 21.6, 1.35, 12), 3, 3.6, '#e6b45c')
    if fine(): disc(8, 2.4, 35, 2.6, 1, '#e6b45c', 'metal', 14, .3); disc(8, 2.4, 10.6, 2.6, 1, '#e6b45c', 'metal', 14, .3)
def pilaster():  # 14 x 8 x 124: a half column against the wall, an olive garland at its neck
    bx(1, 13, .2, 6.6, 0, 3, SHADE, b=.4); bx(2, 12, .2, 5.6, 3, 5, WHITE, b=.3); m = 11 if fine() else 5; V = []; F = []; UV = []
    for z, r in ((5, 4.5), (60, 4.3), (112, 3.8)): V += [(7+r*(1 if j % 2 == 0 or not fine() else .88)*math.cos(math.pi*j/(m-1)), -.3-r*(1 if j % 2 == 0 or not fine() else .88)*math.sin(math.pi*j/(m-1)), z) for j in range(m)]
    for i in range(2):
        for j in range(m-1): F.append((i*m+j+1, i*m+j, (i+1)*m+j, (i+1)*m+j+1)); UV += [(j*.1+.1, i), (j*.1, i), (j*.1, i+1), (j*.1+.1, i+1)]
    add('smooth', V, F, UV, MARBLE, .01)
    bx(2.6, 11.4, .2, 5.2, 112, 114, BLUE, b=.2); bx(1.8, 12.2, .2, 6, 114, 117, WHITE, b=1.); bx(1, 13, .2, 7, 117, 121, MARBLE, b=.4)
    if fine(): P = [(1.6, 1.4, 107), (3.4, 4, 102.6), (7, 5.2, 100.6), (10.6, 4, 102.6), (12.4, 1.4, 107)]; leaves(P, 9, 1.8); rod(P, .4, WOODD, 5); disc(1.8, 1.8, 107.4, .8, .8, GILT, 'smooth', 8, .2); disc(12.2, 1.8, 107.4, .8, .8, GILT, 'smooth', 8, .2)
def censer():  # 10 x 10 x 20: a bronze lamp on three chains
    turn([(.4, 19.6), (1.2, 19.2), (.4, 18.4)], (5, 5, 0), GILT, 8)
    for k in range(3): a = .5+2*math.pi*k/3; rod([(5, 5, 18.8), (5+3.1*math.cos(a), 5+3.1*math.sin(a), 8.8)], .22, BRONZE, 4, smooth=False)
    turn([(.6, 3.6), (1.4, 4), (3, 5.6), (3.5, 7.8), (3.2, 8.8), (2.7, 8.6), (.1, 8)], (5, 5, 0), '#d8a050', 16, 'metal')
    for k in range(3): a = 1.5+2*math.pi*k/3; flame(5+3*math.cos(a), 5+3*math.sin(a), 8.8, 3.2, .75, .2)
def woven(w, z0, z1, u0, col, plan, seed=0.):  # a hanging: its cloth in soft folds, its bands woven in, a fringe
    n = 13 if fine() else 5; h = lambda u, z: 1.6+.55*math.sin((u-u0)/w*math.pi*5+seed)*min(1, (z1-z)/30+.25)
    zs = sorted({z0, z1, *[q for a, b, _ in plan for q in (a, b)]}); V = []; F = []; UV = []; C = []
    for a, b in zip(zs, zs[1:]):
        c = next((k for p, q, k in plan if p <= a and b <= q), col); i = len(V)
        for z in (a, b): V += [(u0+w*j/(n-1), -h(u0+w*j/(n-1), z), z) for j in range(n)]; C += [hexc(c)]*n
        for j in range(n-1): F.append((i+j, i+j+1, i+n+j+1, i+n+j)); UV += [((V[k][0])*TILE, V[k][2]*TILE) for k in F[-1]]
    add('cloth', V, F, UV, np.array(C), 0)
    bx(u0+.1, u0+w-.1, .5, .8, z0, z1, '#5a2418' if col == RED else '#1c4058')
    if fine():
        for k in range(int(w/1.3)): u = u0+.7+k*1.3; bx(u-.35, u+.35, 1.1, 1.8, z0-2.8, z0, col if k % 2 else LINEN, 'cloth')
def rosette(u, z, v, r, col=LINEN):
    if not fine(): disc(u, v, z, r*.7, .3, col, 'smooth', 6, 0); return
    P = []
    for k in range(16): a = 2*math.pi*k/16; q = r if k % 2 == 0 else r*.42; P.append((u+q*math.cos(a), z+q*math.sin(a)))
    prism('smooth', P, v-.6, v+.2, 0, col, 0); disc(u, v+.2, z, r*.24, .3, GILT, 'smooth', 8, 0)
def waves(u0, u1, z, h, v, col):  # the running wave
    if not fine(): bars([(u0, u1, z, z+h*.5)], v, v+.2, col); return
    n = max(2, round((u1-u0)/(h*1.3))); w = (u1-u0)/n; bars([(u0, u1, z, z+h*.22)], v, v+.22, col)
    for k in range(n): a = u0+k*w; prism('smooth', [(a, z+h*.2), (a+w*.8, z+h*.2), (a+w*.5, z+h*.5), (a+w*.62, z+h*.72), (a+w*.9, z+h*.66), (a+w*.7, z+h), (a+w*.3, z+h*.92), (a+w*.12, z+h*.6)], v-.1, v+.22, 0, col, 0)
def hanging(b=False):  # 26 x 100
    A, B = (BLUE, RED) if b else (RED, BLUE); rod([(1, 2, 97.4), (25, 2, 97.4)], .9, '#d8a050', 8, 1, 'metal', False)
    for u in (1, 25): turn([(.9, 0), (1.5, .6), (.1, 1.6)], (u, 2, 97.4), GILT, 8, ax='u') if u > 9 else turn([(.1, -1.6), (1.5, -.6), (.9, 0)], (u, 2, 97.4), GILT, 8, ax='u')
    woven(20, 6, 97, 3, A, [(9, 17, B), (18, 19, LINEN), (28, 29, LINEN), (72, 73, LINEN), (82, 83, LINEN), (84, 92, B)], .6 if b else 0)
    v = 2.2; meander(4, 22, 86, 4, v, LINEN); meander(4, 22, 11, 4, v, LINEN); waves(4, 22, 20.6, 5.6, v, LINEN); waves(4, 22, 74.6, 5.6, v, LINEN); rosette(13, 50, v, 7); rosette(13, 36.4, v, 3); rosette(13, 63.6, v, 3)
def banner():  # 24 x 30: a woven hanging between two bronze posts
    for u in (.9, 23.1): rod([(u, 1.6, .8), (u, 1.6, 28.6)], .5, BRONZE, 6, 1, 'metal', False); bx(u-1.1, u+1.1, -1.2, 4.4, 0, 1, MARBLE)
    rod([(.6, 1.6, 28.6), (23.4, 1.6, 28.6)], .8, '#d8a050', 8, 1, 'metal', False); woven(20, 5, 28.4, 2, RED, [(20, 27, LINEN), (6, 8, BLUE)]); v = 2.2
    meander(3, 21, 21, 4.6, v, BLUE); rosette(12, 14.6, v, 4); waves(3, 21, 8.4, 3, v, LINEN)
def cog_mech():  # 36 x 3 x 36 behind the master, clear of the rock: a bronze medallion on its marble foot, the centaur walking in a laurel wreath
  with at(tr(0, -.8, 0)):
    bx(9, 31, -1, 4.6, 0, 2, MARBLE, b=.4); bx(12, 28, 0, 4, 2, 5, WHITE, b=.4)
    with at(tr(0, 0, 2.4)):
        n = 40 if fine() else 14; U, Z = 20, 18; ring('metal', circle(U, Z, 17.4, n), circle(U, Z, 15, n), .3, 2.9, '#e0aa58'); prism('metal', circle(U, Z, 15.4, n)[:-1], .3, 1.2, 0, '#4a5a4c', .02)
        if fine():
            for s in (-1, 1): leaves([(U+s*13.2*math.sin(a), 1.4, Z-13.2*math.cos(a)) for a in np.linspace(.12, 2.9, 9)], 13, 1.9, GILT, '#c89048', .7)
            for k in range(36): a = 2*math.pi*k/36; lathe('metal', [(.55, 0), (.1, .5)], 6, (U+16.2*math.cos(a), 2.9, Z+16.2*math.sin(a)), GILT, 'v')
        G = '#e6b45c'; P = lambda L, r: [(U+x, 1.4, Z+z) for x, z in L]
        def limb(L, r0, r1): Q = P(L, 0); tube('smooth', Q, r0, 6 if fine() else 4, G, 1, smooth=False); 
        with at(tr(U, 1.3, Z-1)):  # barrel and croup, flattened reliefs
            for x, z, a, b in ((1, -1, 5.6, 2.6), (5.6, -.6, 3.2, 3.1), (-4, 0, 2.9, 3.2), (-4.6, 4.4, 1.9, 3.0)):
                with at(tr(x, 0, z), sc(a, .8, b)): turn([(.05, -1), (.7, -.7), (1, 0), (.7, .7), (.05, 1)], (0, 0, 0), G, 12)
            with at(tr(-5, 0, 9.2), sc(1.5, .9, 1.7)): turn([(.05, -1), (.7, -.7), (1, 0), (.7, .7), (.05, 1)], (0, 0, 0), G, 10)
            for L, r in (([(-4.4, -2), (-6.8, -4.4), (-5.6, -7)], .75), ([(-3, -2.4), (-3, -5.4), (-3.4, -8.4)], .75), ([(5, -2.6), (6.6, -5.4), (5.6, -8.4)], .8), ([(7, -2), (8.8, -5), (8.8, -8.2)], .75), ([(8, 1.4), (10.4, 0), (10.6, -4)], .7), ([(-5.6, 6), (-8.4, 6.8), (-9.4, 9.6)], .62), ([(-3.6, 5.8), (-1.6, 3.8), (.6, 3)], .62), ([(-9.6, 11.6), (-9.2, 4), (-8.9, -3)], .28)): tube('smooth', [(x, .4, z) for x, z in L], r, 6 if fine() else 4, G, 3 if fine() else 1)
def honours():  # 72 x 96: a marble stele; its title and four fields bronze tablets left plain, the app writes on them
    bx(0, 72, .3, 6.4, 0, 3, MARBLE, b=.5); bx(1.6, 70.4, .3, 5.2, 3, 6, WHITE, b=.4); bx(3, 69, .3, 3, 6, 90, MARBLE, b=.4); pediment(1.4, 70.6, .3, 4.4, 89.4, 6.4); bx(3, 69, 3, 3.5, 75.2, 76.4, RED)
    bx(6, 66, 2.9, 3.5, 78, 88.4, '#3a2818')
    for k in range(4):
        z1 = 96-(11.5+8.5*k)*2; z0 = z1-14.6; z = (z0+z1)/2; bx(18.4, 67, 2.9, 3.5, z0, z1, '#3a2818')
        if fine(): ring('smooth', rect(17.8, 67.6, z0-.6, z1+.6), rect(18.8, 66.6, z0+.4, z1-.4), 3, 3.8, BRONZE)
        if k == 0:
            for s in (-1, 1): leaves([(11+s*4.6*math.sin(a), 3.4, z-4.6*math.cos(a)) for a in np.linspace(.15, 2.8, 7)], 7, 1.2, OLIVE, LEAF)
        elif k == 1: turn([(1.6, -2.6), (2.8, -1.6), (2.6, .2), (1, 1)], (11.4, 3.6, z-1), CLAY, 12); flame(6.8, 4.2, z, 4, .8, 0); rod([(9.4, 3.8, z-1.6), (6.8, 4, z-.2)], .8, CLAY, 6, 1, smooth=False)
        elif k == 2:  # the hare
            for x, q, a, b in ((11, 0, 3.6, 1.9), (7.4, 1.6, 1.5, 1.3), (14, .2, 1.9, 2.1)):
                with at(tr(x, 3.6, z+q), sc(a, .5, b)): turn([(.05, -1), (.7, -.7), (1, 0), (.7, .7), (.05, 1)], (0, 0, 0), '#9a6a40', 10)
            for L in ([(7.8, 2.6), (9.8, 5.6)], [(7.4, 2.8), (8.6, 6)], [(9, -1), (5.6, -3)], [(14.6, -1), (17, -3.6)], [(10, -1.2), (7, -3.8)]): rod([(x, 3.7, z+q) for x, q in L], .45, '#9a6a40', 5, 1, smooth=False)
        else: pot(11, 3.4+1.2, z-6, 12, BLACK, CLAY) if fine() else bx(9, 13, 3, 4, z-5, z+5, BLACK)
def mailbox():  # 20 x 19 x 32: a herm, a slot in its pillar for the aporiai
    bx(2, 18, 2, 17, 0, 2, MARBLE, b=.4); bx(3.4, 16.6, 3.4, 15.6, 2, 3.6, WHITE, b=.3); bx(5, 15, 4.6, 14.4, 3.6, 20.4, MARBLE, b=.4); bx(4.2, 15.8, 4, 15, 20.4, 22, WHITE, b=.35)
    bx(6.6, 13.4, 14.2, 14.9, 13.6, 16.6, SHADE, b=.1); bx(7.4, 12.6, 14.7, 15.1, 14.6, 15.6, K); bx(5, 15, 14.3, 14.8, 10, 11, BLUE)
    for s in (-1, 1): bx(10+s*6.2-1.4, 10+s*6.2+1.4, 8, 11, 16, 18.4, MARBLE, b=.3)
    M_ = '#dfe2e0'; turn([(2.6, 22), (2.1, 23.4), (2.2, 24.4)], (10, 9.6, 0), M_, 12)
    from pelion_body import skin_field, HZ
    k = .78; ink = lambda P: np.tile(hexc(M_), (len(P), 1))
    def head(X): Y = [X[0]/k, X[1]/k, X[2]/k+HZ]; A = np.abs(Y[0]); q = np.minimum(skin_field()(Y), smax(ell(Y, (0, .5, HZ+.8), (3.5, 3.7, 3.7)), HZ+1.8-4.6*np.clip((Y[1]+2.2)/3.6, 0, 1)-Y[2], .3)-.12*np.sin(Y[0]*3)*np.sin(Y[2]*3+Y[1]*2)); b = smin(ell(Y, (0, -2.1, HZ-3.6), (2.7, 1.7, 2.7)), cap(Y, (0, -2.4, HZ-4.6), (0, -2.6, HZ-7), 1.9, .9), .8)-.14*np.sin(Y[0]*4); return smax(np.minimum(q, b), HZ-7.4-Y[2], .2)*k
    with at(tr(10, 9.4, 27.6)): sdf('smooth', head, (-3.6, -4.4, -6), (3.6, 4, 4.4), .2, M_, ratio=.09 if fine() else .012)
    if fine():
        with at(tr(10, 9.4, 27.6), sc(k), tr(0, 0, -HZ)):
            from pelion_body import laurel; laurel(HZ+2.1, (3.8, 4.1), OLIVE, LEAF, n=8, s=1.05)
def seal():  # u 1..11, 20 high: a red clay bulla stamped with a ring, on its cord from a little bronze stand
    bx(2, 10, .2, 2.8, 0, 1.2, MARBLE, b=.25); rod([(6, 1, 1), (6, 1, 17)], .45, BRONZE, 6, 1, smooth=False); rod([(3.4, 1.4, 17), (8.6, 1.4, 17)], .4, BRONZE, 6, 1, smooth=False)
    rod([(6, 1.8, 17.2), (5.4, 2, 14.6), (6, 2.1, 12.6)], .3, LINEN, 5); disc(6, 1.8, 9, 3.9, 1.4, RED, 'smooth', 16, .5); ring('smooth', circle(6, 9, 2.7, 14), circle(6, 9, 2.1, 14), 2.3, 2.9, '#d0644a'); disc(6, 2.6, 9, .8, .5, '#d0644a', 'smooth', 8, .1)
    if fine(): leaves([(3.2, 2.6, 4), (6, 3, 3.2), (8.8, 2.6, 4)], 5, 1.1, OLIVE, LEAF)

PIECES = {'WINDOW': (window, 1700, 330), 'GATE': (gate, 2600, 700), 'LEAF': (leaf, 900, 260), 'PILASTER': (pilaster, 800, 130), 'CENSER': (censer, 700, 260), 'HANGING': (hanging, 2200, 420), 'HANGING_B': (lambda: hanging(True), 2200, 420),
          'BANNER': (banner, 1300, 260), 'COG_MECH': (cog_mech, 2500, 700), 'HONOURS': (honours, 2000, 620), 'MAILBOX': (mailbox, 3200, 560), 'SEAL': (seal, 700, 430)}
