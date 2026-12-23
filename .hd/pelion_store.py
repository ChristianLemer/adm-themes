# Pelion's stores and clutter: pigeonholes of rolls, pots, tablets, baskets, the ostraka chest, tripods and clay lamps, the
# symposion's krater, table and couches, the Aegean's islands.
from pelion_kit import *

def rack(u0, u1, v0, v1, z0, z1, nu, nz, fill):  # olive-wood pigeonholes open to the south
    bx(u0, u1, v0, v0+.8, z0, z1, WOODD, 'wood')
    for k in range(nz+1): z = z0+(z1-z0-1.2)*k/nz; bx(u0-.4, u1+.4, v0, v1+.3, z, z+1.2, WOODL if k == nz else WOOD, 'wood', .15)
    for k in range(nu+1): u = u0+(u1-u0-1)*k/nu; bx(u, u+1, v0+.2, v1, z0, z1-.6, WOOD, 'wood')
    for j in range(nz):
        for i in range(nu): fill(u0+(u1-u0-1)*i/nu+1, u0+(u1-u0-1)*(i+1)/nu, z0+(z1-z0-1.2)*j/nz+1.2, z0+(z1-z0-1.2)*(j+1)/nz, i+j*nu)
def rolls(a, b, z0, z1, v0, v1, n, tag=None):  # rolls heaped in a hole, their ends south
    r = (b-a)/6.2; P = [(-2, 0), (0, 0), (2, 0), (-1, 1.72), (1, 1.72), (0, 3.44)][:n]; m = (a+b)/2
    for i, (x, y) in enumerate(P):
        c = [PAPYRUS, '#ddcda0', '#efe4c4'][i % 3]; q = v1-(i*7 % 3)*.35
        if fine(): lathe('smooth', [(r*.97, v0-v1+2), (r*.97, 0), (r*.45, 0), (.05, -.5)], 5, (m+x*r, q, z0+r+y*r), c, 'v', jit=.04)
        else: bx(m+x*r-r*.8, m+x*r+r*.8, v0+.8, q, z0+y*r, z0+y*r+r*1.7, c)
    if tag and fine(): bx(m-.5, m+.5, v1, v1+.2, z0+r*.4, z0+r*1.8, tag)
def shelf(b=False):  # 64 x 10 x 42
    R.seed(7+b); kinds = [6, 5, 6, 3, 6, 5, 'p', 6, 5, 6, 'j', 5, 6, 6, 5, 6, 3, 6] if not b else [5, 6, 'j', 6, 5, 6, 6, 5, 6, 'p', 6, 5, 6, 3, 6, 6, 5, 'j']
    def fill(a, c, z0, z1, k):
        q = kinds[k % len(kinds)]; m = (a+c)/2
        if q == 'p': pot(m, 5.4, z0, 9.6)
        elif q == 'j': pot(m, 5.4, z0, 9.2, BLACK, CLAY, 'hydria')
        else: rolls(a+.4, c-.4, z0, z1, 1.4, 8.4, q, [None, RED, None, BLUE][k % 4])
    rack(1.4, 62.6, .4, 9, 1.4, 41.6, 6, 3, fill); [bx(u, u+3, .8, 8.6, 0, 1.6, WOODD, 'wood') for u in (2, 59)]
@clear
def archive():  # 32 x 6 x 40
    R.seed(9); rack(1, 31, .3, 5.4, 1, 39.6, 4, 4, lambda a, c, z0, z1, k: rolls(a+.3, c-.3, z0, z1, .9, 4.9, [6, 3, 5, 6, 6, 5, 6, 3][k % 8], [None, BLUE, None, RED][k % 4])); [bx(u, u+2.6, .6, 5, 0, 1.2, WOODD, 'wood') for u in (1.4, 28)]
