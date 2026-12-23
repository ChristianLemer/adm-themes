# Pelion's shared parts: the school's colours, marble, bronze and painted bands, rolls, pots, lamps, laurel.
# rect .. screen and, in pelion_body.py, the body's fields come from Administratum v0.29.0 (tools/hd_art/worlds/vault_*.py,
# (c) Guillaume Lemer, MIT): copied, so a change there does not change this world.
# far(f): the same piece drawn for afar, without bevels nor what fine() guards.
from kit import *
import kit

MARBLE, SHADE, JOINT, WHITE = '#eceeec', '#c9d0d4', '#98a2aa', '#f6f6f1'
BRONZE, BRONZED, GILT, PATINA = '#b8803c', '#7a5226', '#e6b45c', '#3e5046'
WOOD, WOODD, WOODL = '#b88e58', '#7e5c38', '#d2a66c'
BLUE, RED, OLIVE, LEAF, SILVER = '#2f6a8f', '#a8432e', '#6f7f3a', '#5c6e30', '#a3ac7c'
LINEN, PAPYRUS, PAPD, INK = '#ece2c8', '#e6d8b0', '#b8a67e', '#4a3420'
CLAY, CLAYD, BLACK, WAX, K = '#c06a34', '#8a4620', '#1e1a18', '#4a3018', '#241e1a'
AMBER, FLAME = '#ffb84a', '#ffb450'
LO = [False]
def fine(): return not LO[0]
def far(f):
    def g():
        LO[0] = True
        try: f()
        finally: LO[0] = False
    return g
