# Breaking Bad's people, stylised figures of our own: the cook in a hooded suit (scribe), the lab assistant in his white coat
# (adept), the night man with his torch (watch), the boss under his hat (MAGOS). Rank: an Assistant is a dark visor, a Partner
# shows his face and wears an air pack, a Cook adds glasses, a goatee and twin bottles.
from breakingbad_body import *

RUBBER, SKINB, HAIRD = '#26282b', '#e8bd96', '#2a2320'

def face(wide=1., brow=HAIRD, h=.17, ratio=.1, eyes='#5a4632', col=SKINB):  # skin_field's head, its eyes, lids and brows
    def ink(V):
        A = np.abs(V[:, 0])/wide; y = V[:, 1]; z = V[:, 2]-HZ; c = np.tile(hexc(col), (len(V), 1))
        c[(y < -2.3) & (((A/1.05)**2+((z+2.33)/.42)**2) < 1)] = hexc(LIP); return c
    with ext(part=HEAD):
        sdf('smooth', skin_field(wide), (-4.2, -4.8, HZ-6.6), (4.2, 4.2, HZ+4.8), h, colf=ink, ratio=ratio)
        for s in (-1, 1):
            x = s*1.15*wide
            lathe('smooth', [(.05, -.34), (.56, -.2), (.6, .1), (.4, .32), (.05, .38)], 10, (x, 2.55, .2+HZ), '#f0ece4', 'v', jit=0)
            disc(x, 2.96, HZ+.17, .29, .16, eyes, 'smooth', 10, .03); disc(x, 3.07, HZ+.17, .13, .1, '#0c0c10', 'smooth', 8, 0)
            tube('smooth', [(x-.68, 2.75, HZ+.3), (x-.3, 3.08, HZ+.5), (x+.3, 3.08, HZ+.5), (x+.68, 2.75, HZ+.3)], .15, 6, '#c08c70', 4)
            tube('leather', [(s*.45*wide, 3.28, HZ+.98), (s*1.25*wide, 3.28, HZ+1.2), (s*2.05*wide, 2.6, HZ+.98)], .19, 5, brow, 4)
def goatee(col='#6b4a30'):  # round the mouth, down to the chin
    tube('leather', [(-1.25, 3.0, HZ-3.0), (-1.2, 3.12, HZ-2.0), (-.55, 3.52, HZ-1.62), (.55, 3.52, HZ-1.62), (1.2, 3.12, HZ-2.0), (1.25, 3.0, HZ-3.0)], .28, 6, col, 4)
    sdf('leather', lambda X: ell(X, (0, -2.5, HZ-3.65), (1.35, 1.0, .85)), (-2, -4, HZ-5), (2, -1, HZ-2.4), .16, col, ratio=.2)
def glasses(col=K, lens=None):
    for s in (-1, 1):
        ring('metal', circle(s*1.27, HZ+.15, .98, 14), circle(s*1.27, HZ+.15, .8, 14), 3.5, 3.75, col)
        if lens: disc(s*1.27, 3.55, HZ+.15, .9, .2, lens, 'smooth', 14, .04)
        tube('metal', [(s*2.2, 3.6, HZ+.3), (s*3.2, 1.6, HZ+.3), (s*3.3, .1, HZ-.1)], .11, 4, col, 3)
    tube('metal', [(-.34, 3.75, HZ+.4), (0, 3.9, HZ+.5), (.34, 3.75, HZ+.4)], .11, 4, col, 3)
def crop(col=HAIRD, high=2.3, wide=1.):  # short hair: a cap with its hairline
    Q = (0, .45, HZ+.7)
    def f(X):
        o = ell(X, Q, (3.2*wide, 3.45, 3.55)); line = HZ+high-4.4*ramp(X[1], -2.2, 1.4)-1.0*ramp(X[1], 1.6, 3.4)
        o = o-.07*np.sin(X[0]*6+X[1]*3); o = smax(o, line-X[2], .2); return smax(o, -ell(X, (0, .3, HZ+.3), (2.8*wide, 3.05, 3.2)), .1)
    with ext(part=HEAD): sdf('leather', f, (-4.4, -3.8, HZ-4), (4.4, 4.6, HZ+5), .2, col, ratio=.1)