def paper_stack():  # 16 x 14 x 24: wax tablets, a red cord round the upper ones
    R.seed(3); z = 0
    for k in range(7):
        h = 3.2; w, d = 13.4-(k % 3)*.7, 11-(k % 2)*.7
        with at(tr(8+R.uniform(-.7, .7), 7+R.uniform(-.4, .4), z), rot('z', R.uniform(-.09, .09))):
            bx(-w/2, w/2, -d/2, d/2, .12, 1.45, WOOD, 'wood', .2, .1); bx(-w/2, w/2, -d/2, d/2, 1.75, h-.02, WOODL if k % 2 else WOOD, 'wood', .2, .1); bx(-w/2+.5, w/2-.5, -d/2+.5, d/2-.5, 1.45, 1.75, WAX)
            if k == 6: bx(-w/2+1.2, w/2-1.2, -d/2+1.2, d/2-1.2, h-.1, h+.12, WAX); [bx(-w/2+2, w/2-2-(i % 2)*2, -3+i*1.7, -2.6+i*1.7, h+.1, h+.2, '#c89a50') for i in range(4 if fine() else 0)]
        z += h
    if fine(): rod([(4.4, 13.4, 11.6), (4.4, 13.5, 21)], .28, RED, 5, 1, smooth=False); rod([(4.4, 13.4, 22.7), (4.4, 1, 22.7)], .28, RED, 5, 1, smooth=False)
def basket(u, v, z, a, b, h, col='#b08a52'):  # an oval wicker basket
    n = 22 if fine() else 9; rows = [(.8, 0), (.92, .25), (1, .55), (.98, .85), (.95, 1), (.86, 1), (.84, .7)]
    with at(tr(u, v, z), sc(a, b, 1)): lathe('leather', [(r+(.02 if i % 2 else 0), q*h) for i, (r, q) in enumerate(rows)], n, (0, 0, 0), col, jit=.02)
    if fine():
        for q in (.3, .62, .98): rod([(u+a*1.02*math.cos(t), v+b*1.02*math.sin(t), z+q*h) for t in np.linspace(0, 2*math.pi, 23)], .36, '#8a6434', 5, 1, 'leather', False)
def scroll_pile():  # 36 x 10 x 14: a basket of rolls
    basket(18, 5, 0, 14, 4.4, 6.4); bx(6, 30, 2, 8, 4.6, 5.2, WOODD)
    for u, v, z, l, r, rz, t in ((14, 3.4, 6.8, 20, 1.5, .03, RED), (20, 6.6, 6.9, 19, 1.5, -.05, BLUE), (17.4, 5, 9.4, 21, 1.5, .04, RED)): roll(u, v, z, l, r, PAPYRUS, rz, tie=t)
def books():  # 20 x 14 x 18: rolls stacked like logs, tied twice
    r = 2.35
    for j, m in enumerate((3, 2, 3, 2) if False else (3, 2, 1)):
        for i in range(m): roll(10+(j % 2)*.4, 7+(i-(m-1)/2)*r*1.9, r+j*r*1.7, 17-(i+j) % 3, r, [PAPYRUS, '#ddcda0', '#efe4c4'][(i+j) % 3], 0, tie=None)
    if fine():
        for u in (5.4, 14.6): rod([(u, .2, .3), (u, .0, 3), (u, 7-r*.4, 13.2-1.), (u, 7+r*.4, 12.2), (u, 14, 3), (u, 13.8, .3)], .36, RED, 5, 1, smooth=False)
def loose_a(): sheet(5, 9, 7.4, 12, .05, .16, 5)
def loose_b(): sheet(4, 6.4, 6, 9, .05, .2, 3); sheet(4.2, 18, 5.8, 8.6, .05, -.25, 3)
def crate():  # 28 x 24 x 24: an olive-wood chest of ostraka, an amphora beside it
    bx(1.4, 19.6, 3, 20, 1, 15.4, WOOD, 'wood', .4)
    for z in (1, 13.4): bx(.8, 20.2, 2.4, 20.6, z, z+2.2, WOODL, 'wood', .3)
    for u in (1, 17.8): bx(u, u+2.2, 20.3, 20.9, .6, 15.8, BRONZE, b=.1)
    bx(9, 12, 20.4, 21.3, 9.4, 14, GILT, b=.2); bx(2.4, 18.6, 4, 19, 15, 15.8, '#5a2c16'); R.seed(21)
    for k in range(20 if fine() else 6):
        with at(tr(R.uniform(4, 17), R.uniform(5.4, 17.6), 15.8+R.uniform(0, 2.2)), rot('z', R.uniform(0, 6)), rot('x', R.uniform(-.6, .6))):
            w = R.uniform(1.6, 3); P = [(w*math.cos(a)*R.uniform(.7, 1.1), w*math.sin(a)*R.uniform(.7, 1.1)) for a in np.linspace(0, 2*math.pi, 6)[:-1]]
            with at(rot('x', math.pi/2)): prism('smooth', P, 0, .6, 0, [CLAY, '#d07a44', BLACK, CLAY, '#a85428'][k % 5], .08)
    pot(23.6, 14, 0, 15.6)
