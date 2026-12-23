# Pelion's tables: the students' marble desks with their wax diptychs, the helper's little table, the department's naiskos,
# Chiron's table and his rock, the Antikythera mechanism.
from pelion_kit import *

def pedestal(u, v, w, d, z0, z1, band=BLUE):  # a table's marble support: foot, fluted face, a painted band
    bx(u-w/2-.7, u+w/2+.7, v-d/2-.5, v+d/2+.5, z0, z0+1.6, MARBLE, b=.35); bx(u-w/2, u+w/2, v-d/2, v+d/2, z0+1.6, z1-3, SHADE, b=.3); bx(u-w/2-.4, u+w/2+.4, v-d/2-.4, v+d/2+.4, z1-3, z1-1.6, band, b=.2); bx(u-w/2-.9, u+w/2+.9, v-d/2-.7, v+d/2+.7, z1-1.6, z1, MARBLE, b=.35)
    if fine() and z1-z0 > 10:
        n = max(3, int(w/1.9))
        for k in range(n): x = u-w/2+(k+.5)*w/n; bx(x-.5, x+.5, v+d/2-.1, v+d/2+.45, z0+2.2, z1-3.6, WHITE, b=.2)
def leaf_(w, h, k=0, col=AMBER):  # one leaf of a wax diptych, standing at the origin, its face south
    bx(-w/2, w/2, -.55, .35, 0, h, WOOD, 'wood', .25); ring('wood', rect(-w/2, w/2, 0, h), rect(-w/2+1.1, w/2-1.1, 1.1, h-1.1), .2, .95, WOODL); screen(-w/2+1.1, w/2-1.1, 1.1, h-1.1, .55, k, col)
def diptych(u, v, z, w=9.6, h=11.6):  # two leaves standing open in a shallow V
    for s in (-1, 1):
        with at(tr(u+s*w*.5, v, z), rot('z', -s*.2), rot('x', .12)): leaf_(w, h, 0 if s < 0 else 1)
    if fine():
        for q in (3, 8.4): rod([(u-.5, v+.4, z+q), (u, v+1.5, z+q), (u+.5, v+.4, z+q)], .2, RED, 5, 2)
def stylus(u, v, z, rz):
    with at(tr(u, v, z+.35), rot('z', rz)): rod([(-3.4, 0, 0), (2.6, 0, 0)], .28, BRONZE, 6, smooth=False); bx(2.4, 3.8, -.5, .5, -.14, .14, GILT, b=.05)
def abacus(u, v, z):  # a counting board and its pebbles
    bx(u-5, u+5, v-3, v+3, z, z+.7, WOOD, 'wood', .15); 
    for a, b, c, d in ((-5, 5, -3, -2.5), (-5, 5, 2.5, 3), (-5, -4.5, -2.5, 2.5), (4.5, 5, -2.5, 2.5)): bx(u+a, u+b, v+c, v+d, z+.7, z+1.3, WOODL, 'wood')
    if fine():
        for i in range(5):
            for j in range(3): x = u-3.6+i*1.8; lathe('smooth', [(.5, 0), (.55, .25), (.05, .5)], 6, (x+.2*math.sin(i*3+j), v-1.7+j*1.5+.3*math.cos(i*2+j), z+.7), [WHITE, RED, K, BLUE][(i*2+j) % 4], jit=.05)
def table(u0, u1, v0, v1, T, th=2.6): slab(u0, u1, v0, v1, T-th, T); beads(u0+1, u1-1, T-th*.72, v1, 1.1, 3.2); bx(u0+1.4, u1-1.4, v0+1.4, v1-1.4, T-th-1, T-th, SHADE)
def desk():
    T = 20.6; table(1, 63, 2, 22.6, T); pedestal(9, 12.4, 9, 14, 0, T-3.6); pedestal(55, 12.4, 9, 14, 0, T-3.6); bx(13.5, 50.5, 9.4, 11, 8, 11.4, MARBLE, b=.3)
    diptych(25, 7.4, T); sheet(28, 16.6, 13, 8, T, .05, 5); stylus(37.4, 17.4, T, .5); abacus(43.4, 8.6, T); lamp(56.4, 9, T, 1.15)
    if fine(): roll(14, 16.8, T+1, 10, 1., PAPYRUS, .22); roll(11.4, 14, T+1, 9, 1., '#ddcda0', .16, tie=BLUE); sheet(52.6, 17.4, 7, 6, T, -.2, 3); pot(8, 7, T, 7.4)