# ---- the cook
def bulk(X):  # the suit: loose over the chest, bloused at the waist
    x, y, z = X; A = np.abs(x)
    q = smin(ell(X, (0, .2, 27.2), (5.5, 3.9, 5.0)), cap([A, y, z], (1.2, .3, 29.9), (4.7, .35, 29.1), 2.4), 1.8)
    q = smin(q, ell(X, (0, .1, 21.6), (5.2, 3.9, 4.2)), 2.2); th = np.arctan2(x, -y)
    q = q-.22*np.sin(z*2.3+1.8*np.sin(th*2))*g(z, 22.5, 2.6)-.14*np.sin((z-A*1.3)*2.4)*g(z, 27.6, 1.5)*g(A, 3.9, 1.5)
    return smax(q, 18.2-z, .5)
def hoodf(X, k=0.):  # the hood: a round crown running down into the shoulders
    q = smin(ell(X, (0, .45, 36.9), (4.35-k, 4.55-k, 4.95-k)), ell(X, (0, .4, 32.6), (4.1-k, 3.6-k, 3.0-k)), 1.5)
    q = q-.1*np.sin(X[2]*3+X[0])*g(X[2], 32.4, .9); return smax(q, 30.9-X[2], .4)
def gap(X, w=2.75, lo=33.6, hi=39.1, r=1.1):  # the visor's window: a rounded box looking south
    a = np.abs(X[0])-w+r; b = np.abs(X[2]-(lo+hi)/2)-(hi-lo)/2+r; o = np.sqrt(np.maximum(a, 0)**2+np.maximum(b, 0)**2)+np.minimum(np.maximum(a, b), 0)-r; return smax(o, X[1]+.2, .1)
def suit_top():
    with ext(tint=2/4): sdf('cloth', bulk, (-9, -6, 17), (9, 6, 34), .3, SUIT, ratio=.055)
    with ext(part=HEAD):
        with ext(tint=2/4): sdf('cloth', lambda X: smax(smax(hoodf(X), -hoodf(X, .5), .1), -gap(X), .15), (-6, -6, 30), (6, 6, 43), .26, SUIT, ratio=.075)
        sdf('leather', lambda X: smax(strip(hoodf, lambda X: gap(X, 3.05, 33.3, 39.4, 1.3), .32, .7)(X), -gap(X, 2.55, 33.85, 38.85, .95), .1), (-5, -6, 32), (5, 1, 41), .19, RUBBER, ratio=.12)  # its rubber rim
        sdf('smooth', lambda X: smax(smax(hoodf(X, 1.5), -hoodf(X, 2.1), .05), gap(X, 3.0, 33.2, 39.5), .05), (-5, -6, 32), (5, 1, 41), .22, '#1c2830', ratio=.1)  # the dark glass, set back
        band(lambda X: mx([np.abs(X[0])-.16+0*X[2], .6-X[1]]), .16, .3, (-1, 0, 31), (1, 6, 42.6), '#8d989e', ratio=.14, on=hoodf)  # the seam over the crown
    # the zip under its flap, the taped seam, the chest badge
    band(lambda X: mx([np.abs(X[0])-.3+0*X[2], X[1], 20.4-X[2]+0*X[0], X[2]-31.2]), .22, .32, (-1, -6, 20), (1, -1, 32), RUBBER, 'smooth', .16, on=bulk)
    with ext(tint=4/4): band(lambda X: mx([np.abs(X[0]-2.7)-.95+0*X[2], X[1], np.abs(X[2]-28.2)-.95]), .24, .36, (1, -6, 26.6), (5, -1, 30), ratio=.14, on=bulk)
    with ext(tint=4/4): band(lambda X: mx([np.abs(X[2]-29.0)-.6+0*X[0], .6-X[1], np.abs(X[0])-4.2]), .24, .36, (-6, 0, 27.6), (6, 6, 30.4), ratio=.1, on=bulk)  # the department's stripe on the back
def inside():  # who is behind the visor
    with at(tr(0, 1.62, HZ-.1), sc(.8), tr(0, 0, -HZ)):
        with ext(rank=2):
            face(h=.19, ratio=.12); band(lambda X: mx([np.abs(X[2]-HZ-2.6)-.75+0*X[0], X[1]+1.2]), .14, .3, (-4, -5, HZ+1), (4, 0, HZ+4), HAIRD, 'leather', ratio=.16, on=lambda X: ell(X, (0, .3, HZ+.7), (2.95, 3.2, 3.45)))
        with ext(rank=3, part=HEAD):
            sdf('smooth', lambda X: smax(ell(X, (0, .2, HZ+1.5), (2.95, 3.5, 2.95)), HZ+1.55-X[2], .25), (-4, -4.6, HZ+1), (4, 1, HZ+5), .2, SKINB, ratio=.13); goatee(); glasses(K)