def candles():  # 24 x 24 x 18: three lamps on a marble block
    bx(2, 22, 6.6, 17.4, 0, 4, MARBLE, b=.5); bx(3, 21, 17.2, 17.6, 1.4, 2.4, BLUE); lamp(6.6, 13, 4, 1.05, CLAY, 1); lamp(18, 13, 4, 1.05, CLAY, -1)
    turn([(2, 4), (.8, 4.8), (.7, 7), (1.6, 7.8)], (12.6, 9.6, 0), BRONZE, 10); lamp(12.6, 9.6, 7.8, 1.05, BLACK, 1)
def brazier():  # u 2..16, 14 x 26: a bronze tripod
    U, V, G_ = 9, 7, '#d8a050'
    for k in range(3):
        a = math.pi/2+2*math.pi*k/3; c, s = math.cos(a), math.sin(a); rod([(U+4.4*c, V+4.4*s, 15.4), (U+2.4*c, V+2.4*s, 9.4), (U+3.4*c, V+3.4*s, 4.4), (U+5.6*c, V+5.6*s, .9)], .62, G_, 7, 4, 'metal'); turn([(1.2, 0), (1.3, .6), (.7, 1.4)], (U+5.6*c, V+5.6*s, 0), G_, 8, 'metal')
    turn([(2.2, 9), (2.7, 9.4), (2.2, 9.8)], (U, V, 0), G_, 12, 'metal'); turn([(1, 13.6), (3.4, 14.4), (5.6, 16.4), (6.4, 18), (6.6, 18.6), (5.8, 18.6), (4.8, 17.4), (.1, 16.8)], (U, V, 0), G_, 18, 'metal')
    with ext(e=.5): turn([(4.8, 17.4), (3, 18.4), (.1, 18.8)], (U, V, 0), '#c8421a', 10)
    for x, y, h, r in ((0, 0, 8.4, 2.1), (-2.4, .8, 5.4, 1.4), (2.3, -.6, 5.8, 1.5), (.6, 2.2, 4.8, 1.3)): flame(U+x, V+y, 18, h, r, .2)
def recaff():  # 32 x 16 x 36: a red-figure krater on a marble drum, a ladle, a jug and a hydria
    bx(6, 26, 1.4, 14.6, 0, 2.4, MARBLE, b=.4); fluted(16, 8, 2.4, 13, 6.4, MARBLE, 14, taper=.95); bx(8, 24, 1.2, 14.8, 13, 15, WHITE, b=.4)
    with at(tr(16, 8, 15), sc(1, .82, 1)):
        turn([(3.4, 0), (3.8, .8), (2.2, 2), (4.6, 4), (7, 8), (7.9, 13), (8.6, 16.6), (10, 18.6), (10.2, 19.4), (9, 19.4), (8, 17), (7.4, 13)], (0, 0, 0), BLACK, 28); turn([(7.05, 7.4), (7.35, 7.4), (7.55, 8.2), (7.2, 8.2)], (0, 0, 0), CLAY, 28); turn([(8.0, 13.4), (8.4, 13.4), (8.6, 14.8), (8.2, 14.8)], (0, 0, 0), CLAY, 28); turn([(7.6, 16.4), (.1, 16.6)], (0, 0, 0), '#4a1a2c', 20)
    if fine():
        for x, s in ((-3, 1), (3, -1), (0, 1)):  # two youths and a palmette
            v = 8+.82*math.sqrt(max(0, 7.75**2-x*x))+.1; z = 23.3
            if x: 
                for L, r in (([(0, 3), (0, .2)], .62), ([(0, .4), (-s*.8, -1.4), (-s*.6, -3)], .4), ([(0, .4), (s*.7, -1.3), (s*.9, -3)], .4), ([(0, 2.4), (s*1.4, 2), (s*2, 3)], .3)): rod([(16+x+a, v-.1*abs(a)-(.5 if q < -1 else 0)+(q > 1)*.3, z+q) for a, q in L], r, '#d8854a', 5, 1, smooth=False)
                turn([(.1, -.8), (.7, 0), (.1, .8)], (16+x, v+.3, z+4), '#d8854a', 8)
            else: [rod([(16, v, z-2), (16+a, v+.1, z+2.2-abs(a)*.6)], .28, '#d8854a', 5, 1, smooth=False) for a in (-1.4, -.7, 0, .7, 1.4)]
    for s in (-1, 1): rod([(16+s*7, 8, 25), (16+s*11, 8, 25.6), (16+s*11.2, 8, 29.4), (16+s*8.4, 8, 30)], .8, BLACK, 7)
    rod([(19, 9, 30), (20.4, 11, 34.4), (21, 12.6, 35.6), (21.4, 13.6, 34.4)], .4, GILT, 6); pot(3.6, 10.6, 0, 11, BLACK, CLAY, 'hydria'); pot(28.4, 10.6, 0, 12.6)
