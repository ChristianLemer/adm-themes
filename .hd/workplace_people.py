# Head Office's people, stylised figures of our own. The session (scribe): shirt and tie, the tie and the chair in the
# department's colour; a badge from the standard rank, a waistcoat for the high one. The assistant (adept) with a folder, the
# receptionist on the night round (watch), the manager in the floor's only suit (MAGOS). The body's fields: breakingbad_body.py,
# the head: workplace_head.py.
from workplace_head import *
from workplace_kit import *

SHOE, TROU = '#241f1e', '#39414f'
def walk(k=1.):
    def part(P): o = np.zeros((len(P), 4)); o[:, 3] = .8*ramp(-P[:, 2], -18*k, -4*k); return o
    return part
def shirt(col='#ffffff', tint=2/4, tie=True, tiecol='#ffffff', tietint=4/4):
    with ext(tint=tint): sdf('cloth', trunk, (-8, -5, 18), (8, 5, 33), .3, col, ratio=.055)
    if tie:
        with ext(tint=tietint):
            band(lambda X: mx([np.abs(X[0])-(.42+.55*ramp(30.4-X[2], 0, 7))+0*X[2], X[1], 21.6-X[2]+np.abs(X[0])+0*X[1], X[2]-30.4]), .34, .5, (-2, -6, 21), (2, -1, 32), tiecol, ratio=.2)
            y = front(trunk, 0, 31); sdf('cloth', lambda X: ell(X, (0, -y-.35, 31.1), (.72, .6, .8)), (-1.2, -y-1.4, 30), (1.2, -y+.8, 32.2), .16, tiecol, ratio=.3)
    with ext(tint=tint):  # the collar: its fall round the neck, two points
        tube('cloth', [(-2.3, 1.6, 31.7), (-2.6, -.6, 32.5), (0, -2.5, 32.8), (2.6, -.6, 32.5), (2.3, 1.6, 31.7)], .5, 7, col, 5)
        for s in (-1, 1): y = front(trunk, s*1.4, 30.8); prism('cloth', [(s*.3, 31.9), (s*2.5, 32.2), (s*2.0, 30.0)], y+.05, y+.75, .1, col, .01)
def waist(col=TROU):  # the trousers' top over the shirt, the belt and its buckle
    band(lambda X: np.abs(X[2]-19.3)-1.7+0*X[0], .34, .6, (-7, -5, 17), (7, 5, 21.6), col)
    band(lambda X: np.abs(X[2]-20.8)-.42+0*X[0], .44, .4, (-7, -5, 20), (7, 5, 21.7), '#2a211c', 'leather')
    y = front(trunk, 0, 20.8); box('metal', -.75, .75, y+.4, y+.85, 20.3, 21.3, CHROME, .15)
def lanyard():  # the department's ribbon round the neck, a white badge
    with ext(tint=4/4):
        for s in (-1, 1): tube('cloth', [(s*2.7, -.4, 32.3), (s*2.6, 1.9, 31.3), (s*1.9, front(trunk, s*1.9, 28.6)+.5, 28.6), (s*.9, front(trunk, .9, 25.8)+.7, 25.8)], .24, 5, '#ffffff', 5)
        tube('cloth', [(-2.7, -.4, 32.3), (0, -2.9, 32.3), (2.7, -.4, 32.3)], .3, 5, '#ffffff', 5)
    y = front(trunk, 0, 24.4); box('smooth', -1.3, 1.3, y+.7, y+1, 22.6, 25.8, '#ffffff', .12, jit=0); bx(-.9, -.1, y+1, y+1.1, 24, 25.2, NAVYL); bx(.2, 1, y+1, y+1.1, 24.6, 24.9, GREYD)
def waistcoat(col=NAVY):
    op = lambda z: .12+np.clip(z-24.6, 0, 8)*.42
    def f(X):
        q = shell(trunk, .55, op, 19.2, 31.6)(X); return smax(q, np.abs(X[0])-4.1+.35*ramp(X[2], 26, 30)-2.6*ramp(-X[2], -25.5, -22.5), .3)  # no sleeves
    sdf('cloth', f, (-8, -6, 18.4), (8, 6, 33), .24, col, ratio=.1)
    for z in (20.6, 22.2, 23.8): y = front(trunk, .5, z); disc(.55, y+.7, z, .22, .16, BRASS, 'metal', 8, 0)