def pack():  # rank 2: the air pack on its belt; rank 3: twin bottles, their valves and hoses
    with ext(rank=2):
        band(lambda X: np.abs(X[2]-20.9)-.6+0*X[0], .34, .5, (-7, -6, 19), (7, 6, 23), RUBBER, 'leather', on=bulk); yb = -front(bulk, 0, 21, True)
        box('metal', -2.4, 2.4, -yb-2.2, -yb-.2, 18.9, 23.2, STEEL, .6, seg=2); cyl('smooth', (0, -yb-2.3, 21), 1.35, .5, 14, .1, K, 'v')
        yf = front(bulk, 0, 20.9); box('metal', -.9, .9, yf+.2, yf+.9, 20.1, 21.7, CHROME, .25)
    with ext(rank=3):
        for s in (-1, 1):
            lathe('smooth', [(.1, 23.6), (1.2, 23.8), (1.55, 24.6), (1.55, 30.4), (1.1, 31.4), (.5, 31.7), (.5, 32.3)], 14, (s*1.75, -5.4, 0), YELLOW, jit=0)
            for z in (25.4, 29.4): lathe('metal', [(1.55, -.35), (1.72, -.2), (1.72, .2), (1.55, .35)], 14, (s*1.75, -5.4, z), K)
            tube('leather', [(s*1.75, -5.4, 32.2), (s*3.4, -4.9, 32.8), (s*4.6, -2.0, 31.9), (s*3.9, 2.0, 31.2), (s*3.3, 4.1, 29.4)], .34, 6, K, 5, rib=1)
            band(lambda X, s=s: mx([np.abs(X[0]-s*3.7)-.5+0*X[2], X[1]+0*X[2], 23.4-X[2]]), .3, .42, (s*3.7-1.5, -6, 23), (s*3.7+1.5, 1, 32.4), RUBBER, 'leather', ratio=.13, on=bulk)
        box('metal', -3.5, 3.5, -4.5, -3.7, 24.4, 30, IRON, .3)
RS = (2.75, 2.3, 1.75)
def scribe():
    def part(P): o = np.zeros((len(P), 4)); o[:, 3] = .8*ramp(-P[:, 2], -18, -4); return o
    legs([((s*2.3, .15, 19.4), (s*2.8, -.15, 11.4), (s*3.0, .5, 4.6)) for s in (-1, 1)], part, r=(3.0, 2.5, 2.2))
    for s in (-1, 1): boot(s*3.0, .2, (0, 0, 0, .8), RUBBER)
    suit_top(); inside(); pack()
    for s in (-1, 1): arm((s*5.3, .35, 29.0), (s*7.5, 1.1, 23.8), (s*7.3, -.8, 18.2), 1., s, r=RS, skin='#3f5f86', cuff=RUBBER)
def stool():
    for k in range(4): a = math.pi/4+k*math.pi/2; tube('metal', [(1.6*math.cos(a), -.6+1.6*math.sin(a), 11), (4.3*math.cos(a), -.6+4.3*math.sin(a), .2)], .42, 7, STEEL, smooth=False)
    tube('metal', [(3.4*math.cos(k*math.pi/8), -.6+3.4*math.sin(k*math.pi/8), 4.2) for k in range(17)], .28, 5, CHROME, smooth=False)
    lathe('leather', [(.6, 10.8), (4.7, 11), (5.1, 11.8), (4.8, 12.8), (.1, 13)], 20, (0, -.6, 0), '#39424a')
def scribe_sit():
    dz = -4.2; legs([((s*2.4, .3, 15.4), (s*3.2, -8.0, 15.2), (s*3.3, -8.3, 4.6)) for s in (-1, 1)], None, r=(3.0, 2.5, 2.2))
    for s in (-1, 1): boot(s*3.3, -8.6, STILL, RUBBER)
    with at(tr(0, 0, dz)): suit_top(); inside(); pack()
    for s in (-1, 1): arm((s*5.3, .35, 29.0+dz), (s*6.9, -2.9, 20.9), (s*3.6, -8.6, 21.6), 0., s, .55, r=RS, skin='#3f5f86', cuff=RUBBER)
    stool()

