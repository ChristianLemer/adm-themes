# Breaking Bad's shared parts: the lab's colours, its screens, hazard stripes, letters, glassware, binders.
# bx .. keyboard and, in breakingbad_body.py, the body's fields come from Administratum v0.29.0 (tools/hd_art/worlds/vault_*.py,
# (c) Guillaume Lemer, MIT): copied, so a change there does not change this world.
from kit import *

K, VISOR, WHITE, OFF, PANEL = '#26282b', '#2f3a40', '#eef1f3', '#d9dee2', '#e3e7ea'
STEEL, STEELD, CHROME, IRON = '#a4adb2', '#78838a', '#c8cfd3', '#4e575c'
BLUE, GREEN, RED, YELLOW = '#3a6ea5', '#5f9e5a', '#d0452f', '#f2c230'
LIQ, ICE, SCR, PAPER, GLASS = '#5cc4ff', '#cfe9f4', '#8fd3ff', '#f6f6f2', '#0b1a24'
DARK, BLK, CREAM, SKIN = IRON, K, WHITE, '#d9a780'

def bx(u0, u1, v0, v1, z0, z1, col=STEEL, mat='smooth', b=0): box(mat, u0, u1, v0, v1, z0, z1, col, b, jit=.04)
def lit(u0, u1, v0, v1, z0, z1, col=GREEN, e=.4, b=0):
    with ext(e=e): box('smooth', u0, u1, v0, v1, z0, z1, col, b, jit=.02)
def rect(u0, u1, z0, z1): return [(u0, z0), (u1, z0), (u1, z1), (u0, z1), (u0, z0)]
def circle(u, z, r, n=16): return [(u+r*math.cos(2*math.pi*k/n), z+r*math.sin(2*math.pi*k/n)) for k in range(n+1)]
def disc(u, v, z, r, d, col=CHROME, mat='metal', n=12, b=.2): cyl(mat, (u, v, z), r, d, n, b, col, 'v')  # facing south
def rivets(pts, v, col=CHROME, r=.45):  # studs proud of a face at v
    for u, z in pts: lathe('metal', [(r, -.2), (r*.8, .25), (r*.35, .45)], 6, (u, v, z), col, 'v', jit=.05)
