# Pelion's bodies: the fields of a figure, its hands and face, bare arms and legs, hair (see pelion_kit.py for where they come from).
# Fields (sdf) are in Blender's axes, the front is -y; box, tube and lathe in (u, v, z).
import functools
from pelion_kit import *
from figures import strip, front, ramp

LIP, HZ, SKIN, HAIR = '#a86a50', 36.4, '#cf9a70', '#4a3018'  # HZ: the head's middle, standing; its chin at HZ-4.3
HEAD, STILL = (1, 0, 0, 0), (0, 0, 0, 0)
def g(x, c, w): return np.exp(-((x-c)/w)**2)  # a soft window: where a crease lies
def mx(a): return functools.reduce(np.maximum, a)
def uv(x): return (x[0], -x[1], x[2])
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
def face(wide=1., brow=HAIR, h=.17, ratio=.1, eyes='#5a4632', col=SKIN, turn_=HEAD):  # skin_field's head, its eyes, lids and brows
    def ink(V):
        A = np.abs(V[:, 0])/wide; y = V[:, 1]; z = V[:, 2]-HZ; c = np.tile(hexc(col), (len(V), 1))
        c[(y < -2.3) & (((A/1.05)**2+((z+2.33)/.42)**2) < 1)] = hexc(LIP); return c
    with ext(part=turn_):
        sdf('smooth', skin_field(wide), (-4.2, -4.8, HZ-6.6), (4.2, 4.2, HZ+4.8), h, colf=ink, ratio=ratio)
        for s in (-1, 1):
            x = s*1.15*wide
            lathe('smooth', [(.05, -.34), (.56, -.2), (.6, .1), (.4, .32), (.05, .38)], 10, (x, 2.55, .2+HZ), '#f0ece4', 'v', jit=0)
            disc(x, 2.96, HZ+.17, .29, .16, eyes, 'smooth', 10, .03); disc(x, 3.07, HZ+.17, .13, .1, '#0c0c10', 'smooth', 8, 0)
            tube('smooth', [(x-.68, 2.75, HZ+.3), (x-.3, 3.08, HZ+.5), (x+.3, 3.08, HZ+.5), (x+.68, 2.75, HZ+.3)], .15, 6, '#c08c70', 4)
            tube('leather', [(s*.45*wide, 3.28, HZ+.98), (s*1.25*wide, 3.28, HZ+1.2), (s*2.05*wide, 2.6, HZ+.98)], .19, 5, brow, 4)
def pull(lo_, hi_=0.):  # how a leg or a hem goes with the step: 0 at the hip, 1 at the foot
    def part(P): o = np.zeros((len(P), 4)); o[:, 3] = .8*ramp(-P[:, 2], lo_, hi_); return o
    return part
def curls(col=HAIR, high=2.2, long=0., size=1.):  # short hair in curls, its line over the brow and round the ears; long: how far down the nape
    def f(X):
        o = ell(X, (0, .45, HZ+.75), (3.35, 3.6, 3.7)); line = HZ+high-4.4*ramp(X[1], -2.2, 1.4)-(1.0+long)*ramp(X[1], 1.4, 3.2)
        o = o-.26*np.sin(X[0]*3.3/size+.8*np.sin(X[2]*2))*np.sin(X[1]*3.1/size)*np.sin(X[2]*3.2/size+1)-.05; o = smax(o, line-X[2], .35); return smax(o, -ell(X, (0, .3, HZ+.3), (2.8, 3.05, 3.2)), .1)
    with ext(part=HEAD): sdf('leather', f, (-4.6, -4.4, HZ-5-long), (4.6, 5, HZ+5.2), .2, col, ratio=.12)
def bare(S, E, Wr, weight, side, curl=.9, k=1., skin=SKIN, ring=None):  # a bare arm from the shoulder, its hand. weight: how far it goes with the walk
    S, E, Wr = (np.array(x, float) for x in (S, E, Wr)); q = [0, 0, 0, 0]; q[1 if side < 0 else 2] = weight; u = (E-S)/np.linalg.norm(E-S); w = (Wr-E)/np.linalg.norm(Wr-E)
    def f(X):
        o = smin(cap(X, S, S+(E-S)*.45, 1.75*k, 1.6*k), cap(X, S+(E-S)*.4, E, 1.55*k, 1.2*k), .8); o = smin(o, cap(X, E, E+(Wr-E)*.4, 1.25*k, 1.38*k), .5); return smin(o, cap(X, E+(Wr-E)*.35, Wr, 1.35*k, .85*k), .6)
    with ext(part=tuple(q)):
        sdf('smooth', f, np.minimum(np.minimum(S, E), Wr)-2.4*k, np.maximum(np.maximum(S, E), Wr)+2.4*k, .24, skin, ratio=.09)
        hand(Wr-w*.2, w, (-side, 0, .25), curl, skin)
        if ring: tube('smooth', [uv(Wr-w*1.7), uv(Wr-w*.9)], 1.08*k, 12, ring, 1, smooth=False)
    return tuple(q)