def hair(col, side=1, h=.2):  # short, parted, a little volume on top
    Q = (0, .5, HZ+.9)
    def f(X):
        o = ell(X, Q, (3.3, 3.55, 3.75)); line = HZ+2.35-4.6*ramp(X[1], -2.3, 1.2)-1.2*ramp(X[1], 1.6, 3.4)
        o = o-.1*np.sin(X[0]*3.2+X[1]*1.4+side)-.3*g(X[0]*side, -1.2, 1.4)*g(X[1], -2.2, 1.6); o = smax(o, line-X[2], .25); return smax(o, -ell(X, (0, .3, HZ+.3), (2.8, 3.05, 3.2)), .1)
    with ext(part=HEAD): sdf('leather', f, (-4.6, -4.4, HZ-4), (4.6, 5, HZ+5.6), h, col, ratio=.1)
def bob(col):  # hair to the jaw, parted on one side, off the face
    def f(X):
        x, y, z = X; o = smin(ell(X, (0, .7, HZ+.9), (3.45, 3.6, 3.7)), ell(X, (0, 1.1, HZ-1.6), (3.7, 3.1, 3.6)), 1.2); o = o-.07*np.sin(np.arctan2(x, -y)*15+z*.5)
        face_ = np.maximum(np.maximum(y+.9, np.abs(x+.3*ramp(z, HZ+1, HZ+4))-3.0+0*z), z-HZ-2.7+.12*(x-.9)**2)  # the opening
        o = smax(o, -face_, .35); o = smax(o, HZ-4.1-z, .4); return smax(o, -ell(X, (0, .3, HZ+.2), (2.85, 3.05, 3.4)), .1)
    with ext(part=HEAD): sdf('leather', f, (-4.8, -4.4, HZ-5), (4.8, 5.4, HZ+5.4), .2, col, ratio=.11)

SK = '#c99770'
def person():
    shirt(); waist(); face(col=SK, brow='#5a4032'); hair('#33261f')
    with ext(rank=2): lanyard()
    with ext(rank=3): waistcoat()
RS2 = (2.3, 1.85, 1.5)
def scribe():
    legs([((s*2.2, .15, 19.6), (s*2.6, -.1, 11.4), (s*2.8, .5, 4.2)) for s in (-1, 1)], walk(), TROU, 0, (2.45, 2.0, 1.85))
    for s in (-1, 1): boot(s*2.8, .2, (0, 0, 0, .8), SHOE)
    person()
    for s in (-1, 1): arm((s*4.9, .35, 29.3), (s*6.7, 1.0, 24.0), (s*6.5, -.8, 18.6), 1., s, band=False, r=RS2, skin=SK)
def chair():  # a task chair, its cushions in the department's colour
    for k in range(5): a = math.pi/2+k*2*math.pi/5; x, y = 5.6*math.cos(a), -.6+5.2*math.sin(a); tube('smooth', [(0, -.6, 2.6), (x, y, 1.6)], .45, 6, GREYD, smooth=False); cyl('smooth', (x, y, .8), .8, .9, 8, .15, INK, 'u')
    cyl('smooth', (0, -.6, 6.2), .8, 8, 10, .1, GREYD)
    with ext(tint=4/4):
        box('cloth', -5, 5, -5, 4.6, 10.4, 12.3, '#ffffff', .8, seg=2, jit=0); box('cloth', -4.6, 4.6, -6.6, -5.2, 15, 23.4, '#ffffff', .7, seg=2, jit=0)
    box('smooth', -.8, .8, -7.2, -6.4, 9.6, 21, INK, .2, jit=0); box('smooth', -.8, .8, -7, -1, 9.4, 10.4, INK, .2, jit=0)