def lectern():
    T = 20.6; table(1, 43, 2, 22.6, T); pedestal(8, 12.4, 8, 14, 0, T-3.6); pedestal(36, 12.4, 8, 14, 0, T-3.6); bx(12, 32, 9.4, 11, 8, 11.4, MARBLE, b=.3)
    diptych(18, 7.2, T, 8.6, 11); sheet(18, 16.8, 11, 7.6, T, .06, 4); stylus(27.6, 17, T, .5); lamp(38, 8.6, T, 1.1)
    if fine(): roll(32, 16.6, T+1, 8.6, 1., PAPYRUS, .2); pot(6, 7.4, T, 6.4, BLACK, CLAY, 'hydria')
def console():  # 28 x 14 x 20: a helper's marble stand, high enough to write at standing
    T = 15.2; table(3, 25, 1.6, 12.6, T, 2); pedestal(14, 7, 9, 7, 0, T-2.6)
    with at(tr(12.6, 5.6, T), rot('x', .16)): leaf_(11.4, 6.6, 0)
    if fine(): stylus(16, 10.6, T, .25); roll(22, 8.4, T+.8, 5.4, .8, PAPYRUS, 1.2); lathe('smooth', [(.8, 0), (1.1, .4), (1.2, 1.7), (.9, 1.7), (.8, .8)], 10, (5.4, 10.2, T), CLAY)
def pediment(u0, u1, v0, v1, z, h, field=BLUE, boss=GILT):  # a gable: its raking cornice round a painted field
    m = (u0+u1)/2; prism('smooth', [(u0, z), (u1, z), (u1, z+.9), (m, z+h), (u0, z+.9)], v0, v1, .15 if fine() else 0, MARBLE, .01)
    s = h/(u1-u0)*2; k = 2.2 if h > 5 else 1.5; prism('smooth', [(u0+k*2.4, z+k*.7), (u1-k*2.4, z+k*.7), (m, z+h-k*1.1)], v1-.2, v1+.18, 0, field, 0)
    if fine():
        disc(m, v1+.3, z+h*.36, h*.16, .5, boss, 'smooth', 12, .1)
        for u, q in ((u0+.9, z+.9), (m, z+h-.2), (u1-.9, z+.9)): turn([(.5, 0), (.9, .5), (.5, 1.1), (.05, 1.7)], (u, (v0+v1)/2, q), GILT, 7)
def roomcog():  # 32 x 10 x 24: the department's mechanism in a little temple
    bx(1, 31, .6, 9.4, 0, 2.2, MARBLE, b=.35); bx(2.4, 29.6, 1, 7, 2.2, 17, WOOD, 'wood', .4); bx(1.6, 30.4, .8, 8.6, 17, 18.6, MARBLE, b=.3); pediment(1.6, 30.4, .8, 8.4, 18.6, 5.2)
    ring('metal', rect(8, 24, 3.6, 16.2), rect(9.4, 22.6, 4.8, 15), 6.6, 8, '#d8a050'); screen(9.4, 22.6, 4.8, 15, 7.5, 0)
    for u in (4.6, 27.4): fluted(u, 7.6, 2.2, 16.2, 1.25, MARBLE, 8); bx(u-1.7, u+1.7, 5.9, 9.3, 16, 17, WHITE, b=.2)

def lyre(u, v, z):  # a tortoise shell, two horns, seven strings, laid on the table
    with at(tr(u, v, z+1.5), rot('z', .25), rot('x', -1.42)):
        turn([(.1, -1.4), (2.2, -1.1), (3.1, 0), (2.5, .8), (.1, 1.1)], (0, 0, 3), '#7a4c22', 14, ax='v')
        for s in (-1, 1): rod([(s*1.9, 0, 4.4), (s*3.6, 0, 6.6), (s*3.2, .2, 9.4), (s*2.5, -.2, 11.4)], .45, '#e4d6b0', 6)
        rod([(-3.5, 0, 10), (3.5, 0, 10)], .4, GILT, 6, smooth=False)
        if fine(): [rod([(-1.5+k*.5, .7, 3), (-1.5+k*.5, .3, 10)], .09, '#f0e8d0', 4, smooth=False) for k in range(7)]; bx(-1.8, 1.8, 1, 1.5, 2, 2.6, WOODL, 'wood')