def drape(S, E, r0, r1, weight, side, over=1.2, col='#ffffff', tint=2/4, edge=None):  # cloth over a shoulder and down the arm to its open edge
    S, E = np.array(S, float), np.array(E, float); u = (E-S)/np.linalg.norm(E-S); q = [0, 0, 0, 0]; q[1 if side < 0 else 2] = weight; L = np.linalg.norm(E-S)+over
    def part(P): o = np.zeros((len(P), 4)); o[:, 1 if side < 0 else 2] = weight*ramp(np.linalg.norm(P-S, axis=1), 1, 5); return o
    def f(X):
        t = sum((X[i]-S[i])*u[i] for i in range(3)); a = np.arctan2(X[1]-S[1]-u[1]*t, X[0]-S[0]-u[0]*t); o = cap(X, S, S+u*(L+3), r0, r1)-.24*np.sin(a*5+t*.5)*ramp(t, 0, 4)-.12*np.sin(t*2.3+a)
        return smax(smax(o, t-L, .3), -smax(cap(X, S, S+u*(L+3), r0-.6, r1-.6), 2.5-t, .3), .15)
    with ext(tint=tint): sdf('cloth', f, np.minimum(S, E)-r0-2.6, np.maximum(S, E)+r0+2.6, .27, col, part=part, ratio=.07)
    if edge is not None:
        def rim(X): t = sum((X[i]-S[i])*u[i] for i in range(3)); return smax(smax(cap(X, S, S+u*(L+3), r0+.32, r1+.32), np.abs(t-L+.55)-.45, .15), -cap(X, S, S+u*(L+3), r0-.4, r1-.4), .1)
        with ext(tint=edge, part=tuple(q)): sdf('cloth', rim, np.minimum(S, E)-r0-2.6, np.maximum(S, E)+r0+2.6, .24, '#ffffff', ratio=.09)
def calf(x, y0, y, z1, part, skin=SKIN, k=1.):  # a bare leg from under the hem at z1 to the ankle
    def f(X):
        o = smin(cap(X, (x, y0, z1), (x, y-.15, 11.2), 2.1*k, 1.65*k), cap(X, (x, y+.35, 9.0), (x, y+.2, 3.2), 1.72*k, 1.0*k), .8); return smin(o, ell(X, (x, y-.9, 11.4), (1.1*k, 1.0, 1.2)), .5)
    sdf('smooth', f, (x-3, min(y0, y)-3.4, 1.6), (x+3, max(y0, y)+3.4, z1+2.4), .28, skin, part=part, ratio=.08)
def sandal(x, y, part, skin=SKIN, col='#6a4424'):  # a foot on its sole, the thongs up the ankle
    with ext(part=part):
        def ft(X):
            o = smin(cap(X, (x, y+.5, 1.9), (x, y-2.3, 1.25), 1.15, .85), cap(X, (x, y+.3, 1.9), (x, y+.25, 4.4), 1.05, 1.0), .7); o = smin(o, ell(X, (x, y-2.9, 1.15), (1.35, 1.1, .6)), .4)
            return smax(o, .6-X[2], .1)
        sdf('smooth', ft, (x-2.4, y-4.8, .2), (x+2.4, y+2.6, 5.4), .2, skin, ratio=.1)
        def sole(X): return smax(cap([X[0], X[1], 0*X[2]+.35], (x, y+.5, .35), (x, y-2.7, .35), 1.5, 1.5), np.abs(X[2]-.35)-.35, .12)
        sdf('leather', sole, (x-2.4, y-5, -.2), (x+2.4, y+2.8, 1.2), .2, col, ratio=.07)
        for z, r in ((3.0, 1.3), (4.4, 1.22), (5.8, 1.32)): tube('leather', [(x+r*math.cos(a), -(y+.25)+r*math.sin(a), z+.25*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)], .2, 4, col, 1, smooth=False)
        tube('leather', [(x-1.25, -(y-1.6), 1.0), (x, -(y-1.7), 2.35), (x+1.25, -(y-1.6), 1.0)], .24, 4, col, 4); tube('leather', [(x, -(y-3.4), 1.6), (x, -(y-1.7), 2.4), (x, -(y-.9), 3.3)], .2, 4, col, 3)
def laurel(z=HZ+2.0, r=(3.75, 4.05), col=GILT, col2=GILT, tilt=.5, n=13, s=.95):  # a wreath, its two branches meeting over the brow
    for q in (-1, 1): leaves([(q*r[0]*math.sin(a), r[1]*math.cos(a)-.45, z+tilt*math.cos(a)) for a in np.linspace(2.9, .12, 9)], n, s, col, col2)
    tube('smooth', [(r[0]*math.sin(a), r[1]*math.cos(a)-.45, z+tilt*math.cos(a)) for a in np.linspace(0, 2*math.pi, 25)], .2, 4, col, 1, smooth=False)
