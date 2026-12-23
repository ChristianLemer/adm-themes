# Head Office's workstations, the manager's desk and chair, the server row with its wall of dashboards.
from workplace_kit import *

def pedestal(a, b, T, far=False, v1=20.4):  # three drawers under the top
    box('smooth', a, b, 4, v1, 1, T-1.6, GREY, b_(far, .4), jit=.01); bx(a+.8, b-.8, 5, v1-1, 0, 1, INK); n = (T-3.4)/3
    for k in range(3):
        z = 1.5+k*n; box('smooth', a+.5, b-.5, v1-.2, v1+.6, z, z+n-.5, ALU, b_(far, .2), jit=.01)
        if not far: box('smooth', (a+b)/2-2, (a+b)/2+2, v1+.6, v1+1.2, z+n-2, z+n-1.4, GREYD, .15)
def desk(lectern=False, far=False):
    W, T = (44, 21) if lectern else (64, 21); pw = 11 if lectern else 14; m = 19 if lectern else 25
    box('smooth', .6, W-.6, 2.2, 23, T-1.5, T, TOP, b_(far, .45), jit=.01); bx(1, W-1, 22.4, 23.1, T-1.4, T-.3, EDGE)
    pedestal(W-pw-2, W-2, T, far); bx(4, W-pw-2, 4, 4.7, 6, T-1.5, GREY)
    for v in (4, 20): box('smooth', 2, 3.6, v-.8, v+.8, .6, T-1.4, ALU, b_(far, .25))
    box('smooth', 1.6, 4, 2.6, 22, 0, .9, ALU, b_(far, .3))
    # the partition behind it: blue felt in a pale frame, a strip of glass on top
    box('smooth', .2, W-.2, .2, 2.2, 6, 35, ALU, b_(far, .4), jit=.01); bx(1.4, W-1.4, 1.6, 2.45, T+.2, 33.6, FELT) if far else box('cloth', 1.4, W-1.4, 1.6, 2.5, T+.2, 33.6, FELT, .2, jit=.02)
    bx(1, W-1, .8, 1.5, 35, 38, '#b7d3e2'); bx(.6, W-.6, .6, 1.7, 38, 38.7, ALU)
    monitor(m, 5.4, T, 17 if lectern else 20, 11.6, 0, far); keyboard(m-6.5, m+6.5, 13.6, 18.4, T, 5 if far else 10, 2 if far else 4, ALU, '#f4f5f6')
    if not far: mouse(m+9.4, 16, T)
    mug(6 if lectern else 8, 16.6, T, '#ffffff', far)
    if not lectern: phone(46.5, 8.4, T, far); binder(56, 4.4, T, 2.8, 7, 9.6, NAVY, far); binder(59, 4.4, T, 2.8, 7, 9.6, ACC, far)
    else: binder(36, 4.4, T, 2.8, 6.4, 9, NAVY, far)
    if far: return
    paper(37 if lectern else 47, 17.4, 6.4, 8, T, .06, 4)
    if not lectern: paper(56, 17, 6.4, 8, T, -.08, 5); cyl('smooth', (5.6, 7, T+1.7), 1.3, 3.4, 12, .2, NAVY); [cyl('smooth', (5+i*.6, 6.8+(i % 2)*.6, T+4), .2, 4, 5, 0, (RED, ACC, INK)[i]) for i in range(3)]
    for k, c in enumerate(('#ffe27a', '#ffffff', '#bfe0c4')): bx((W-11 if not lectern else 3.4)+k*3.1, (W-11 if not lectern else 3.4)+2.5+k*3.1, 2.4, 2.75, 29.6-(k % 2)*.5, 32.1-(k % 2)*.5, c)  # notes pinned to the felt