def lord_desk():  # 88 x 26 x 22, its top at 17.5
    T = 17.5; slab(1, 87, 1, 25, T-2.8, T, .6); bx(2, 86, 24.9, 25.25, T-2.4, T-1.5, BLUE); bx(2, 86, 24.9, 25.25, T-1.2, T-.6, RED); bx(3, 85, 3, 23, T-4, T-2.8, SHADE)
    if fine(): beads(3, 85, T-2.3, 25.25, .7, 2.4, (WHITE,))
    for u in (14, 74): pedestal(u, 13, 14, 18, 0, T-4, RED)
    bx(21, 67, 10, 12.4, 5, 10, MARBLE, b=.3)
    lyre(12, 19, T); turn([(2.4, 0), (2.6, .6), (1.6, 1.3), (3.2, 3.6), (3.5, 5), (2.8, 5), (2.5, 3.9), (.1, 3.4)], (30, 9, T), BRONZE, 16); rod([(30.4, 9, T+3.6), (32.4, 7.8, T+6)], .55, WOODL, 7, smooth=False)
    if fine(): leaves([(28.4, 9, T+4.4), (30, 10.4, T+4.8), (31.6, 9.6, T+4.6)], 5, .8, OLIVE, LEAF)
    sheet(47, 13, 17, 12, T, .04, 7); roll(58.6, 9, T+1.2, 12, 1.2, PAPYRUS, -.2); lamp(78, 9.6, T, 1.1, BRONZE)
    if fine(): roll(60, 12.6, T+1.1, 11, 1.1, '#ddcda0', -.08, tie=BLUE); roll(59.4, 10.8, T+3, 11, 1.1, PAPYRUS, -.14); stylus(38, 17.6, T, .4); pot(68.6, 8, T, 6.2, BLACK, CLAY); lathe('smooth', [(1.4, 0), (.5, .7), (.5, 1.5), (2.6, 2.4), (2.8, 3.1), (2.5, 3.1), (.1, 2.2)], 14, (24, 17.4, T), BLACK)
def throne():  # 36 x 24 x 40 in u 2..38: the rock at his cave's mouth, behind him
    def f(X):
        x, y, z = X; o = smin(ell(X, (23.5, -3.0, 16), (9.5, 4.6, 22.5)), ell(X, (12.5, -3.2, 9), (8.6, 4.4, 17)), 2.5); o = smin(o, ell(X, (33, -3.4, 5), (5, 4, 10)), 2.)
        o = o+.9*np.sin(x*.5+z*.23)*np.sin(z*.31+y)+.45*np.sin(x*1.3-z*.6)+.7*g_(x-17.4+.12*z, .9); return smax(smax(o, y+.3, .4), -z+0*x, .1)
    g_ = lambda a, w: np.exp(-(a/w)**2)
    rock(f, (1, -10, -.4), (39, .4, 40.4), .5, '#a4acb0', lambda P: (np.abs(np.sin(P[:, 0]*.7)+np.cos(P[:, 2]*.5)) > 1.25) & (P[:, 2] > 12) & (P[:, 1] < -2.6), .16)
    if fine(): leaves([(8, 5, 22), (11, 6.4, 25), (15, 6, 26.4)], 7, 1.2, LEAF, OLIVE); leaves([(27, 6.6, 29), (30, 6.4, 25), (31.6, 6.6, 20)], 7, 1.2, LEAF, OLIVE)

