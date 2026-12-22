# Breaking Bad's people: the fields of a body, its hands, legs and face (see breakingbad_kit.py for where they come from).
# Fields (sdf) are in Blender's axes, the front is -y; box, tube and lathe in (u, v, z).
import functools
from breakingbad_kit import *
from figures import strip, front, ramp

SUIT, LIP, HZ = '#ffffff', '#b87d68', 36.4  # HZ: the head's middle, standing; its chin at HZ-4.3
HEAD, STILL = (1, 0, 0, 0), (0, 0, 0, 0)
def g(x, c, w): return np.exp(-((x-c)/w)**2)  # a soft window: where a crease lies
def mx(a): return functools.reduce(np.maximum, a)
def uv(x): return (x[0], -x[1], x[2])
def rbox(C, A, B, half, r=.25):
    """a rounded box's field at C, its axes A (long), B (thin, outward) and their cross; -> (field, lo, hi)"""
    C, A, B = (np.array(x, float) for x in (C, A, B)); A /= np.linalg.norm(A); B = B-A*B.dot(A); B /= np.linalg.norm(B); E = np.cross(A, B)
    def f(X):
        q = [np.abs(sum((X[i]-C[i])*a[i] for i in range(3)))-h+r for a, h in zip((A, B, E), half)]
        return np.sqrt(sum(np.maximum(v, 0)**2 for v in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r
    R_ = np.linalg.norm(half)+.4; return f, C-R_, C+R_
def hand(Wr, d, side, curl=.9, skin=SKIN):
    """a hand from the wrist Wr along d, its thumb toward side: four fingers of two bones and a thumb"""
    Wr, d, side = (np.array(x, float) for x in (Wr, d, side)); d = d/np.linalg.norm(d); side = side-d*side.dot(d); side /= np.linalg.norm(side)
    up = np.cross(side, d); up = up*np.sign(round(up[2], 4) or 1); p = lambda a, b, c: Wr+d*a+side*b+up*c
    F = [(p(1.7, b, .1), p(2.8+l*.4, b*1.25, .15-.3*curl), p(3.1+l*.9-curl*.5, b*1.4, -.5-curl)) for b, l in ((-.95, .5), (-.33, .9), (.3, .95), (.92, .7))]
    T = (p(.7, .9, -.1), p(1.7, 1.8, -.35), p(2.6, 1.75, -.9))
    def f(X):
        L = [sum((X[i]-Wr[i])*b[i] for i in range(3)) for b in (d, side, up)]
        o = smin(ell(L, (.9, 0, 0), (1.6, 1.3, .68)), cap(X, p(-1.6, 0, 0), p(.2, 0, 0), .9, .95), .5)
        for a, b, c in F: o = smin(o, smin(cap(X, a, b, .32, .29), cap(X, b, c, .28, .23), .1), .05)
        return smin(o, smin(cap(X, T[0], T[1], .46, .4), cap(X, T[1], T[2], .38, .3), .1), .2)
    P = np.array([p(-1.8, 0, 0), *[q for t in F for q in t], *T])
    sdf('smooth', f, P.min(0)-1.2, P.max(0)+1.2, .15, skin, ratio=.26)
def sleeve(S, E, Wr, r=(2.2, 1.7, 1.35)):
    """a fitted sleeve: the deltoid under it, folds in the elbow's crook, gathered at the cuff"""
    S, E, Wr = (np.array(x, float) for x in (S, E, Wr)); u = E-S; w = Wr-E; u /= np.linalg.norm(u); w /= np.linalg.norm(w)
    ax = u+w; ax /= np.linalg.norm(ax)
    def f(X):
        q = smin(cap(X, S, E, r[0], r[1]), cap(X, E, Wr-w*.5, r[1]+.08, r[2]), .6)
        a = sum((X[i]-E[i])*ax[i] for i in range(3)); c = sum((X[i]-E[i])*(u[i]-w[i]) for i in range(3))
        q = q - .24*np.sin(a*4+c*1.2)*g(a, 0, 1.6)
        t = sum((X[i]-S[i])*u[i] for i in range(3)); q = q - .12*np.sin(t*3+X[1]*1.5)*g(t, 2.4, 1.3)
        b = sum((X[i]-Wr[i])*w[i] for i in range(3))
        return smax(q - .14*np.sin(b*4.4+c)*g(b, -2.1, 1.0), b+.7, .2)
    lo = np.minimum(np.minimum(S, E), Wr)-3.4; hi = np.maximum(np.maximum(S, E), Wr)+3.4
    return f, lo, hi
def arm(S, E, Wr, weight, side, curl=.9, r=(2.2, 1.7, 1.35), suit=2/4, col=SUIT, band=True, dz=0., skin=SKIN, cuff=None):
    """a sleeve, its turned cuff, its hand; the department's armband. weight: how far it goes with the walk's arm"""
    S, E, Wr = (np.array(x, float) for x in (S, E, Wr)); i = 1 if side < 0 else 2
    def part(P):
        o = np.zeros((len(P), 4)); o[:, i] = weight*ramp(np.linalg.norm(P-S-(0, 0, dz), axis=1), 1, 5); return o
    f, lo, hi = sleeve(S, E, Wr, r); d = (Wr-E)/np.linalg.norm(Wr-E); u = (E-S)/np.linalg.norm(E-S)
    with ext(tint=suit): sdf('cloth', f, lo, hi, .32, col, part=part, ratio=.06)
    q = [0, 0, 0, 0]; q[i] = weight
    with ext(part=tuple(q)):
        with ext(tint=0 if cuff else 3/4): tube('cloth', [uv(Wr-d*1.15), uv(Wr-d*.35)], r[2]+.2, 14, cuff or '#ffffff', 1, smooth=False)
        hand(Wr-d*.1, d, (-side, 0, .25), curl, skin)
        if band:  # a wide armband on the upper arm, two raised edges
            with ext(tint=4/4):
                tube('cloth', [uv(S+u*2.1), uv(S+u*4.0)], r[0]+.05, 14, '#ffffff', 1, smooth=False)
                for t in (2.2, 3.9): tube('cloth', [uv(S+u*(t-.18)), uv(S+u*(t+.18))], r[0]+.2, 14, '#c8c8c8', 1, smooth=False)
    return d
def skin_field(wide=1.):
    def f(X):
        A = np.abs(X[0])/wide; Y = [A, X[1], X[2]-HZ]
        q = smin(ell(Y, (0, .3, .7), (2.95, 3.2, 3.45)), ell(Y, (0, -.9, -2.0), (2.1, 2.1, 2.35)), 1.1)
        q = smin(q, ell(Y, (0, -2.35, -3.55), (.95, .75, .72)), .6)  # the chin
        q = smin(q, cap(Y, (.35, -2.75, .9), (1.9, -2.2, .85), .42, .34), .5)  # the brow
        q = smax(q, -ell(Y, (1.15, -3.15, .2), (.85, .7, .52)), .35)  # the sockets
        q = smin(q, cap(Y, (0, -2.8, .35), (0, -3.5, -1.05), .24, .42), .3)  # the nose, its wings
        q = smin(q, ell(Y, (.4, -3.05, -1.15), (.36, .42, .3)), .2)
        q = smin(q, cap(Y, (1.2, -2.3, -.85), (2.3, -1.2, -.4), .55, .45), .7)  # the cheek
        q = smin(q, cap(Y, (0, -2.95, -2.12), (.95, -2.55, -2.14), .28, .14), .16)  # the lips and the line between them
        q = smin(q, cap(Y, (0, -2.82, -2.6), (.75, -2.5, -2.45), .32, .15), .16)
        q = smax(q, -cap(Y, (0, -3.2, -2.36), (1.05, -2.6, -2.3), .11, .08), .08)
        ear = smax(ell(Y, (2.92, .5, -.2), (.42, .72, 1.05)), -ell(Y, (3.3, .3, -.15), (.3, .38, .6)), .15)
        q = smin(q, ear, .25)
        return smin(q, cap(Y, (0, .6, -2), (0, .8, -6.2), 1.55, 1.7), .7)  # the neck
    return f
def trunk(X):
    x, y, z = X; A = np.abs(x)
    q = smin(ell(X, (0, .25, 27.6), (4.9, 3.15, 4.6)), cap([A, y, z], (1.2, .35, 30.0), (4.5, .35, 29.3), 2.0), 1.6)  # chest, shoulders
    q = smin(q, ell(X, (0, .2, 23.0), (3.8, 2.75, 3.6)), 1.8)  # the waist
    q = smin(q, ell(X, (0, .25, 20.2), (4.45, 3.15, 3.0)), 1.4)  # the hips
    th = np.arctan2(x, -y)
    q = q - .2*np.sin(z*4.1+1.5*np.sin(th*3))*g(z, 22.9, 1.2)  # bunched over the belt
    q = q - .14*np.sin((z-A*1.2)*3.0)*g(z, 27.4, 1.3)*g(A, 3.6, 1.3)  # drawn from the armpits
    return smax(q, 18.6-z, .4)
def band(region, grow, t, lo, hi, col='#ffffff', mat='cloth', h=.22, ratio=.065, part=None, on=trunk):
    sdf(mat, strip(on, region, grow, t), lo, hi, h, col, part=part, ratio=ratio)
def shell(on, grow, open_, lo, hi):  # an open garment over the body, its front edge thick
    def f(X):
        q = smax(on(X)-grow, -(on(X)-.1), .1); q = smax(q, np.maximum(lo-X[2], X[2]-hi), .25)
        return smax(q, np.where(X[1] < 0, open_(X[2]), -1)-np.abs(X[0]), .2)
    return f
def legs(P, part, col=SUIT, suit=2/4, r=(2.4, 1.75, 1.35)):
    """P: per side (hip, knee, ankle) in Blender's axes"""
    hz = P[0][0][2]
    def f(X):
        q = ell(X, (0, P[0][0][1]+.1, hz-.1), (4.1, 2.9, 2.3))
        for H, K, A in P:
            H, K, A = map(np.array, (H, K, A)); ax = (A-H)/np.linalg.norm(A-H); u = (A-K)/np.linalg.norm(A-K)
            o = smin(cap(X, H, K, r[0], r[1]), cap(X, K, A, r[1]+.08, r[2]), .5)
            a = sum((X[i]-K[i])*ax[i] for i in range(3)); o = o - .2*np.sin(a*4+X[0]*1.3)*g(a, 0, 1.5)  # the knee
            b = sum((X[i]-A[i])*u[i] for i in range(3)); o = o - .28*np.sin(b*4.2+X[1]*1.2)*g(b, -2.0, 1.2)  # heaped over the boot
            th = sum((X[i]-H[i])*(K[i]-H[i]) for i in range(3))/np.linalg.norm(K-H); o = o - .15*np.sin((th-X[0]*np.sign(H[0]))*3)*g(th, 2.0, 1.4)  # the crotch's folds
            seam = sum((X[i]-H[i])*ax[i] for i in range(3))
            o = o - .1*g(X[0]-(H[0]+(A[0]-H[0])*np.clip(seam/np.linalg.norm(A-H), 0, 1))-np.sign(H[0])*1.9, 0, .22)  # the side seam
            q = smin(q, o, .6)
        return q
    pts = np.array([p for leg in P for p in leg])
    with ext(tint=suit): sdf('cloth', f, pts.min(0)-4, pts.max(0)+4, .34, col, part=part, ratio=.05)
def boot(x, y, part, col=K):
    with ext(part=part):
        def up(X):
            o = smin(cap(X, (x, y+.3, 2.0), (x, y-2.1, 1.5), 1.55, 1.35), cap(X, (x, y+.3, 2.0), (x, y+.3, 5.4), 1.6, 1.62), .7)
            o = o - .12*np.sin(X[2]*5+X[1])*g(X[2], 3.0, .7)
            return smax(smax(o, .8-X[2], .2), X[2]-5.6, .2)
        sdf('leather', up, (x-2.6, y-4.4, .4), (x+2.6, y+2.8, 6.2), .22, col, ratio=.09)
        def sole(X): return smax(cap([X[0], X[1], 0*X[2]+.55], (x, y+.5, .55), (x, y-2.2, .55), 1.8, 1.65), np.abs(X[2]-.55)-.55, .2)
        sdf('leather', sole, (x-2.6, y-5, -.2), (x+2.6, y+3, 1.5), .22, '#18140f', ratio=.07)
        tube('leather', [uv((x-1.7, y+.3, 4.9)), uv((x, y-1.45, 4.9)), uv((x+1.7, y+.3, 4.9))], .26, 5, '#241a12', 4)
        for k in range(3): tube('leather', [(x-.7, -(y-1.25+k*.05), 3.1+k*.6), (x+.7, -(y-1.25+k*.05), 3.1+k*.6)], .14, 4, '#3a342e', smooth=False)