def scribe_sit():
    dz = -4.2; legs([((s*2.3, .3, 15.2), (s*2.9, -7.8, 15.0), (s*3.0, -8.2, 4.4)) for s in (-1, 1)], None, TROU, 0, (2.5, 2.05, 1.85))
    for s in (-1, 1): boot(s*3.0, -8.5, STILL, SHOE)
    with at(tr(0, 0, dz)): person()
    for s in (-1, 1): arm((s*4.9, .35, 29.3+dz), (s*6.4, -2.9, 21.0), (s*3.4, -8.6, 21.6), 0., s, .55, band=False, r=RS2, skin=SK)
    chair()

def adept():
    k = .69; SA = '#f0c6a4'
    with at(sc(k)):
        legs([((s*2.1, .15, 19.8), (s*2.4, -.1, 11.4), (s*2.6, .5, 4.2)) for s in (-1, 1)], walk(k), '#59616e', 0, (2.4, 1.95, 1.8))
        for s in (-1, 1): boot(s*2.6, .2, (0, 0, 0, .8), SHOE)
        shirt(tie=False); waist('#59616e'); face(.97, '#b07a58', col=SA, eyes='#3f5a4a'); bob('#7a452a')
        with ext(tint=4/4):  # a scarf in the department's colour, seen from both sides
            tube('cloth', [(-2.5, 1.7, 31.5), (-2.8, -.6, 32.4), (0, -2.8, 32.6), (2.8, -.6, 32.4), (2.5, 1.7, 31.5), (0, 3.3, 30.6), (-2.5, 1.7, 31.5)], .62, 7, '#ffffff', 5); y = front(trunk, .9, 29)
            prism('cloth', [(.2, 30.8), (1.4, 30.6), (2.1, 27.4), (.7, 27.0)], y+.3, y+.9, .15, '#ffffff', .01)
        for s in (-1, 1): arm((s*4.8, .35, 29.3), (s*6.7, 1.0, 24.0), (s*6.2, -2.0, 18.8), 1., s, band=False, r=(2.25, 1.8, 1.45), skin=SA)
        with ext(part=(0, .9, 0, 0)), at(tr(-6.9, 2.2, 18.8), rot('y', .1)): box('smooth', -.5, .5, -3.4, 3.4, -4.4, 4.4, KRAFT, .15, jit=0); box('parch', .3, .75, -3, 3, -3.8, 4.7, PAPER, 0)  # the folder
        with ext(rank=2): lanyard()
        with ext(rank=3):  # a cardigan
            sdf('cloth', shell(trunk, .6, lambda z: 1.2+np.clip(z-23, 0, 9)*.26, 18.4, 32), (-8, -6, 17.6), (8, 6, 33), .28, NAVYL, ratio=.08)

def blazer(col, dark, op, lo=17.6, grow=.95, lapel=True):
    def hem(X): return smin(trunk(X), ell(X, (0, .2, 18.6), (4.9, 3.5, 3.4)), 1.2)
    sdf('cloth', shell(hem, grow, op, lo, 32.4), (-9, -7, lo-1), (9, 7, 34), .28, col, ratio=.08)
    tube('cloth', [(-2.7, 2.0, 31.6), (-2.9, -.6, 32.5), (0, -2.9, 32.8), (2.9, -.6, 32.5), (2.7, 2.0, 31.6)], .6, 7, dark, 5)
    if lapel:
        for s in (-1, 1):
            P = [(op(z)+(.2 if z < 24 else .75), z) for z in (23, 25.4, 28, 30, 31.4)]; tube('cloth', [(s*float(o), front(hem, s*float(o), z)+grow+.05, z) for o, z in P], .62, 6, dark, 4)
    for s in (-1, 1): y = front(hem, s*3.1, 20.6); box('cloth', s*3.1-1.2, s*3.1+1.2, y+grow-.15, y+grow+.35, 20.2, 20.9, dark, .12)
    return hem

