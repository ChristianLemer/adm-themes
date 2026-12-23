# Breaking Bad's workstations, Heisenberg's desk and chair, the reactor line: white doors, steel tops, blue glass.
from breakingbad_kit import *

def cupboard(a, b, T, v1=20.6, doors=2, far=False, z0=2.4):  # a white base unit on a dark kick, its doors south
    box('smooth', a, b, 3, v1, z0, T-1.4, PANEL, 0 if far else .4, jit=.01); bx(a+.8, b-.8, 4, v1-1.2, 0, z0, IRON)
    w = (b-a)/doors
    for k in range(doors):
        u = a+k*w; box('smooth', u+.5, u+w-.5, v1-.2, v1+.7, z0+.6, T-2, WHITE, 0 if far else .25, jit=.01)
        if not far: tube('smooth', [(u+w/2-1.7, v1+.6, T-4), (u+w/2-1.7, v1+1.6, T-4), (u+w/2+1.7, v1+1.6, T-4), (u+w/2+1.7, v1+.6, T-4)], .3, 5, STEELD, smooth=False)
def worktop(u0, u1, v0, v1, T, far=False): box('smooth', u0, u1, v0, v1, T-1.5, T, CHROME, 0 if far else .45, jit=.01)
def monitor(u, v, z, w, h, k=0, far=False):  # a flat dark screen on its foot, its face at v + 2
    if not far: lathe('smooth', [(3.2, 0), (3.2, .4), (.8, .9), (.6, 4)], 12, (u, v, z), STEEL)
    else: bx(u-2, u+2, v-1.5, v+1.5, z, z+.6, STEEL)
    bx(u-.8, u+.8, v-.9, v+.2, z+.6, z+5, STEEL)
    box('smooth', u-w/2, u+w/2, v-.4, v+1.3, z+3, z+3+h, K, 0 if far else .4, jit=0)
    screen(u-w/2+1, u+w/2-1, z+4, z+2+h, v+1.9, k, rim=.7, frame=K)
def stand(u, v, z, h=17, far=False):  # a retort stand, a round flask in its clamp over a burner
    box('smooth', u-2.6, u+2.6, v-3.4, v+3.4, z, z+.7, STEELD, 0 if far else .2); tube('smooth', [(u, v-2.4, z+.5), (u, v-2.4, z+h)], .35, 5 if far else 7, CHROME, smooth=False)
    tube('smooth', [(u, v-2.4, z+h*.72), (u, v+.8, z+h*.72)], .3, 5, STEELD, smooth=False)
    with ext(e=.2): sdf_ball(u, v+1.2, z+h*.52, 2.3, LIQ, far)
    lathe('smooth', [(.7, 0), (.7, 3.2), (1, 3.5)], 6 if far else 10, (u, v+1.2, z+h*.52+2.1), ICE)
def sdf_ball(u, v, z, r, col, far=False):
    n = 4 if far else 7; lathe('smooth', [(max(.04, r*math.sin(math.pi*k/n)), -r*math.cos(math.pi*k/n)) for k in range(n+1)], 7 if far else 14, (u, v, z), col, jit=0)
def tablet(u, v, z, far=False):  # the batch sheet on its little easel
    with at(tr(u, v, z), rot('x', .28)):
        box('smooth', -2.8, 2.8, -.4, .3, 0, 8, K, 0 if far else .2, jit=0); bx(-2.3, 2.3, .3, .5, .6, 7, PAPER)
        if not far:
            box('smooth', -1.1, 1.1, .3, 1, 6.9, 8.4, STEEL, .15)
            for i in range(4): bx(-1.7, 1.7-(i % 2), .5, .62, 1.6+i*1.2, 2+i*1.2, IRON)

def desk(lectern=False, far=False):
    W, T = (44, 21) if lectern else (64, 21); pw = 11 if lectern else 15
    worktop(.6, W-.6, 1.2, 22.6, T, far); cupboard(2, 2+pw, T, far=far, doors=1 if lectern else 2); cupboard(W-pw-2, W-2, T, far=far, doors=1 if lectern else 2)
    bx(2+pw, W-pw-2, 3.4, 4.2, 5, T-1.5, PANEL)
    bx(1.2, W-1.2, 1.2, 2, T, T+2.2, WHITE)  # the splashback
    m = 16 if lectern else 25; monitor(m, 5, T, 17 if lectern else 19, 12, 0, far)
    keyboard(m-6.5, m+6.5, 13.4, 18.6, T, 5 if far else 10, 2 if far else 4, STEEL, K)
    if not lectern: tablet(8, 6, T, far)
    flask(31 if lectern else 43, 8, T, 10, LIQ, far); stand(38.5 if lectern else 56, 8.5, T, 18, far)
    if far: return
    paper(33 if lectern else 46, 17, 7, 5.6, T, .12, 3); beaker(39 if lectern else 53.6, 17.4, T, 1.7, 4); cyl('smooth', (5 if lectern else 8, 16.4, T+1.9), 1.7, 3.8, 12, .3, GREEN); cyl('smooth', (5 if lectern else 8, 16.4, T+3.82), 1.3, .2, 10, 0, '#2a1a10')
    if not lectern: beaker(49, 6, T, 1.5, 3.6, YELLOW)