def kylix(u, v, z, w=True): turn([(1.4, 0), (.45, .6), (.45, 1.5), (2.4, 2.3), (2.7, 3.1), (2.4, 3.1), (.1, 2.3)], (u, v, z), BLACK, 14); rod([(u-3.7, v, z+2.9), (u+3.7, v, z+2.9)], .28, BLACK, 5, 1, smooth=False)
def table():  # 92 x 22 x 21, its top at 16.4
    T = 16.4; bx(1, 91, 1.4, 20.6, T-2, T, WOODL, 'wood', .6); bx(3, 89, 3, 19, T-3.4, T-2, WOOD, 'wood')
    for u in (6, 46, 86):
        for v in (4.6, 17.4): turn([(1, 0), (1.1, 1), (1.7, 2), (1, 3), (1.3, 8), (1.8, 10), (1.2, 11.4), (1.5, T-3.4)], (u, v, 0), WOOD, 8, 'wood')
    for k, u in enumerate((13, 35, 57, 79)):
        kylix(u, 6 if k % 2 else 15.6, T); q = (u+7, 14.6 if k % 2 else 7, T); turn([(2.2, 0), (2.7, .8), (2.3, 1.8), (.1, 2.3)], q, '#c08a4a', 14)
        if fine():
            bx(q[0]-2, q[0]+2, q[1]-.18, q[1]+.18, T+1.9, T+2.35, '#8a5a2a'); bx(q[0]-.18, q[0]+.18, q[1]-2, q[1]+2, T+1.95, T+2.4, '#8a5a2a')
            R.seed(k)
            for i in range(9): a = i*2.4; e = .5*math.sqrt(i); lathe('smooth', [(.1, 0), (.7, .45), (.6, 1), (.05, 1.25)], 6, (u-6+e*math.cos(a), 11+e*1.5*math.sin(a), T+(.7 if i < 4 else 0)), ['#4a2a5a', '#5a3468'][i % 2] if k % 2 else ['#6f7f3a', '#4a5a2a'][i % 2], jit=.08)
    lamp(46, 11, T, 1.1, BRONZE)
def bench():  # 92 x 9 x 9: a couch: turned legs, a red border, a linen mattress, bolsters
    for u in (4, 46, 88):
        for v in (2, 7): turn([(.8, 0), (1.2, 1), (.7, 2), (1.1, 3.6)], (u, v, 0), WOOD, 7, 'wood')
    bx(1, 91, .8, 8.2, 3.4, 5.2, WOODL, 'wood', .3); bx(1.6, 90.4, .6, 8.4, 5.2, 6.4, RED, 'cloth', .3); box('cloth', 1.6, 90.4, .7, 8.3, 6.4, 8, LINEN, .6 if fine() else 0)
    if fine(): beads(3, 89, 5.4, 8.4, .7, 2.6, (LINEN, BLUE))
    for u in (6, 36, 66): box('cloth', u, u+5, 1.2, 7.8, 7.8, 9.8, RED, .8 if fine() else 0)