GM = '#d8a050'  # bronze as metal
def cog(u, z, v, r, teeth, d=1., col=GM, a=0.):  # a gear facing south, spoked
    with at(tr(u, v, z), rot('y', a)):
        n = teeth if fine() else 8; prism('metal', gear(r, n, .13), 0, d, 0, col, .02)
        if fine():
            ring('metal', circle(0, 0, r*.78, 16), circle(0, 0, r*.62, 16), d, d+.25, BRONZED); disc(0, d+.3, 0, r*.2, .8, GILT, 'smooth', 10, .1)
            for k in range(4):
                with at(rot('y', math.pi*k/4)): box('metal', -r*.62, r*.62, d, d+.2, -r*.05, r*.05, BRONZED, 0)
def dial(u, z, v, r, a, rays=12, field='#c08c44'):  # a dial of engraved rings, its pointer
    n = 28 if fine() else 12; ring('metal', circle(u, z, r, n), circle(u, z, r*.86, n), v-.3, v+1.1, GM); prism('metal', circle(u, z, r*.88, n)[:-1], v-.4, v+.3, 0, field, .02)
    if fine():
        ring('smooth', circle(u, z, r*.7, n), circle(u, z, r*.66, n), v+.2, v+.5, BRONZED)
        for k in range(rays): 
            with at(tr(u, v, z), rot('y', 2*math.pi*k/rays)): box('smooth', -.16, .16, .2, .5, r*.7, r*.84, BRONZED, 0)
    with at(tr(u, v+.4, z), rot('y', a)): box('smooth', -r*.03-.12, r*.03+.12, 0, .4, -r*.2, r*.74, GILT, 0, jit=0)