def console(far=False):  # 28 x 14 x 20: a helper's small table to stand at, a laptop
    T = 15.4; box('smooth', 2, 26, 1.6, 12.6, T-1.2, T, TOP, b_(far, .35), jit=.01)
    for u in (4, 23): box('smooth', u, u+1.2, 3, 11.4, 0, T-1.2, ALU, b_(far, .25))
    bx(5, 23, 3, 3.6, 7, T-1.2, GREY)
    box('smooth', 8.4, 19.6, 5.4, 11, T, T+.6, ALU, b_(far, .2), jit=0)
    if not far: bx(9.4, 18.6, 6.6, 9.6, T+.6, T+.75, INK)
    with at(tr(14, 5.4, T+.6), rot('x', .16)): box('smooth', -5.6, 5.6, -.45, .35, 0, 5.9, ALU, b_(far, .2), jit=0); screen(-4.9, 4.9, .6, 5.3, .85, 0, SCRW, .4, INK)
    if not far: paper(23, 8, 2.8, 5, T, 0, 2)

def roomcog(far=False):  # 32 x 10 x 24: a cabinet to stand at, the department's shared screen on it
    T = 15.6; box('smooth', 1.4, 30.6, 1, 8.4, 1, T-1, GREY, b_(far, .4), jit=.01); bx(2.4, 29.6, 2, 7.6, 0, 1, INK); box('smooth', .8, 31.2, .8, 9, T-1, T, TOP, b_(far, .25), jit=.01)
    for u in (2, 16.4):
        for a, b in ((1.6, 9.4), (9.9, T-1.4)): box('smooth', u, u+13.6, 8.2, 8.9, a, b, ALU, b_(far, .2), jit=.01); bx(u+5.2, u+8.4, 8.9, 9.3, b-1.7, b-1.1, GREYD)
    box('smooth', 12.4, 19.6, 2.8, 6.6, T, T+.4, ALU, 0); box('smooth', 15.2, 16.8, 4, 4.8, T+.4, T+3, ALU, 0)
    box('smooth', 7.4, 24.6, 4.2, 5.8, T+1.4, 25.8, INK, b_(far, .3), jit=0); screen(8.2, 23.8, T+2.2, 25, 6.4, 0, SCRW, .5, INK)

def lord_desk(far=False):  # 88 x 20 x 22 (the app hangs SEAL at v 20), top 17.5: walnut, a glass award, a leather pad, a laptop, a folder to sign
    T = 17.5; box('wood', 1, 87, 1, 19.8, T-1.8, T, WAL, b_(far, .5), jit=.03); bx(1.6, 86.4, 1.6, 19.4, T-2.4, T-1.8, BRASS)
    for a, b in ((3, 26), (62, 85)): box('wood', a, b, 3, 19, 1, T-2.4, WAL, b_(far, .4), jit=.03); bx(a+1, b-1, 4, 18, 0, 1, INK)
    box('wood', 26, 62, 16, 17.8, 2, T-2.4, WALD, b_(far, .3), jit=.03)
    for u0, u1 in ((5, 24), (29, 43.4), (44.6, 59), (64, 83)):
        v = 19 if u0 < 26 or u0 > 60 else 17.8; ring('wood', rect(u0, u1, 3, T-4.2), rect(u0+1, u1-1, 4, T-5.2), v-.2, v+.7, WALD)
    box('leather', 33, 57, 3, 13, T, T+.35, INK, 0, jit=0); paper(45, 8, 8, 9, T+.35, .03, 0 if far else 5)
    box('smooth', 12, 27, 6, 16, T, T+.7, ALU, b_(far, .3), jit=0)
    with at(tr(19.5, 16, T+.7), rot('x', -.28)): box('smooth', -7.5, 7.5, -.4, .4, 0, 3.4, ALU, 0, jit=0)
    award(32.4, 15, T); box('smooth', 38, 54, 16, 19, T, T+2.4, BRASS, b_(far, .3)); bx(39, 53, 19, 19.25, T+.5, T+1.9, INK)  # the nameplate, its name left blank
    phone(66, 8, T, far); binder_flat(77, 13, T, NAVY, far); mug(31, 6, T, '#ffffff', far)
    if far: return
    pot(83.4, 5, T, 1.7, 2.2); leafy(83.4, 5, T+1.6, 2.2, 2.6, 9)