def console(far=False):  # 28 x 14 x 20: Gale's station, a bench to stand at
    T = 15.2; cupboard(3, 25, T, 11.4, 2, far, 1.4); worktop(2, 26, 1.6, 12.6, T, far)
    box('smooth', 5.6, 20.4, 3, 7, T, 21.9, STEEL, 0 if far else .5, jit=.01); screen(7.2, 18.8, T+1.6, 21, 7.7, 0, rim=.7, frame=K)
    if not far:
        for i in range(3): lit(8+i*1.6, 8.9+i*1.6, 7, 7.4, T+.4, T+.9, [GREEN, YELLOW, RED][i], .5)
        beaker(23, 9, T, 1, 2.8)

def roomcog(far=False):  # 32 x 10 x 24: the department's terminal under its hazard plate
    for u in (4, 25): bx(u, u+3, 2, 7, 0, 2, IRON)
    box('smooth', 1.6, 30.4, 1, 8, 2, 18.4, STEEL, 0 if far else .6, jit=.01); screen(9, 23, 7.4, 16.6, 8.9, 0, rim=1, frame=K)
    for u in (3.4, 25): box('smooth', u, u+3.8, 7.6, 8.5, 7.6, 16.4, CHROME, 0 if far else .3); bx(u+1.1, u+2.7, 8.5, 8.7, 9.4, 14.6, STEELD)
    for u in (3.4, 10.6, 17.2, 23.6): bx(u, u+4.8, 7.8, 8.4, 3.4, 5, STEELD)
    bx(15, 17, 3.4, 5, 18.4, 20, IRON)
    if far: bx(8, 24, 3, 5, 19.6, 23.6, YELLOW)
    else: box('smooth', 7.4, 24.6, 2.8, 4.8, 19.4, 23.8, K, .3); stripes(8, 24, 20, 23.2, 5.2, 4)

def lord_desk(far=False):  # 88 x 20 x 22 (the app hangs SEAL at v 20), top 17.5: white doors, the bromine tile in its middle
    T = 17.5; worktop(1, 87, 1, 19.8, T, far); cupboard(3, 28, T, 17.4, 2, far); cupboard(60, 85, T, 17.4, 2, far)
    box('smooth', 28, 60, 15.8, 17.4, 2.4, T-1.4, WHITE, 0 if far else .4, jit=.01); bx(30, 58, 15, 16.6, 0, 2.4, IRON)
    box('smooth', 35, 53, 17.2, 18, 3.8, 15.2, STEEL, 0 if far else .3); tile(44, 9.5, 17.9, 9.6, 'Br', '35', far)
    box('smooth', 12, 27, 5, 15, T, T+.7, K, 0 if far else .3, jit=0)  # an open laptop, its face to the chair
    if not far: bx(13.2, 25.8, 6, 11.4, T+.7, T+.95, '#59636a')
    with at(tr(19.5, 15, T+.7), rot('x', -.28)): box('smooth', -7.5, 7.5, -.4, .4, 0, 3.6, K, 0, jit=0)
    # the tray of blue crystal, the scale, the papers, the hat's own corner left clear
    box('smooth', 60, 76, 7, 18, T, T+.7, CHROME, 0 if far else .25)
    for a, b, c, d in ((60, 76, 7, 7.6), (60, 76, 17.4, 18), (60, 60.6, 7.6, 17.4), (75.4, 76, 7.6, 17.4)): bx(a, b, c, d, T+.7, T+1.7, CHROME)
    crystals(68, 12.5, T+.7, 6.4, 3.8, 9 if far else 26)
    paper(44, 11.6, 9, 11, T, .06, 0 if far else 5)
    if far: return
    paper(54, 13, 8, 10, T, -.14, 4); beaker(81, 8, T, 1.8, 4); flask(81, 15, T, 5.8)
    cyl('smooth', (35, 8, T+1.8), 1.7, 3.6, 12, .3, WHITE); cyl('smooth', (35, 8, T+3.65), 1.3, .2, 10, 0, '#2a1a10')
    box('smooth', 33.6, 36, 14, 19, T, T+.8, K, .25)  # the other phone