# ---- the lab assistant
def coatf(X):  # a lab coat to the knee, hung from the shoulders
    q = smin(trunk(X), cap(X, (0, .3, 22), (0, .35, 10), 4.0, 5.2), 1.6); th = np.arctan2(X[0], -X[1]); return q-.28*np.sin(th*7+.6)*ramp(20-X[2], 0, 8)
def adept():
    with at(sc(.69)):
        def part(P): o = np.zeros((len(P), 4)); o[:, 3] = .8*ramp(-P[:, 2], -18*.69, -4*.69); return o
        legs([((s*2.1, .15, 19.8), (s*2.4, -.15, 11.4), (s*2.7, .5, 4.4)) for s in (-1, 1)], part, '#4a6a94', 0, (2.4, 2.0, 2.0))
        for s in (-1, 1): boot(s*2.7, .2, (0, 0, 0, .8), '#3a2c24')
        sdf('cloth', trunk, (-8, -5, 18), (8, 5, 33), .34, '#cfdbe6', ratio=.05)  # his shirt, the green tie in the department's colour
        with ext(tint=4/4): band(lambda X: mx([np.abs(X[0])-(.34+.5*ramp(31-X[2], 0, 6))+0*X[2], X[1], 22.6-X[2]+np.abs(X[0])+0*X[1], X[2]-31]), .4, .5, (-2, -6, 22), (2, -1, 32), ratio=.18)
        for s in (-1, 1): tube('cloth', [(s*.4, front(trunk, s*.4, 31.6)+.3, 31.7), (s*1.5, front(trunk, s*1.5, 31)+.35, 30.8), (s*2.5, front(trunk, s*2.5, 31)+.1, 31.5)], .36, 6, '#dfe8ef', 4)
        openf = lambda z: .9+np.clip(z-23, 0, 9)*.26+np.clip(20-z, 0, 10)*.12
        def hem(P): o = np.zeros((len(P), 4)); o[:, 3] = .45*ramp(-P[:, 2], -18*.69, -9*.69); return o
        with ext(tint=2/4): sdf('cloth', shell(coatf, .75, openf, 10.6, 34), (-9, -8, 9.6), (9, 8, 35), .32, '#ffffff', part=hem, ratio=.075)
        with ext(tint=3/4): sdf('cloth', shell(coatf, 1.0, lambda z: openf(z)+.1, 10.4, 11.6), (-9, -8, 9.6), (9, 8, 12.6), .26, '#ffffff', part=hem, ratio=.12)  # the hem's trim, his rank's
        with ext(tint=2/4):
            for s in (-1, 1):
                tube('cloth', [(s*float(openf(z)+.5), front(trunk, s*float(openf(z)+.5), z)+.95, z) for z in (24, 26.5, 29, 31)], .5, 6, '#e2e6ea', 4)
                for z, w in ((27.4, 1.1), (20.6, 1.5)): y = front(coatf, s*2.9, z); box('cloth', s*2.9-w, s*2.9+w, y+.3, y+1.15, z-1.3, z+1.1, '#e8ecef', .2)
        with ext(tint=2/4): tube('cloth', [(-2.7, 1.9, 31.9), (-2.7, -.6, 32.7), (0, -2.7, 32.9), (2.7, -.6, 32.7), (2.7, 1.9, 31.9)], .55, 7, '#e2e6ea', 5)
        face(col='#dcae88'); crop('#2c2420')
        for s in (-1, 1): arm((s*5.0, .35, 29.3), (s*7.1, 1.0, 24.0), (s*6.6, -2.2, 18.8), 1., s, band=False, r=(2.45, 2.0, 1.65), skin='#dcae88')
        with ext(rank=2):  # pens, a clipboard under the arm
            for i, c in enumerate((RED, BLUE)): y = front(coatf, 2.6+i*.7, 28.6); cyl('smooth', (2.6+i*.7, y+.8, 29), .22, 2, 6, 0, c)
            with ext(part=(0, .9, 0, 0)), at(tr(-7.1, 2.4, 18.4), rot('y', .12)): box('smooth', -.35, .35, -3, 3, -4, 4, '#8a5a2e', .15); box('parch', .3, .6, -2.5, 2.5, -3.6, 3, PAPER, 0)
        with ext(rank=3, part=HEAD):  # his safety goggles, pushed up on the hair
            tube('leather', [(3.45*math.sin(a), 3.6*math.cos(a)-.45, HZ+2.5) for a in np.linspace(-2.9, 2.9, 15)], .3, 5, K, 1, smooth=False)
            for s in (-1, 1): cyl('smooth', (s*1.4, 3.2, HZ+2.75), 1.25, 1, 14, .2, YELLOW, 'v'); disc(s*1.4, 3.75, HZ+2.75, .95, .16, '#9adcff', 'smooth', 14, 0)