def watch():
    JK, JD, SW = '#2c3f62', '#1f2d48', '#7a4e36'
    with at(sc(1.1)):
        legs([((s*2.3, .15, 19.8), (s*2.7, -.1, 11.4), (s*2.95, .5, 4.2)) for s in (-1, 1)], walk(1.1), '#6d7480', 0, (2.55, 2.1, 1.95))
        for s in (-1, 1): boot(s*2.95, .2, (0, 0, 0, .8), SHOE)
        shirt('#f4f6f8', 0, True, '#8e3b46', 0); hem = blazer(JK, JD, lambda z: .35+np.clip(z-23.5, 0, 9)*.3)
        for z in (20.4, 22.4): y = front(hem, .5, z); disc(.8, y+1.15, z, .3, .2, BRASS, 'metal', 8, 0)
        y = front(hem, 3.1, 27.6); box('metal', 2.2, 4.1, y+.85, y+1.2, 27.2, 28, BRASS, .1)  # the name badge
        face(1.03, '#3a241b', col=SW, eyes='#33241c'); crop('#1f1917', 2.4, 1.02)
        arm((5.1, .35, 29.3), (7.1, 1.0, 24.0), (7.0, -.9, 18.4), .8, 1, 1., (2.6, 2.1, 1.75), 0, JK, False, skin=SW, cuff='#f4f6f8')
        arm((-5.1, .35, 29.3), (-7.0, .4, 23.8), (-6.6, -5.0, 22.2), .8, -1, 1.3, (2.6, 2.1, 1.75), 0, JK, False, skin=SW, cuff='#f4f6f8')
        with ext(part=(0, .8, 0, 0)):  # the torch
            cyl('metal', (-6.4, 8.4, 21.7), .75, 7, 12, .2, INK, 'v'); lathe('metal', [(.75, 0), (1.45, 1.4), (1.45, 2.2), (1.1, 2.2), (1, 1.6)], 14, (-6.4, 11.4, 21.7), CHROME, 'v')
            with ext(e=.6): disc(-6.4, 13.3, 21.7, 1.1, .3, '#fff4d0', 'smooth', 14, .05)

def magos():
    SU, SD, S_, dz, SM = '#2b303b', '#1d2129', 1.27, -10.6, '#e6b48f'
    legs([((s*2.9, .4, 15.0), (s*4.1, -8.4, 14.8), (s*4.3, -8.6, 4.4)) for s in (-1, 1)], None, SU, 0, (3.0, 2.45, 2.15))
    for s in (-1, 1): boot(s*4.3, -8.9, STILL, '#17130f')
    with at(tr(0, 0, dz), sc(S_)):
        shirt('#fbfcfd', 0, True, '#8e2f3c', 0); hem = blazer(SU, SD, lambda z: .4+np.clip(z-22.4, 0, 10)*.3, 18.4)
        y = front(hem, 3.2, 27.6); prism('cloth', [(2.3, 27.4), (4.1, 27.4), (3.9, 28.6), (3.2, 28.1), (2.7, 28.9)], y+.8, y+1.25, .05, '#ffffff', 0)  # a white pocket square
        face(1.02, '#a08c80', col=SM, eyes='#4a6a80'); hair('#a5a29d', -1); glasses('#2a2d33')
    for s in (-1, 1):
        Sh, E, Wr = (s*6.5, .4, 26.4), (s*8.7, -1.6, 20.0), ((-5.2, -6.8, 19.2) if s < 0 else (4.8, -7.4, 18.6)); arm(Sh, E, Wr, 0., s, .8 if s < 0 else .5, (2.95, 2.4, 1.9), 0, SU, False, skin=SM, cuff='#fbfcfd')
    with at(tr(-3.7, 9.4, 19.8), rot('x', .5), rot('z', -.3)): cyl('smooth', (0, 0, 1), .24, 5, 8, .05, NAVY); cyl('metal', (0, 0, -1.7), .16, .7, 6, 0, BRASS)  # his pen

PEOPLE = {'scribe': (scribe, (11500, 1200)), 'scribe_sit': (scribe_sit, (12000, 1300)), 'adept': (adept, (9500, 1000)), 'watch': (watch, (10500, 1100)), 'MAGOS': (magos, (12000, 1200))}