def isle(k):  # what stands in the sea, at a fifth of its size. The app sinks most of it: the cliffs are its top fifteenth, their foot runs out wide under water
    R.seed(311+k); n = 28 if fine() else 13
    def land(cu, cv, r, h, su=1., sv=1., peak=.0):
        wob = [1+.16*math.sin(2*2*math.pi*i/n+k)+.09*math.sin(5*2*math.pi*i/n+2*k)+R.uniform(-.06, .06) for i in range(n)]
        P = [(3.4, 0, 0), (2.9, .6, 0), (2.3, .8, 0), (1.75, .885, 0), (1.42, .925, 1), (1.3, .94, 1), (1.16, .956, 2), (1.02, .966, 2), (.8, .976, 3), (.55, .985, 2), (.3, .994, 3), (.08, 1., 3)]; C = ['#8c8674', '#b4ab94', '#76803f', '#5f6f38']; V = []; F = []; UV = []; col = []
        if not fine(): P = [P[i] for i in (0, 3, 5, 7, 9, 11)]
        for a, (q, z, c) in enumerate(P): m = 1 if z > .9 else .5; w = 0 if a == 0 else 1; V += [(cu+su*r*q*(1+(wob[(i+a//3) % n]-1)*m)*math.cos(2*math.pi*i/n), cv+sv*r*q*(1+(wob[(i+a//3) % n]-1)*m)*math.sin(2*math.pi*i/n), h*z+w*(z > .93)*r*.05*math.sin(i*2.1+a)) for i in range(n)]; col += [hexc(C[c])*(1+R.uniform(-.1, .1)) for i in range(n)]
        for a in range(len(P)-1): F += [(a*n+i, a*n+(i+1) % n, (a+1)*n+(i+1) % n, (a+1)*n+i) for i in range(n)]
        F.append(tuple((len(P)-1)*n+i for i in range(n)))
        for f in F: UV += [((V[i][0]+V[i][1])*.006, V[i][2]*.006) for i in f]
        V, F, UV = fix(V, F, UV); add('stone', V, F, UV, np.array(col), 0)
    def tree(u, v, z, s, cyp=False): turn([(.02, 0), (1, .5), (1.05, 1.4), (.6, 3.6), (.02, 5)] if cyp else [(.3, 0), (1.5, .8), (1.7, 1.7), (.9, 2.6), (.02, 2.9)], (u, v, z), '#33472a' if cyp else '#54683a', 6) if s == 1 else None
    with at(sc(.2)):
        if k == 0: land(0, 0, 175, 1140, 1.35, .85)
        elif k == 1: land(-70, 10, 110, 1185); land(130, 40, 70, 1105)
        else:
            land(0, 0, 165, 1120, 1.1, 1.); z = 1096; W = '#f4f2ea'  # a white temple on its height
            for i, q in enumerate((0, 6)): bx(-62+i*5, 62-i*5, -40+i*5, 40-i*5, z-14+q*2, z+q, W)
            for u in ((-46, -23, 0, 23, 46) if fine() else (-46, 0, 46)):
                for v in (-26, 26): lathe('smooth', [(5.4, z+6), (4.6, z+44)], 5 if fine() else 4, (u, v, 0), W, jit=0)
            bx(-34, 34, -14, 14, z+6, z+44, '#d8d2c4'); bx(-56, 56, -34, 34, z+44, z+54, W)
            with at(rot('z', math.pi/2)): prism('smooth', [(-38, z+54), (38, z+54), (0, z+72)], -58, 58, 0, '#b0583a', 0)
    if fine() and k < 2:
        for i in range(7): a = i*2.4; q = 9+3.1*i**.8; u, v = q*math.cos(a)*1.1, q*math.sin(a)*.7; tree(u+(-14 if k else 0), v, (222 if k else 219)-.09*q*1.1, 1, i % 2 == 0)

PIECES = {'SHELF': (shelf, 3000, 1400), 'SHELF_B': (lambda: shelf(True), 3000, 1400), 'SHELF_ARCHIVE': (archive, 1900, 1200), 'PAPER_STACK': (paper_stack, 1200, 300), 'BOOKS': (books, 900, 200), 'SCROLL_PILE': (scroll_pile, 1700, 300),
          'LOOSE_A': (loose_a, 140, 20), 'LOOSE_B': (loose_b, 200, 30), 'CRATE': (crate, 1700, 460), 'CANDLES': (candles, 1500, 420), 'BRAZIER': (brazier, 1700, 500), 'RECAFF': (recaff, 2600, 700), 'TABLE': (table, 3000, 950), 'BENCH': (bench, 1500, 330),
          **{f'TOWER_{k}': ((lambda k: lambda: isle(k))(k), 1500, 520) for k in range(3)}}