def screen(u0, u1, z0, z1, v, k=0, col=SCR, rim=1.0, frame=BLK):  # a flat tube facing south in its bezel
    ring('smooth', rect(u0-rim, u1+rim, z0-rim, z1+rim), rect(u0, u1, z0, z1), v-1.1, v+.45, frame)
    bx(u0-.2, u1+.2, v-1, v-.35, z0-.2, z1+.2, GLASS)
    quad('screen', [(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], ((k, 0), (k+1, 0), (k+1, 1), (k, 1)), col)
def clip(P, at_u, side):
    o = []
    for i, a in enumerate(P):
        b = P[(i+1) % len(P)]; da = (a[0]-at_u)*side; db = (b[0]-at_u)*side
        if da >= 0: o.append(a)
        if da*db < 0: t = da/(da-db); o.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
    return o
def stripes(u0, u1, z0, z1, v, pitch=4, col=YELLOW):  # hazard stripes on a black plate facing south
    bx(u0, u1, v-.5, v, z0, z1, BLK)
    h = z1-z0; x = u0-h
    while x < u1:
        P = clip(clip([(x, z0), (x+pitch/2, z0), (x+pitch/2+h, z1), (x+h, z1)], u0, 1), u1, -1)
        if len(P) > 2: prism('smooth', P, v-.05, v+.2, 0, col, .03)
        x += pitch
def keyboard(u0, u1, v0, v1, z, nu=12, nv=4, case=CREAM, key='#3a3e44'):
    bx(u0, u1, v0, v1, z, z+1, case, b=.3)
    du = (u1-u0-1.4)/nu; dv = (v1-v0-1)/nv
    for j in range(nv):
        for i in range(nu):
            if j == nv-1 and 2 < i < nu-3: continue
            a = u0+.7+du*i; b = v0+.5+dv*j; bx(a+.12, a+du-.12, b+.12, b+dv-.12, z+1, z+1.7, RED if (i, j) == (nu-1, 0) else key)
    bx(u0+.7+du*3, u0+.7+du*(nu-3), v0+.5+dv*(nv-1)+.12, v0+.5+dv*nv-.12, z+1, z+1.6, key)

GLYPH = {'C': [[(.5, 1), (-.5, 1), (-.5, -1), (.5, -1)]], 'B': [[(-.5, -1), (-.5, 1)], [(-.5, 1), (.2, 1), (.5, .78), (.5, .28), (.2, .04), (-.5, .04)], [(.2, .04), (.62, -.2), (.62, -.74), (.3, -1), (-.5, -1)]],
         'r': [[(-.4, -1), (-.4, .3)], [(-.4, -.1), (-.1, .24), (.4, .3)]], 'a': [[(-.35, .3), (.2, .3), (.42, .1), (.42, -1)], [(.42, -.3), (-.2, -.3), (-.45, -.5), (-.45, -.82), (-.2, -1), (.42, -1)]],
         '3': [[(-.5, 1), (.5, 1), (.5, 0), (-.3, 0)], [(.5, 0), (.5, -1), (-.5, -1)]], '5': [[(.5, 1), (-.5, 1), (-.5, .1), (.5, .1), (.5, -1), (-.5, -1)]],
         '6': [[(.5, 1), (-.5, 1), (-.5, -1), (.5, -1), (.5, 0), (-.5, 0)]]}
def word(s, u, v, z, h, col='#ffffff', w=.2, gap=.72, d=.35):  # letters of flat bars proud of a south face at v, all one mesh
    r = h/2; t = h*w/2; V = []; F = []
    for i, c in enumerate(s):
        x = u+(i-(len(s)-1)/2)*h*gap
        for line in GLYPH[c]:
            for a, b in zip(line, line[1:]):
                p = np.array((x+a[0]*r, z+a[1]*r)); q = np.array((x+b[0]*r, z+b[1]*r)); e = (q-p)/np.linalg.norm(q-p); m = np.array((-e[1], e[0]))*t; p = p-e*t*.72; q = q+e*t*.72; n = len(V)
                C = [p-m, q-m, q+m, p+m]; V += [(X[0], -(v+d), X[1]) for X in C]+[(X[0], -v, X[1]) for X in C]
                F += [(n, n+1, n+2, n+3), (n+1, n, n+4, n+5), (n+2, n+1, n+5, n+6), (n+3, n+2, n+6, n+7), (n, n+3, n+7, n+4)]
    add('smooth', V, F, [(V[i][0]*TILE, V[i][2]*TILE) for f in F for i in f], col, 0)
def tile(u, z, v, s, sym, num, far=False, frame=K):  # an element's tile on a south face at v, s its side
    box('smooth', u-s/2, u+s/2, v, v+.8, z-s/2, z+s/2, frame, 0 if far else .2, jit=0)
    box('smooth', u-s*.45, u+s*.45, v+.6, v+1.1, z-s*.45, z+s*.45, GREEN, 0, jit=0)
    word(sym, u-s*.03, v+1.1, z-s*.08, s*.42, w=.22)
    if not far: word(num, u+s*.29, v+1.1, z+s*.32, s*.13, w=.24, gap=.9)

def flask(u, v, z, h=9, liq=LIQ, far=False):  # an Erlenmeyer flask, half full
    n = 4 if far else 14; r = h*.36
    with ext(e=.22): lathe('smooth', [(r*.9, 0), (r, h*.05), (r*.66, h*.36), (.05, h*.37)], n, (u, v, z), liq, jit=.02)
    lathe('smooth', [(r*.67, h*.36), (r*.28, h*.7), (r*.28, h*.94), (r*.42, h)], n, (u, v, z), ICE, jit=.02)
def beaker(u, v, z, r=2, h=5, liq=LIQ, far=False):
    n = 7 if far else 12
    with ext(e=.18): lathe('smooth', [(r*.94, 0), (r, .3), (r, h*.55), (.05, h*.56)], n, (u, v, z), liq, jit=.02)
    lathe('smooth', [(r, h*.55), (r, h), (r*1.12, h+.25), (r*.86, h), (r*.86, h*.6)], n, (u, v, z), ICE, jit=.02)
def bottle(u, v, z, r, h, col, far=False):  # a reagent bottle: its shoulders, cap and label
    if far: bx(u-r*.8, u+r*.8, v-r*.8, v+r*.8, z, z+h*.75, col); bx(u-r*.45, u+r*.45, v-r*.45, v+r*.45, z+h*.75, z+h, K); return
    n = 7
    lathe('smooth', [(r, 0), (r, h*.66), (r*.5, h*.82), (r*.5, h*.88)], n, (u, v, z), col, jit=.03); cyl('smooth', (u, v, z+h*.94), r*.62, h*.14, n, 0, K)
    if not far and col != WHITE: lathe('smooth', [(r+.07, h*.18), (r+.07, h*.5)], n, (u, v, z), PAPER, jit=0)
def clear(f):  # the archive shelf: the app stands it on the wall's line (the plinth comes 3 out) and raises a pilaster from its u 27.5 on
    def g(*a, **k):
        with at(tr(.4, 3.05, 0), np.diag([.835, .8, 1, 1])): f(*a, **k)
    return g
def binder(u, v, z, w, d, h, col, far=False, b=.25):  # standing, its spine south
    box('smooth', u, u+w, v, v+d, z, z+h, col, 0 if far else b, jit=.03)
    bx(u+w*.2, u+w*.8, v+d, v+d+.2, z+h*.52, z+h*.84, PAPER)
    if not far: bx(u+.25, u+w-.25, v+.4, v+d-.5, z+h-.02, z+h+.14, PAPER); cyl('smooth', (u+w/2, v+d+.1, z+h*.2), w*.2, .4, 8, 0, CHROME, 'v') if b else bx(u+w*.32, u+w*.68, v+d, v+d+.3, z+h*.14, z+h*.25, CHROME)
def paper(u, v, w, d, z, rz=0, lines=3):
    with at(tr(u, v, z), rot('z', rz)):
        box('smooth', -w/2, w/2, -d/2, d/2, 0, .25, PAPER, 0, jit=.02)
        for i in range(lines): box('smooth', -w*.36, w*(.1+.25*R.random()), -d*.3+i*d*.2, -d*.3+i*d*.2+.4, .25, .33, '#7d888e', 0)
def flame(u, v, z, h, r, far=False):  # a burner's: a blue cone, a white heart
    with ext(e=1): lathe('smooth', [(r*.6, 0), (r, h*.22), (r*.62, h*.6), (.05, h)], 6 if far else 10, (u, v, z), '#2f8cff', jit=0)