# ---- the night man
def watch():
    JK, JD = '#c9ae80', '#a68c60'
    with at(sc(1.1)):
        def part(P): o = np.zeros((len(P), 4)); o[:, 3] = .8*ramp(-P[:, 2], -20, -4); return o
        legs([((s*2.3, .15, 19.8), (s*2.8, -.15, 11.4), (s*3.15, .5, 4.4)) for s in (-1, 1)], part, '#3c4148', 0, (2.6, 2.1, 2.05))
        for s in (-1, 1): boot(s*3.15, .2, (0, 0, 0, .8), '#1d1a18')
        def body(X): return smin(trunk(X), ell(X, (0, -.5, 23.4), (4.6, 3.5, 3.6)), 1.2)
        sdf('cloth', body, (-8, -6, 18), (8, 5, 33), .32, '#3a3d42', ratio=.055)
        op = lambda z: .7+np.clip(z-25, 0, 7)*.24
        sdf('cloth', shell(body, .9, op, 18.6, 34), (-9, -7, 17.6), (9, 7, 35), .3, JK, ratio=.075)
        band(lambda X: mx([np.abs(X[2]-19.2)-.65+0*X[0], op(X[2])-np.abs(X[0])-np.where(X[1] > 0, 9, 0)]), 1.1, .5, (-8, -7, 18), (8, 7, 21), JD, on=body)
        for s in (-1, 1):
            tube('cloth', [(s*.6, 4.0, 30.2), (s*2.0, 2.9, 31.7), (s*2.6, .2, 32.4), (s*1.6, -2.4, 32.5), (0, -2.9, 32.5)], .62, 7, JD, 5)
            y = front(body, s*3, 24); box('cloth', s*3-1.2, s*3+1.2, y+.7, y+1.35, 23.4, 24.1, JD, .15)
        face(1.05, '#8a857c', col='#d8a888', eyes='#4a5a68')
        with ext(part=HEAD): tube('leather', [(-1.5, 3.05, HZ-2.1), (-.6, 3.62, HZ-1.65), (.6, 3.62, HZ-1.65), (1.5, 3.05, HZ-2.1)], .3, 6, '#8a857c', 4)
        crop('#8a857c', 2.0, 1.02)
        with ext(part=HEAD):  # a flat cap, its brim to the front
            sdf('cloth', lambda X: smax(ell(X, (0, .1, HZ+2.3), (3.9, 4.3, 2.6)), HZ+1.75-X[2], .3), (-5, -5, HZ+1), (5, 5, HZ+6), .22, '#33363b', ratio=.1)
            sdf('cloth', lambda X: smax(ell(X, (0, -2.7, HZ+2.0), (3.1, 3.2, .5)), X[1]+1.6, .2), (-4, -7, HZ+1), (4, 0, HZ+3.2), .16, '#25272b', ratio=.12)
            band(lambda X: np.abs(X[2]-HZ-2.15)-.4+0*X[0], .12, .3, (-5, -5, HZ+1.4), (5, 5, HZ+3), '#25272b', on=lambda X: ell(X, (0, .1, HZ+2.3), (3.9, 4.3, 2.6)))
        arm((5.2, .35, 29.3), (7.3, 1.0, 24.0), (7.3, -.9, 18.4), .8, 1, 1.2, (2.6, 2.1, 1.75), 0, JK, False, skin='#d8a888', cuff=JD)
        arm((-5.2, .35, 29.3), (-7.2, .4, 23.8), (-6.6, -5.0, 22.2), .8, -1, 1.3, (2.6, 2.1, 1.75), 0, JK, False, skin='#d8a888', cuff=JD)
        with ext(part=(0, .8, 0, 0)):  # the torch
            cyl('metal', (-6.4, 8.4, 21.7), .75, 7, 12, .2, K, 'v'); lathe('metal', [(.75, 0), (1.45, 1.4), (1.45, 2.2), (1.1, 2.2), (1, 1.6)], 14, (-6.4, 11.4, 21.7), CHROME, 'v')
            with ext(e=.6): disc(-6.4, 13.3, 21.7, 1.1, .3, '#fff4d0', 'smooth', 14, .05)