def cogitator():  # 164 x 24 x 98: the mechanism
    for i, (a, z0, z1) in enumerate(((0, 0, 3.4), (2, 3.4, 6.6), (4, 6.6, 9.6))): bx(1+a, 163-a, .6, 23.6-a, z0, z1, (MARBLE, WHITE, MARBLE)[i], b=.5)
    bx(8, 156, 1, 14, 9.6, 78, WOOD, 'wood', .6); bx(5, 159, .8, 19, 78, 81, WOODL, 'wood', .6); bx(3.4, 160.6, .8, 20.6, 81, 84.4, WOOD, 'wood', .8)
    if fine(): meander(8, 156, 78.3, 2.4, 19, GILT, .3)
    for u in (9.4, 37, 127, 154.6): fluted(u, 16.4, 9.6, 74.6, 2.7, WOODL, 9, taper=.92); [turn([(2.9, -.8), (3.4, -.4), (3.4, .4), (2.9, .8)], (u, 16.4, q), GM, 14, 'metal') for q in ((13, 40, 72) if fine() else (72,))]; bx(u-3.6, u+3.6, 13.6, 20, 74.6, 78, WOODL, 'wood', .4)
    # the front plate and the great dial
    bx(41, 123, 13.4, 15, 28, 75, '#c89048', 'metal', .4); n = 44 if fine() else 16; U, Z = 82, 51.6
    for r0, r1, v, c in ((21.6, 19.4, 16.6, GM), (18.6, 16.6, 16.2, '#e0b060')): ring('metal', circle(U, Z, r0, n), circle(U, Z, r1, n), 14.6, v, c)
    prism('smooth', circle(U, Z, 16.8, n)[:-1], 14.4, 15.4, 0, BLUE, .02)
    if fine():
        for k in range(36):
            with at(tr(U, 16.4, Z), rot('y', 2*math.pi*k/36)): box('smooth', -.2, .2, 0, .5, 19.7, 21.2 if k % 3 else 23, BRONZED if k % 3 else GILT, 0, jit=0)
        for k in range(24): a = k*2.4+.4; q = 5+10.6*((k*.618) % 1); disc(U+q*math.cos(a), 15.5, Z+q*math.sin(a), .32+.16*(k % 3), .3, '#fff0c0', 'smooth', 5, 0)  # the stars
    for a, l, w, bead, br in ((.9, 17.4, .55, '#ffcf6a', 2.0), (-2.1, 14, .4, '#e8ecf0', 1.6), (2.6, 11.4, .35, RED, .9), (-.7, 9.4, .35, '#8fc46a', .8)):  # the sun's pointer, the moon's, two wanderers'
        with at(tr(U, 16.2, Z), rot('y', a)):
            box('smooth', -w, w, 0, .5, -3, l, GILT, 0, jit=0)
            with ext(e=.35 if br > 1.5 else 0): turn([(.1, -br*.8), (br*.8, -br*.4), (br, 0), (br*.8, br*.5), (.1, br*.8)], (0, .9, l), bead, 12, ax='v')
    turn([(3.4, -.4), (3.4, .8), (2, 1.6), (.1, 2)], (U, 16.4, Z), GILT, 16, ax='v')
    dial(51.6, 65, 15.2, 7, .7); dial(51.6, 42, 15.2, 7, -1.9, 8); 
    for u, z in ((112.4, 65), (112.4, 42)):  # the tablets the app writes on, in their bronze frames
        ring('metal', rect(u-8.4, u+8.4, z-8, z+8), rect(u-7, u+7, z-6.6, z+6.6), 14.8, 16.8, GM); screen(u-7, u+7, z-6.6, z+6.6, 16, 1 if z > 50 else 0)
    # the engraved instructions under it, seven beads for the wanderers
    ring('metal', rect(43, 121, 10.6, 25), rect(45, 119, 12.4, 23.2), 13.8, 16.4, GM); screen(45, 119, 12.4, 23.2, 15.6, 0)
    for k in range(7): turn([(.2, -.6), (1.1, -.3), (1.2, .2), (.7, .8), (.1, 1)], (64+k*6, 15.2, 26.6), ['#e8ecf0', '#8fc46a', '#f4d088', '#ffcf6a', RED, '#c89a5a', '#5a7aa8'][k], 9, ax='v')
    # the open side: the gear train
    bx(13, 33.6, 13.6, 14.4, 12, 74, '#2a1c12', 'wood')
    for u, z, r, t, v, a in ((23.2, 60.4, 9.6, 34, 14.6, .1), (18.6, 44.6, 5.4, 18, 15.4, .2), (28, 40.4, 5, 16, 14.7, 0), (22.4, 26, 8.6, 30, 14.6, .15), (30, 51, 3, 10, 16.2, .1), (17.6, 34.4, 3.2, 12, 16.2, 0)): cog(u, z, v, r, t, 1., GM if r > 5.2 else '#b87a34', a)
    # the plain side: the crank's wheel, a winding key
    bx(130.6, 151.2, 13.8, 14.8, 12, 74, WOODL, 'wood', .3); ring('metal', circle(141, 54, 7.6, 20), circle(141, 54, 6, 20), 17, 18.6, GM); disc(141, 16.6, 54, 1.7, 5, GM, 'metal', 10, .2)
    for k in range(2 if not fine() else 3):
        with at(tr(141, 17.4, 54), rot('y', math.pi*k/3)): box('metal', -6.4, 6.4, 0, .9, -.5, .5, GM, 0)
    cyl('wood', (145.2, 20, 58.2), .8, 4, 8, .2, WOODD, 'v'); dial(141, 31, 15, 6, .4, 8)
    # on top: the moon's ball in its ring, two incense burners
    turn([(7, 84.4), (7, 85.4), (3, 86.6), (2, 88)], (82, 10, 0), GM, 18, 'metal'); ring('metal', circle(82, 92.2, 5.6, 24 if fine() else 10), circle(82, 92.2, 4.6, 24 if fine() else 10), 9.2, 10.8, GM)
    turn([(.1, -3.7), (2.6, -2.6), (3.7, 0), (2.6, 2.6), (.1, 3.7)], (82, 10, 92.2), '#dfe4e8', 18)
    for u in (56, 108):
        turn([(3.4, 84.4), (1.2, 85.8), (1, 87.4), (3.2, 89.4), (3.6, 91.4), (3, 91.4), (2.6, 90.6), (.1, 90.4)], (u, 10, 0), GM, 14, 'metal')
        with ext(e=.55): turn([(2.4, 90.4), (1.6, 91.6), (.1, 92)], (u, 10, 0), '#ff8a3a', 10)

PIECES = {'desk': (desk, 3000, 950), 'lectern': (lectern, 2400, 850), 'console': (console, 1300, 330), 'roomcog': (roomcog, 1800, 560),
          'LORD_DESK': (lord_desk, 3300, 900), 'THRONE': (throne, 2000, 900), 'COGITATOR': (cogitator, 7600, 3200)}