def award(u, v, z):  # a glass award on its plinth, 4 wide, 6 high
    with at(tr(u, v, z), np.diag([.5, .5, .34, 1]), tr(-6, -1.5, 0)):
        bx(2.6, 9.4, .3, 2.7, 0, 3, INK); bx(3.6, 8.4, 2.7, 2.85, .9, 2.1, BRASS)
        with ext(e=.12): prism('smooth', [(3.6, 3), (8.4, 3), (9.6, 13), (6, 18.6), (2.4, 13)], .9, 2.2, 0, '#8fc4ea', .01)
        prism('smooth', [(6, 14.4), (7.6, 11.6), (6, 8.8), (4.4, 11.6)], 2.2, 2.5, 0, '#ffffff', 0)
def binder_flat(u, v, z, col, far=False):
    with at(tr(u, v, z), rot('z', .08)): box('smooth', -5, 5, -4, 4, 0, 1.2, col, b_(far, .25), jit=.02); bx(-3, 3, -1.6, 1.4, 1.2, 1.35, PAPER)

def throne(far=False):  # 36 x 24 x 40 in u 2..38, seat z 12, its front short of the shins (v 16): the manager's high leather chair
    for k in range(5):
        a = math.pi/2+2*math.pi*k/5; x, y = 20+10.6*math.cos(a), 8+7.6*math.sin(a)
        tube('smooth', [(20, 8, 4), (x, y, 2.4)], 1, 5 if far else 7, ALU, smooth=False); cyl('smooth', (x, y, 1.3), 1.3, 1.6, 6 if far else 10, .3, INK, 'u')
    cyl('smooth', (20, 8, 6), 1.9, 5, 8 if far else 12, .4, GREYD); s_ = 1 if far else 3; C = '#30333a'
    box('leather', 8, 32, 1, 15.6, 8.2, 12, C, b_(far, 1.5), seg=s_, jit=.02)
    for z0, z1, w in ((12.6, 21, 11.4), (20.6, 29.4, 11.8), (29, 39.4, 10)): box('leather', 20-w, 20+w, 0, 4, z0, z1, C, b_(far, 1.6), seg=s_, jit=.02)
    box('smooth', 11, 29, -.8, .4, 11, 36, INK, b_(far, .6), jit=0)
    for s in (-1, 1):
        u = 20+s*13; box('leather', u-1.8, u+1.8, 2, 14.4, 17.8, 19.8, C, b_(far, .8)); tube('smooth', [(20+s*10, 8, 10), (u, 8, 11), (u, 8, 18)], .9, 5 if far else 8, ALU, n=2 if far else 4)

def rack(u0, u1, far=False, seed=0):  # a cabinet of servers behind its glass door
    R.seed(70+seed); w = u1-u0; box('smooth', u0, u1, 2, 18, 2, 88, INK, b_(far, .5), jit=0); bx(u0+1, u1-1, 3, 17, 0, 2, '#14171c'); n = 7 if far else 13; h = 80/n
    for k in range(n):
        z = 5+k*h; t = R.random(); box('smooth', u0+1.8, u1-1.8, 17, 19, z, z+h-.9, '#454d58' if t < .6 else '#5b6572', b_(far, .15), jit=.04)
        if far: lit(u0+3, u0+6, 19, 19.2, z+h*.3, z+h*.6, ACC if k % 3 else GREEN, .5); continue
        for j in range(4): lit(u0+2.8+j*1.5, u0+3.6+j*1.5, 19, 19.25, z+h*.42, z+h*.42+.8, [GREEN, GREEN, SCRW, ACC, YELLOW][R.randrange(5)], .55)
        if t < .6:
            for j in range(4): bx(u0+w*.5+j*(w*.5-3)/4, u0+w*.5+j*(w*.5-3)/4+(w*.5-3)/4-.6, 19, 19.35, z+1, z+h-1.9, '#2b3038')
        else: bx(u0+w*.5, u1-3, 19, 19.3, z+h*.3, z+h*.38, '#8793a1'); bx(u0+w*.5, u1-3, 19, 19.3, z+h*.52, z+h*.6, '#8793a1')
    ring('smooth', rect(u0+.4, u1-.4, 3, 87.4), rect(u0+1.5, u1-1.5, 4.2, 86.2), 18, 20.6, GREYD); box('smooth', u1-2.6, u1-1.7, 20.4, 21.6, 40, 50, ALU, b_(far, .2))