# ---- the boss
def magos():
    CO, COD, S_, dz = '#3f434a', '#2c2f35', 1.27, -10.6
    legs([((s*2.9, .4, 15.0), (s*4.3, -8.4, 14.8), (s*4.5, -8.6, 4.4)) for s in (-1, 1)], None, '#b89f78', 0, (3.1, 2.5, 2.15))
    for s in (-1, 1): boot(s*4.5, -8.9, STILL, '#2a211b')
    with at(tr(0, 0, dz), sc(S_)):
        sdf('cloth', trunk, (-8, -5, 18), (8, 5, 33), .32, '#4f7f4c', ratio=.055)
        for s in (-1, 1): tube('cloth', [(s*.4, front(trunk, s*.4, 31.6)+.3, 31.6), (s*1.6, front(trunk, s*1.6, 31)+.4, 30.6), (s*2.6, front(trunk, s*2.6, 31)+.1, 31.5)], .4, 6, '#62975e', 4)
        op = lambda z: .8+np.clip(z-22, 0, 10)*.26
        sdf('cloth', shell(trunk, .95, op, 18.4, 34), (-9, -7, 17.4), (9, 6, 35), .3, CO, ratio=.075)
        for s in (-1, 1):
            tube('cloth', [(s*float(op(z)+.5), front(trunk, s*float(op(z)+.5), z)+1.05, z) for z in (22, 25, 27.5, 29.5, 31.2)], .62, 6, COD, 4)
            y = front(trunk, s*3, 22.4); box('cloth', s*3-1.2, s*3+1.2, y+.7, y+1.3, 21.9, 22.6, COD, .15)
        tube('cloth', [(-2.7, 2.1, 31.9), (-2.8, -.6, 32.8), (0, -2.8, 33), (2.8, -.6, 32.8), (2.7, 2.1, 31.9)], .62, 7, COD, 5)
        face(1.02, '#4a3626', col='#deb08c')
        with ext(part=HEAD):
            goatee('#5c4230'); glasses('#101114', '#15171b')
            # the hat: a flat crown with its dent, a band, a short brim turned up
            def crown(X): return smax(smax(ell([X[0], X[1], 0*X[2]], (0, .3, 0), (3.75-0, 4.05, 9)), np.abs(X[2]-HZ-4.0)-1.75, .45), -(ell(X, (0, .3, HZ+6.6), (2.9, 3.2, 1.25))), .25)
            sdf('cloth', crown, (-5, -5, HZ+1.6), (5, 5.4, HZ+6.6), .2, '#1c1d20', ratio=.1)
            band(lambda X: np.abs(X[2]-HZ-3.0)-.55+0*X[0], .12, .3, (-5, -5, HZ+2), (5, 5.4, HZ+4.2), '#59636a', on=crown)
            def brim(X):
                r = np.sqrt((X[0]/5.3)**2+((X[1]-.3)/5.6)**2); return smax(np.abs(X[2]-(HZ+2.2+.75*np.clip(np.abs(X[0])/5.3-.45, 0, 1)-.25*r*r))-.2, (r-1)*5, .15)
            sdf('cloth', brim, (-6, -6.2, HZ+1.2), (6, 6.8, HZ+3.6), .18, '#1c1d20', ratio=.09)
    for s in (-1, 1):
        Sh, E, Wr = (s*6.7, .4, 26.4), (s*8.9, -1.6, 20.0), ((-5.2, -6.8, 19.4) if s < 0 else (4.8, -7.4, 18.5)); arm(Sh, E, Wr, 0., s, .9 if s < 0 else .5, (3.0, 2.4, 1.9), 0, CO, False, skin='#deb08c', cuff=COD)
    with at(tr(-3.6, 9.4, 19.9), rot('x', .7), rot('z', -.3)): box('smooth', -1.1, 1.1, -2, 2, -.3, .3, K, .2, jit=0); lit(-.8, .8, -1.5, .4, .3, .42, SCR, .4)  # the phone

PEOPLE = {'scribe': (scribe, (11000, 1100)), 'scribe_sit': (scribe_sit, (11000, 1100)), 'adept': (adept, (9000, 900)), 'watch': (watch, (9500, 1000)), 'MAGOS': (magos, (11000, 1100))}