def bx(u0, u1, v0, v1, z0, z1, col=MARBLE, mat='smooth', b=0, jit=.03): box(mat, u0, u1, v0, v1, z0, z1, col, b if fine() else 0, jit=jit)
def turn(prof, at_, col=MARBLE, seg=16, mat='smooth', ax=None, jit=.02):  # a lathe, coarser from afar
    if not fine(): prof = [p for i, p in enumerate(prof) if i in (0, len(prof)-1) or i % 2 == 0]
    lathe(mat, prof, seg if fine() else max(4, seg//3), at_, col, ax, jit)
def rod(P, r, col, seg=7, n=4, mat='smooth', smooth=True): tube(mat, P, r, seg if fine() else 4, col, n if fine() else 1, smooth=smooth and fine())
def lit(u0, u1, v0, v1, z0, z1, col=AMBER, e=.4, b=0):
    with ext(e=e): box('smooth', u0, u1, v0, v1, z0, z1, col, b, jit=.02)
def rect(u0, u1, z0, z1): return [(u0, z0), (u1, z0), (u1, z1), (u0, z1), (u0, z0)]
def circle(u, z, r, n=16): return [(u+r*math.cos(2*math.pi*k/n), z+r*math.sin(2*math.pi*k/n)) for k in range(n+1)]
def disc(u, v, z, r, d, col=BRONZE, mat='smooth', n=12, b=.2): cyl(mat, (u, v, z), r, d, n, b, col, 'v')  # facing south
def clear(f):  # the archive shelf: the app stands it on the wall's line (the plinth comes 3 out) and raises a pilaster from its u 27.5 on
    def g(*a, **k):
        with at(tr(.4, 3.05, 0), np.diag([.835, .8, 1, 1])): f(*a, **k)
    return g
def screen(u0, u1, z0, z1, v, k=0, col=AMBER, back=WAX):  # wax the app writes on
    bx(u0-.2, u1+.2, v-1, v-.35, z0-.2, z1+.2, back)
    quad('screen', [(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], ((k, 0), (k+1, 0), (k+1, 1), (k, 1)), col)
def bars(R_, v0, v1, col, mat='smooth'):  # flat bars (u0, u1, z0, z1) on a south face, one mesh
    V = []; F = []
    for a, b, c, d in R_:
        n = len(V); V += [(a, -v1, c), (b, -v1, c), (b, -v1, d), (a, -v1, d), (a, -v0, c), (b, -v0, c), (b, -v0, d), (a, -v0, d)]
        F += [(n, n+1, n+2, n+3), (n+1, n, n+4, n+5), (n+2, n+1, n+5, n+6), (n+3, n+2, n+6, n+7), (n, n+3, n+7, n+4)]
    add(mat, V, F, [(V[i][0]*TILE, V[i][2]*TILE) for f in F for i in f], col, 0)
def meander(u0, u1, z, h, v, col, d=.25):  # the Greek key along u, h high, standing on z
    t = h/5; n = max(1, round((u1-u0)/(h*1.2))); w = (u1-u0)/n; s = w/6; o = []
    if not fine(): bars([(u0, u1, z+h*.35, z+h*.65)], v, v+d, col); return
    for k in range(n):
        a = u0+k*w; o += [(a, a+w-s, z+4*t, z+h), (a, a+s, z, z+4*t), (a+s, a+3*s, z, z+t), (a+2*s, a+3*s, z+t, z+2.7*t), (a+4*s, a+5*s, z, z+4*t), (a+5*s, a+w, z, z+t)]
    bars(o, v, v+d, col)
def beads(u0, u1, z, v, s=1.2, step=3.4, cols=(BLUE, RED)):  # the painted dots along a slab's edge
    n = int((u1-u0)/step); m = (u1-u0-(n-1)*step-s)/2
    if not fine(): bars([(u0, u1, z+s*.3, z+s*.7)], v, v+.15, cols[0]); return
    for c in range(len(cols)): bars([(u0+m+i*step, u0+m+i*step+s, z, z+s) for i in range(c, n, len(cols))], v, v+.2, cols[c])
def slab(u0, u1, v0, v1, z0, z1, b=.5): bx(u0, u1, v0, v1, z0, z1, MARBLE, 'smooth', b, .01)
def fluted(u, v, z0, z1, r, col=MARBLE, n=12, half=False, taper=.86):  # a Doric shaft, sharp arrises
    m = n*2 if fine() else 7; V = []; F = []; UV = []; rows = [(z0, 1), ((z0+z1)/2, (1+taper)/2+.02), (z1, taper)] if fine() else [(z0, 1), (z1, taper)]
    for z, q in rows: V += [(u+r*q*(1 if j % 2 == 0 or not fine() else .87)*math.cos(2*math.pi*j/m), -v+r*q*(1 if j % 2 == 0 or not fine() else .87)*math.sin(2*math.pi*j/m), z) for j in range(m)]
    for i in range(len(rows)-1):
        for j in range(m): k = (j+1) % m; F.append((i*m+j, i*m+k, (i+1)*m+k, (i+1)*m+j)); UV += [(j*.12, rows[i][0]*TILE), (j*.12+.12, rows[i][0]*TILE), (j*.12+.12, rows[i+1][0]*TILE), (j*.12, rows[i+1][0]*TILE)]
    V, F, UV = fix(V, F, UV); add('smooth', V, F, UV, col, .01)
def doric(u, v, z0, z1, r, col=MARBLE):  # shaft, necking, echinus, abacus
    fluted(u, v, z0, z1-r*.9, r, col); bx(u-r*1.25, u+r*1.25, v-r*1.25, v+r*1.25, z1-r*.42, z1, WHITE, b=.2)
    turn([(r*.86, z1-r*.95), (r*.9, z1-r*.8), (r*1.22, z1-r*.46), (r*1.2, z1-r*.4)], (u, v, 0), WHITE, 14)
def roll(u, v, z, l, r, col=PAPYRUS, rz=0., ax='u', tie=RED):  # a papyrus roll lying (its axis along u or v), centred on its height
    with at(tr(u, v, z), rot('z', rz)):
        turn([(.05, -l/2+.35), (r*.55, -l/2+.35), (r*.6, -l/2), (r, -l/2), (r, l/2), (r*.6, l/2), (r*.55, l/2-.35), (.05, l/2-.35)] if fine() else [(r, -l/2), (r, 0), (r, l/2)], (0, 0, 0), col, 8, 'smooth', ax)
        if tie and fine(): turn([(r*.9, -.3), (r+.14, -.3), (r+.14, .3), (r*.9, .3)], (0, 0, 0), tie, 8, 'smooth', ax)
def sheet(u, v, w, d, z, rz=0., lines=4):  # a papyrus leaf lying, its writing
    with at(tr(u, v, z), rot('z', rz)):
        box('smooth', -w/2, w/2, -d/2, d/2, 0, .22, PAPYRUS, 0, jit=.03)
        if fine():
            rod([(-w/2, -d/2+.3, .45), (w/2, -d/2+.3, .45)], .42, PAPYRUS, 6, smooth=False)
            for i in range(lines): box('smooth', -w*.38, w*(.12+.26*R.random()), -d*.26+i*d*.62/lines, -d*.26+i*d*.62/lines+.35, .2, .3, INK, 0)
def flame(u, v, z, h, r, lean=.3):  # an oil lamp's
    with ext(e=1): turn([(r*.5, 0), (r, h*.28), (r*.6, h*.62), (.05, h)], (u+lean*.3, v, z), '#ffa63a', 8, jit=0)
def lamp(u, v, z, s=1., col=CLAY, side=1):  # a clay oil lamp: its bowl, nozzle, ring handle, a flame
    turn([(1.5*s, 0), (2.1*s, .5*s), (2.3*s, 1.3*s), (1.7*s, 2.1*s), (.8*s, 2.2*s), (.6*s, 1.9*s)], (u, v, z), col, 12)
    rod([(u-side*1.4*s, v, z+1.1*s), (u-side*3.3*s, v, z+1.8*s)], .75*s, col, 7, 1, smooth=False)
    if fine(): rod([(u+side*1.8*s, v, z+.8*s), (u+side*3.2*s, v, z+1.*s), (u+side*3.2*s, v, z+2.1*s), (u+side*1.7*s, v, z+1.8*s)], .3*s, col, 5, 3)
    flame(u-side*3.2*s, v, z+2.3*s, 3.2*s, .7*s, -side)
def pot(u, v, z, h, col=CLAY, band=BLACK, kind='amphora'):  # an amphora, a hydria or a jug standing
    r = h*.3; P = {'amphora': [(.3, 0), (.34, .03), (.26, .08), (.72, .3), (1, .56), (.92, .7), (.42, .82), (.36, .94), (.56, .97), (.54, 1), (.3, .98)], 'hydria': [(.5, 0), (.5, .04), (.38, .08), (.9, .36), (1, .6), (.7, .74), (.36, .8), (.36, .93), (.62, .97), (.6, 1), (.32, .98)]}[kind]
    turn([(a*r, b*h) for a, b in P], (u, v, z), col, 14)
    if not fine(): return
    turn([(r*.985, h*.5), (r*1.025, h*.52), (r*1.025, h*.6), (r*.98, h*.62)], (u, v, z), band, 14)
    for s in (-1, 1): rod([(u+s*r*.4, v, z+h*.92), (u+s*r*1.05, v, z+h*.9), (u+s*r*1.1, v, z+h*.76), (u+s*r*.8, v, z+h*.69)], r*.12, col, 5, 3)
def leaves(P, n, s=1., col=LEAF, col2=SILVER, spread=.75):  # pairs of leaves along a path (u, v, z), growing with it: laurel or olive
    Q = [np.array(q, float) for q in cat(P, 8)]; d = np.concatenate([[0], np.cumsum([np.linalg.norm(b-a) for a, b in zip(Q, Q[1:])])]); c = np.mean(Q, 0)
    at_ = lambda t: np.array([np.interp(t, d, [q[i] for q in Q]) for i in range(3)])
    for sgn, colr in ((1, col), (-1, col2)):
        V = []; F = []
        for k in range(n):
            t = d[-1]*(k+.3+.2*sgn)/n; p = at_(t); e = at_(min(d[-1], t+.3))-at_(max(0, t-.3)); e /= np.linalg.norm(e)+1e-9; o = p-c; o -= e*o.dot(e); o /= np.linalg.norm(o)+1e-9; w = np.cross(e, o)
            g_ = e*(1-spread*.4)+w*sgn*spread; g_ /= np.linalg.norm(g_); m = np.cross(g_, o); b = p+o*.12; tip = b+g_*1.9*s+o*.35*s; i = len(V)
            V += [tuple(x*(1, -1, 1)) for x in (b, b+g_*.9*s+m*.42*s+o*.1, tip, b+g_*.9*s-m*.42*s+o*.1, b+g_*.9*s+o*.42*s, b+g_*.9*s-o*.1)]
            F += [(i, i+1, i+4), (i+1, i+2, i+4), (i+2, i+3, i+4), (i+3, i, i+4), (i+1, i, i+5), (i+2, i+1, i+5), (i+3, i+2, i+5), (i, i+3, i+5)]
        n_ = np.cross(np.subtract(V[1], V[0]), np.subtract(V[4], V[0])); mid = np.mean(V[:6], 0)
        if n_.dot(np.array(V[0])-mid) < 0: F = [f[::-1] for f in F]
        add('smooth', V, F, [(0, 0)]*sum(map(len, F)), colr, .1)
def rock(f, lo, hi, h, col='#9aa3a8', moss=None, ratio=.1):  # weathered stone from a field
    def ink(P):
        n = .5+.5*np.sin(P[:, 0]*.9+1.7*np.sin(P[:, 2]*.6))*np.sin(P[:, 1]*1.1+P[:, 2]*.8); c = hexc(col)[None]*(.78+.4*n)[:, None]
        if moss is not None: c[moss(P)] = hexc('#6f7f3a')
        return c
    sdf('stone', f, lo, hi, h, colf=ink, ratio=ratio if fine() else ratio*.2)