def cogitator(far=False):  # 164 x 24 x 98: four racks, between them the operations wall: one large dashboard, two small, a counter
    box('smooth', .6, 163.4, .8, 22.6, 0, .9, GREYD, 0)
    for i, (a, b) in enumerate(((2, 25), (26, 49), (115, 138), (139, 162))): rack(a, b, far, i)
    box('smooth', 1, 163, 1.4, 20, 88, 94, ALU, b_(far, .7), jit=.01); bx(3, 161, 19.8, 20.5, 90.2, 91.6, ACC)
    tray = [(2, 95.4), (162, 95.4)]
    for v in (5, 15): bx(2, 162, v, v+.8, 94.6, 96.4, GREYD)
    for k in range(6 if far else 20): bx(4+k*(30 if far else 8), 5+k*(30 if far else 8), 5.8, 15, 94.8, 95.4, GREYD)
    if not far:
        for v, c in ((7, ACC), (8.6, NAVY), (10.2, YELLOW), (11.8, ACC), (13.4, GREY)): tube('smooth', [(5, v, 95.9), (60, v+.3, 95.9), (110, v-.3, 95.9), (159, v, 95.9)], .55, 5, c, 3)
    box('smooth', 50, 114, 2, 13, .9, 88, '#e4e8ec', b_(far, .5), jit=.01)
    box('smooth', 53, 111, 12.4, 15.2, 47, 85, INK, b_(far, .5), jit=0); screen(54.4, 109.6, 48.4, 83.6, 15.9, 1, SCRW, .8, INK)
    for a, b, k in ((53, 81, 0), (83, 111, 1)): box('smooth', a, b, 12.4, 15, 27, 45, INK, b_(far, .4), jit=0); screen(a+1.2, b-1.2, 28.2, 43.8, 15.7, k, SCRW, .7, INK)
    box('smooth', 52, 112, 9, 21.6, 18, 20, TOP, b_(far, .4), jit=.01); box('smooth', 54, 110, 11, 19.6, 1, 18, GREY, b_(far, .4), jit=.01)
    for k in range(4): box('smooth', 55+k*13.6, 67.6+k*13.6, 19.4, 20.2, 2.4, 16.8, ALU, b_(far, .25), jit=.01)
    keyboard(64, 77, 14.6, 19.4, 20, 5 if far else 10, 2 if far else 4, ALU, '#f4f5f6'); keyboard(88, 101, 14.6, 19.4, 20, 5 if far else 10, 2 if far else 4, ALU, '#f4f5f6')
    mug(82, 17, 20, '#ffffff', far)

PIECES = {'desk': (desk, 3300, 1100), 'lectern': (lambda: desk(True), 2800, 900), 'console': (console, 900, 300), 'roomcog': (roomcog, 900, 300),
          'LORD_DESK': (lord_desk, 3000, 900), 'THRONE': (throne, 2800, 760), 'COGITATOR': (cogitator, 11000, 3600)}
FARS = {'desk': lambda: desk(far=True), 'lectern': lambda: desk(True, True), 'console': lambda: console(True), 'roomcog': lambda: roomcog(True),
        'LORD_DESK': lambda: lord_desk(True), 'THRONE': lambda: throne(True), 'COGITATOR': lambda: cogitator(True)}