def crystals(u, v, z, du, dv, n):
    R.seed(99)
    for k in range(n):
        a, q = k*2.39996, math.sqrt((k+.5)/n); h = R.uniform(1.1, 2.9)*(1.25-q*.7); r = R.uniform(.7, 1.3)
        with at(tr(u+du*q*math.cos(a), v+dv*q*math.sin(a), z), rot('y', R.uniform(-.5, .5)), rot('x', R.uniform(-.5, .5))), ext(e=.16): lathe('smooth', [(r, -.2), (r*.9, h*.6), (.1, h)], 4, (0, 0, 0), LIQ if k % 3 else '#9adcff', jit=.12)

def throne(far=False):  # 36 x 24 x 40 in u 2..38, seat z 12, its front short of the shins (v 16): a grey office chair
    for k in range(5):
        a = math.pi/2+2*math.pi*k/5; x, y = 20+10.6*math.cos(a), 8+7.6*math.sin(a)
        tube('smooth', [(20, 8, 4), (x, y, 2.4)], 1, 5 if far else 7, STEEL, smooth=False); cyl('smooth', (x, y, 1.3), 1.3, 1.6, 6 if far else 10, .3, K, 'u')
    cyl('smooth', (20, 8, 6), 1.9, 5, 8 if far else 12, .4, STEELD); b = 0 if far else 1.3; s_ = 1 if far else 3
    box('leather', 9, 31, 1, 15.6, 8.4, 12, '#59636a', b, seg=s_, jit=.02); box('leather', 9, 31, -.2, 3.8, 13.4, 39, '#59636a', b, seg=s_, jit=.02); box('smooth', 13, 27, -1, .1, 11, 34, K, 0 if far else .5)
    if not far:
        for z in (20, 26.4, 32.6): tube('leather', [(9.8, 3.9, z), (20, 4.15, z), (30.2, 3.9, z)], .22, 4, IRON)
    for s in (-1, 1):
        u = 20+s*13; box('smooth', u-1.7, u+1.7, 2, 14.4, 18, 19.8, K, 0 if far else .6); tube('smooth', [(20+s*10, 8, 10), (u, 8, 11), (u, 8, 18)], .9, 5 if far else 8, STEEL, n=2 if far else 4)

def valve(u, v, z, r, col=RED, far=False):  # a hand wheel facing south
    n = 8 if far else 14; ring('smooth', circle(u, z, r, n), circle(u, z, r*.72, n), v, v+.8, col); cyl('smooth', (u, v-.4, z), r*.2, 2.4, 8, 0, STEEL, 'v')
    if not far:
        for k in range(3):
            with at(tr(u, v+.4, z), rot('y', math.pi*k/3)): box('smooth', -r*.8, r*.8, -.22, .22, -.3, .3, col, 0)
def tank(u, far=False, s=1):  # an upright reactor: its dome, bands, portholes, legs
    n = 14 if far else 28
    lathe('smooth', [(8, 6), (11, 9), (11.2, 12), (11.2, 74), (10.4, 79), (7.4, 83), (2.6, 85), (2.6, 89), (3.6, 89.2), (3.6, 90.4)], n, (u, 12.4, 0), CHROME, jit=.01)
    for z in (14, 34, 54, 73): lathe('smooth', [(11.2, -.8), (11.8, -.6), (11.8, .6), (11.2, .8)], n, (u, 12.4, z), STEELD)
    for k in range(3): a = .5+k*2*math.pi/3; bx(u+8.6*math.cos(a)-1.2, u+8.6*math.cos(a)+1.2, 12.4+8.6*math.sin(a)-1.2, 12.4+8.6*math.sin(a)+1.2, 3, 12, IRON)
    for z in (44, 64):  # lit from inside, the batch behind them
        cyl('smooth', (u, 22.8, z), 4.6, 2.4, 10 if far else 18, .4, STEELD, 'v')
        with ext(e=.4): disc(u, 24, z, 3.3, .5, LIQ, 'smooth', 10 if far else 18, 0)
        if not far:
            for k in range(8): a = 2*math.pi*k/8; lathe('smooth', [(.4, 0), (.25, .4)], 6, (u+4*math.cos(a), 23.9, z+4*math.sin(a)), CHROME, 'v')
    with ext(e=.3): tube('smooth', [(u+s*7.4, 21.6, 18), (u+s*7.4, 21.6, 30)], .7, 5 if far else 8, LIQ, smooth=False)
    if not far:
        for z in (17, 31): cyl('smooth', (u+s*7.4, 21.4, z), 1.1, 1.6, 10, .2, IRON)
    valve(u-s*3, 23.6, 24, 3.4, far=far)
def dial(u, z, v, r, a, far=False):
    n = 8 if far else 14; ring('smooth', circle(u, z, r, n), circle(u, z, r*.8, n), v-.3, v+.8, STEELD); prism('smooth', circle(u, z, r*.84, n)[:-1], v-.4, v+.2, 0, '#fbfbf6', .01)
    with at(tr(u, v+.3, z), rot('y', a)): box('smooth', -.2, .2, 0, .25, -.3, r*.68, RED, 0, jit=0)
def cogitator(far=False):  # 164 x 24 x 98: two reactors, the control wall between them, the line overhead
    box('smooth', 1, 163, 1, 23.6, 0, 3, STEELD, 0 if far else .5); bx(26, 138, 23.6, 24, .4, 2.6, YELLOW) if far else stripes(26, 138, .4, 2.6, 24, 6)
    tank(14, far); tank(150, far, -1)
    box('smooth', 28, 136, 2, 15, 3, 72, CHROME, 0 if far else .8, jit=.01); box('smooth', 27, 137, 1.6, 15.8, 72, 75, STEELD, 0 if far else .5)
    # the three screens
    box('smooth', 60, 104, 14, 16.6, 30, 69, K, 0 if far else .6, jit=0); screen(63, 101, 33, 66, 17.8, 1, rim=1, frame=K)
    for u0, u1, k in ((33, 55, 0), (109, 131, 1)): box('smooth', u0, u1, 14, 16, 46, 68, K, 0 if far else .5, jit=0); screen(u0+2, u1-2, 48, 66, 17, k, rim=.7, frame=K)
    for u0, u1 in ((33, 55), (109, 131)):  # white doors under them, dials over the doors
        box('smooth', u0, u1, 14.4, 15.8, 6, 29, WHITE, 0 if far else .4, jit=.01)
        if not far: tube('smooth', [(u1-3, 15.8, 14), (u1-3, 17.2, 14), (u1-3, 17.2, 22), (u1-3, 15.8, 22)], .4, 6, STEELD, smooth=False)
        for i in range(3): dial(u0+4+i*7, 37.5, 15.4, 3, (.8, -.4, .2)[i], far)
    # the desk of keys under the great screen
    box('smooth', 58, 106, 14, 20.4, 3, 20, PANEL, 0 if far else .6, jit=.01)
    with at(tr(82, 18.4, 21.6), rot('x', -.3)):
        box('smooth', -25, 25, -3.8, 3.8, -1, 1, STEEL, 0 if far else .4)
        for i in range(7 if far else 18):
            u = -22+i*44/(6 if far else 17); bx(u-.8, u+.8, .6, 2.4, 1, 1.8, [WHITE, WHITE, RED, YELLOW, GREEN, WHITE][i % 6])
            if not far and i % 3 == 0: cyl('smooth', (u, -1.7, 1.9), .4, 2, 6, 0, CHROME)
    if not far:
        for u0 in (62, 87): 
            for k in range(4): bx(u0, u0+15, 20.4, 20.8, 7+k*2.4, 8+k*2.4, STEELD)
    # the line: from each reactor's neck over the wall into a condenser, blue where the batch runs
    for u, s in ((14, 1), (150, -1)):
        tube('smooth', [(u, 12.4, 89), (u, 12.4, 94), (u+s*4, 12.4, 95.4), (u+s*30, 12.4, 95.4), (u+s*34, 12.4, 94), (u+s*34, 12.4, 74)], 1.7, 6 if far else 12, STEEL, n=1 if far else 4)
        if not far:
            for q in (12, 22): cyl('smooth', (u+s*q, 12.4, 95.4), 2.3, 1.2, 14, .2, STEELD, 'u')
        with ext(e=.28): tube('smooth', [(u+s*10, 14, 78), (u+s*16, 12, 80), (u+s*24, 9, 78), (u+s*24, 9, 74)], .8, 5 if far else 8, LIQ, n=2 if far else 5)
    lathe('smooth', [(5.4, 75), (6, 76), (6, 90), (4.4, 93), (1.6, 94), (1.6, 97.6)], 10 if far else 20, (82, 9, 0), CHROME)
    for z in (78, 88): lathe('smooth', [(6, -.5), (6.5, 0), (6, .5)], 10 if far else 20, (82, 9, z), STEELD)
    if not far:
        for u in (45, 119): lit(u-1.4, u+1.4, 7, 9.8, 75, 77.8, YELLOW, .5, .6)

PIECES = {'desk': (desk, 3600, 1100), 'lectern': (lambda: desk(True), 3300, 900), 'console': (console, 1200, 350), 'roomcog': (roomcog, 1500, 500),
          'LORD_DESK': (lord_desk, 4200, 1100), 'THRONE': (throne, 2600, 720), 'COGITATOR': (cogitator, 12000, 5300)}
FARS = {'desk': lambda: desk(far=True), 'lectern': lambda: desk(True, True), 'console': lambda: console(True), 'roomcog': lambda: roomcog(True),
        'LORD_DESK': lambda: lord_desk(True), 'THRONE': lambda: throne(True), 'COGITATOR': lambda: cogitator(True)}
