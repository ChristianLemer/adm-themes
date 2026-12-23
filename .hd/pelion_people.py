# Pelion's people: a student in chiton and himation (scribe), a helper with his satchel (adept), Argos the hoplite on his
# night round (watch). Rank: an Ephebos is bare-headed; a Mathetes wears a red fillet and carries a roll in his fold; a
# Sophos has a gilt laurel wreath and a gilt brooch.
from pelion_body import *

def pleats(X, n, a, z0, z1):  # hanging folds, deep at the hem z0, gone at z1
    th = np.arctan2(X[0], -X[1]); w = np.sin(n*th+.9*np.sin(X[2]*.35)+.5*np.sin(th*3)); return a*ramp(z1-X[2], 0, z1-z0)*(np.sign(w)*np.abs(w)**.7*.75+.25*np.sin(n*1.9*th))
def tunic(hem, wide=5.3, belt=21.6):  # a linen chiton: bloused over its belt, falling in pleats to the hem
    def f(X):
        q = smin(trunk(X), cap(X, (0, .3, belt), (0, .35, hem-2), 3.7, wide), 1.3)
        q = q-.35*g(X[2], belt+1.1, 1.1)+.25*g(X[2], belt-.4, .5)-pleats(X, 13, .42, hem, belt)-.12*np.sin(np.arctan2(X[0], -X[1])*17)*g(X[2], belt+1.6, 1.6); return smax(q, hem-X[2], .2)
    return f
def neckline(X): return smax(cap(X, (0, -3.2, 34.0), (0, 1.5, 33.6), 3.2, 2.6), -99+0*X[0], .1)
EDGE = lambda X: X[2]-25.2-1.45*X[0]  # the himation's upper edge: from under the right arm to the left shoulder
def wrap(body, hem, seat=False):  # the himation round it: its folds run up to the shoulder
    def f(X):
        s = EDGE(X); h = hem+1.5*np.sin(X[0]*.5+1)*(X[1] < 0)-.25*X[0]
        o = body(X)-.62-.3*np.sin(s*1.55+.35*X[0])*ramp(-s, .5, 3)*ramp(X[2], 13, 19)-pleats(X, 9, .5, hem, 20)-.5*g(s, -.9, .9)
        return smax(smax(smax(o, s, .25), h-X[2], .25), -(body(X)-.05), .1)
    return f
def dress(hem, himhem, seat=False, part=None, body=None):
    body = body or tunic(hem); cut = 18.2 if seat else hem-1
    sdf('cloth', lambda X: smax(smax(body(X), -neckline(X), .15), cut-X[2], .1), (-9, -8, cut-1), (9, 8, 34), .28, LINEN, part=part, ratio=.055)
    him = wrap(body, himhem); lo = (-10, -9, cut-1); hi = (10, 9, 35)
    c = (lambda X: smax(him(X), cut-X[2], .1)) if seat else him
    with ext(tint=2/4): sdf('cloth', c, lo, hi, .27, '#ffffff', part=part, ratio=.06)
    on = lambda X: body(X)-.62
    with ext(tint=4/4): sdf('cloth', strip(on, lambda X: mx([np.abs(EDGE(X)+2.0)-1.15+0*X[1], X[2]-31.9, cut-X[2]]), .62, .9), lo, hi, .24, '#ffffff', part=part, ratio=.07)  # the department's band
    with ext(tint=3/4):
        sdf('cloth', strip(on, lambda X: mx([np.abs(EDGE(X)+.25)-.42+0*X[1], X[2]-32.2, cut-X[2]]), .8, .9), lo, hi, .24, '#ffffff', part=part, ratio=.07)  # its border
        if not seat: sdf('cloth', strip(on, lambda X: np.abs(X[2]-(himhem+1.5*np.sin(X[0]*.5+1)*(X[1] < 0)-.25*X[0])-1.0)-.5+0*X[1]-0*X[0], .95, 1.4), lo, (10, 9, 20), .24, '#ffffff', part=part, ratio=.08)
def head(rankless=False, eyes='#5a4632'):
    face(eyes=eyes); curls()
    if rankless: return
    with ext(part=HEAD):
        with ext(rank=2): tube('cloth', [(3.72*math.sin(a), 3.98*math.cos(a)-.45, HZ+2.35+.35*math.cos(a)) for a in np.linspace(0, 2*math.pi, 25)], .38, 5, RED, 1, smooth=False)
        with ext(rank=3): laurel()  # no beard here: a hidden rank's part still shades what it covers
def beard(k=1., col=HAIR):  # short, along the jaw, round the mouth
    def f(X):
        A = np.abs(X[0]); o = smax(skin_field()(X)-.42, np.maximum(X[2]-(HZ-1.0+1.1*ramp(A, 1.6, 2.6)+1.2*ramp(X[1], -1.2, .3)), HZ-5.4*k-X[2]), .3); o = smax(o, X[1]-.9, .3)
        o = smax(o, -ell([A, X[1], X[2]], (0, -3.2, HZ-2.3), (1.0, 1.6, .42)), .15); return smax(o-.1*np.sin(X[0]*4)*np.sin(X[2]*4+X[1]*3), -skin_field()(X)-.3, .1)
    sdf('leather', f, (-4, -5, HZ-6.6), (4, 2, HZ+1.4), .17, col, ratio=.13)
def extras():  # rank 2: a roll in the himation's fold; rank 3: the gilt brooch on the shoulder
    with ext(rank=2), at(tr(-2.9, 4.6, 23.6), rot('y', .95)): roll(0, 0, 0, 7, .85, PAPYRUS, tie=RED)
    with ext(rank=3): disc(4.3, front(trunk, 4.3, 30.4)+1.3, 30.6, 1.15, .7, GILT, 'smooth', 12, .25); disc(4.3, front(trunk, 4.3, 30.4)+1.7, 30.6, .5, .5, RED, 'smooth', 8, .1)
def scribe():
    p = pull(-22, -4)
    for s in (-1, 1): calf(s*2.35, 0., .25, 13.4, p); sandal(s*2.35, .25, (0, 0, 0, .8))
    dress(9.6, 12.4, part=p); head(); extras()
    R_, L_ = (-5.35, .35, 29.4), (5.35, .35, 29.3)
    bare(R_, (-7.2, 1.0, 23.9), (-6.7, -1.6, 18.6), 1., -1); bare(L_, (7.3, .9, 23.7), (6.9, -1.7, 18.5), 1., 1)
    drape(R_, (-6.7, .8, 25.4), 2.35, 2.5, 1., -1, -.4, LINEN, 0); drape(L_, (7.3, .9, 23.7), 2.6, 3.0, 1., 1, .4, edge=3/4)
def stool():  # a diphros: turned legs, a linen cushion
    for a, b in ((-3.9, -3.6), (3.9, -3.6), (-3.9, 2.6), (3.9, 2.6)):
        with at(tr(a, b, 0)): lathe('wood', [(.55, 0), (.6, 1.2), (.95, 2), (.6, 2.8), (.75, 6.5), (1.05, 7.6), (.7, 8.4), (.9, 11)], 7, (0, 0, 0), WOODL)
    box('wood', -4.9, 4.9, -4.6, 3.6, 10.3, 11.5, WOOD, .3); box('cloth', -4.6, 4.6, -4.3, 3.3, 11.5, 12.9, RED, .55, seg=2)
def scribe_sit():
    dz = -4.2
    for s in (-1, 1): calf(s*2.8, -8.2, -8.5, 11.0, None); sandal(s*2.8, -8.7, STILL)
    def lap(X):  # the himation over the thighs, falling from the knees
        A = np.abs(X[0]); Y = [A, X[1], X[2]]; q = smin(cap(Y, (1.6, .4, 14.9), (2.5, -7.9, 14.8), 3.5, 3.0), cap(Y, (1.7, -8.1, 14.6), (2.4, -8.5, 7.6), 2.9, 3.3), 2.0)
        q = smin(q, ell(X, (0, .3, 16.6), (5.2, 4.1, 3.6)), 1.6); q = q-.32*np.sin(X[0]*2.1+X[1]*.35)*g(X[1], -5, 3.6)-.42*np.sin(X[0]*2.6+.6*np.sin(X[2]*.5))*ramp(13-X[2], 0, 5)-.2*np.sin(X[1]*1.7+X[0])*g(X[2], 15, 3)
        return smax(q, 7.7+.5*np.sin(X[0]*1.3)-X[2], .25)
    with ext(tint=2/4): sdf('cloth', lap, (-8, -14, 6), (8, 6, 21), .29, '#ffffff', ratio=.06)
    with ext(tint=3/4): sdf('cloth', strip(lap, lambda X: np.abs(X[2]-(7.7+.5*np.sin(X[0]*1.3))-.9)-.48+0*X[1], .28, .8), (-8, -14, 6), (8, 1, 11), .24, '#ffffff', ratio=.08)
    with at(tr(0, 0, dz)): dress(9.6, 12.4, True); head(); extras()
    for s in (-1, 1): bare((s*5.35, .35, 29.4+dz), (s*6.7, -2.9, 20.8), (s*3.5, -8.7, 21.7), 0., s, .5)
    drape((-5.35, .35, 29.4+dz), (-6.3, -1.8, 22.4), 2.35, 2.5, 0., -1, -.6, LINEN, 0); drape((5.35, .35, 29.3+dz), (6.7, -2.9, 20.8), 2.6, 2.9, 0., 1, .3, edge=3/4)
    stool()

# ---- the helper
def adept():
    with at(sc(.69)):
        p = pull(-22*.69, -4*.69); body = tunic(12.2, 5.6)
        for s in (-1, 1): calf(s*2.3, 0., .25, 15.4, p, '#d6a47a'); sandal(s*2.3, .25, (0, 0, 0, .8), '#d6a47a')
        with ext(tint=2/4): sdf('cloth', lambda X: smax(body(X), -neckline(X), .15), (-9, -8, 11), (9, 8, 34), .28, '#ffffff', part=p, ratio=.06)
        with ext(tint=3/4): sdf('cloth', strip(body, lambda X: np.abs(X[2]-13.4)-.6+0*X[0], .22, .7), (-9, -8, 11.6), (9, 8, 15), .24, '#ffffff', part=p, ratio=.09)
        with ext(tint=4/4): sdf('cloth', strip(body, lambda X: np.abs(X[2]-21.3)-.75+0*X[0], .3, .7), (-7, -6, 19.6), (7, 6, 23), .22, '#ffffff', ratio=.09)  # the belt, his department's
        with ext(tint=4/4): tube('cloth', [(1.6, front(body, 1.6, 21)+.5, 21), (2.0, front(body, 2., 18)+.7, 18), (1.7, front(body, 1.7, 15.6)+.8, 15.4)], .62, 5, '#ffffff', 3)
        face(col='#d6a47a', eyes='#6a5236'); curls('#5a3a1e', 2.0, 0, 1.15)
        for s in (-1, 1): drape((s*5.0, .35, 29.4), (s*6.3, .7, 25.6), 2.4, 2.6, 1., s, -.5)
        bare((-5.1, .35, 29.3), (-7.0, 1.0, 24.0), (-6.4, -1.9, 18.9), 1., -1, k=.92, skin='#d6a47a'); bare((5.1, .35, 29.3), (6.9, .2, 23.8), (3.6, -5.4, 23.0), .35, 1, 1.1, k=.92, skin='#d6a47a')
        # the satchel on its strap across him
        on = lambda X: body(X)-.1
        sdf('leather', strip(on, lambda X: mx([np.abs(X[2]-24.2+1.05*X[0]+0*X[1])-.55, X[2]-31.5, 17-X[2]]), .35, .6), (-8, -7, 16), (8, 7, 33), .22, '#6a4424', ratio=.09)
        with at(tr(7.1, -1.2, 15.6), rot('z', .12)): box('leather', -1.5, 1.5, -3.4, 3.4, -3, 3, '#8a5a30', .7, seg=2); box('leather', .4, 1.95, -3.6, 3.6, -.6, 3.2, '#7a4c28', .4); box('smooth', 1.9, 2.3, -.7, .7, -.9, .3, BRONZE, .15)
        with ext(part=(0, 0, .35, 0)), ext(rank=2):  # the rolls he carries on his arm
            for a, b, c in ((-.6, 6.6, 24.7), (-.2, 5.0, 24.9), (-.4, 5.9, 26.3)): roll(a, b, c, 10.5, .85, PAPYRUS, .12)
        with ext(rank=3, part=HEAD): laurel(n=11, s=.85)

# ---- Argos
def watch():
    with at(sc(1.12)):
        p = pull(-22, -5); CR = '#a8342a'
        for s in (-1, 1):
            calf(s*2.6, 0., .25, 15.6, p); sandal(s*2.6, .25, (0, 0, 0, .8), col='#4a2e1a')
            def greave(X, s=s): x = s*2.6; o = smin(cap(X, (x, .05, 11.6), (x, .5, 5.2), 2.0, 1.4), ell(X, (x, -.7, 12.2), (1.5, 1.6, 1.7)), .5); return smax(smax(o-.12*g(X[0]-x, 0, .25)*(X[1] < 0), np.abs(X[2]-9.0)-4.4, .15), -(o+.4), .05)
            sdf('metal', greave, (s*2.6-3, -4, 4), (s*2.6+3, 3.4, 14.4), .23, '#d8a050', part=p, ratio=.09)
        body = tunic(13.2, 5.4)
        sdf('cloth', lambda X: smax(body(X), X[2]-20, .1), (-9, -8, 12), (9, 8, 21), .28, CR, part=p, ratio=.07)
        cors = lambda X: smin(trunk(X), ell(X, (0, .2, 24.5), (4.5, 3.4, 5)), 1.0)-.55  # the linen corselet: stiff, a blue band, its flaps
        sdf('smooth', lambda X: smax(smax(cors(X), 19.2-X[2], .2), -cap(X, (0, -3.0, 34.2), (0, 1.5, 33.8), 3.0, 2.8), .2), (-9, -7, 18), (9, 7, 34), .28, '#e6dcc2', ratio=.055)
        band(lambda X: np.abs(X[2]-24.2)-.8+0*X[0], .16, .4, (-8, -7, 22), (8, 7, 26), BLUE, on=cors); band(lambda X: np.abs(X[2]-20.4)-.5+0*X[0], .2, .4, (-8, -7, 19), (8, 7, 22), BRONZE, 'smooth', on=cors)
        disc(0, front(cors, 0, 28)+.2, 28, 1.5, .6, GILT, 'smooth', 14, .2)
        for k in range(16):
            a = 2*math.pi*(k+.5)/16; x, y = 4.95*math.sin(a), 3.95*math.cos(a)-.2
            with at(tr(x, y, 17.4), rot('z', a), rot('x', -.1)): box('smooth', -.82, .82, -.2, .35, -2.5, 2.4, '#e6dcc2', .12); box('smooth', -.82, .82, .3, .5, -2.3, -1.7, BLUE, 0)
        for s in (-1, 1): drape((s*5.2, .35, 29.4), (s*6.6, .8, 25.6), 2.4, 2.6, .5, s, -.6, CR, 0)
        # the cloak on his back, pinned at the shoulders
        def cl(X):
            w = 5.2+.18*(31-X[2]); a = X[0]/w; o = np.abs(X[1]-(3.5+.1*(31-X[2])-1.2*a*a+.42*np.sin(X[0]*2.0)*ramp(31-X[2], 0, 9)))-.32; return smax(smax(o, np.abs(X[0])-w, .3), np.abs(X[2]-20.4)-11.6, .3)
        sdf('cloth', cl, (-11, 0, 8), (11, 9, 33), .27, CR, part=pull(-24, -6), ratio=.07)
        tube('cloth', [(-4.9, -2.6, 31.6), (-4.6, .9, 32.0), (-2.6, 3.1, 31.5), (0, 3.7, 30.7), (2.6, 3.1, 31.5), (4.6, .9, 32.0), (4.9, -2.6, 31.6)], .85, 7, CR, 4)
        # his face in the helmet's opening
        face(1.0, '#3a2414', eyes='#3a4a58')
        with ext(part=HEAD):
            beard(1.15, '#3a2414')
            def bowl(X): return smin(ell(X, (0, .25, HZ+1.5), (3.85, 4.35, 4.0)), ell(X, (0, .3, HZ-1.6), (3.65, 4.1, 4.6)), 1.0)
            def eyes_(X): A = np.abs(X[0]); return np.minimum(smax(ell([A, X[1], X[2]], (1.55, -4, HZ+.25), (1.35, 3.2, .85)), X[1], .1), smax(np.maximum(A-.62-.12*np.maximum(0, HZ-1-X[2]), X[2]-HZ+.9), X[1], .1))
            def helm(X):
                o = smax(bowl(X), -(bowl(X)+.5), .1); o = smin(o, smax(np.abs(X[0])-.42, np.maximum(np.abs(X[2]-HZ+.4)-1.7, np.abs(X[1]+4.15)-.42), .15), .25)
                return smax(smax(o, -eyes_(X), .12), np.maximum(HZ-4.6-.4*ramp(-X[1], 1, 4)-X[2], HZ-3.4+0*X[0]-X[2]-3*(X[1] < 1.5)), .15)
            sdf('metal', helm, (-5, -5.6, HZ-6.5), (5, 5.4, HZ+6.4), .19, '#dca452', ratio=.11)
            band(lambda X: np.abs(X[2]-HZ-1.95-.35*np.cos(X[0]*.8))-.22+0*X[1], .12, .3, (-5, -5.6, HZ+1), (5, 5.4, HZ+3.2), GILT, 'smooth', .18, .12, on=bowl)
            def crest(X):  # the horsehair arc, brow to nape
                r = np.sqrt((X[1]-.6)**2+(X[2]-HZ-.6)**2); a = np.arctan2(X[2]-HZ-.6, -(X[1]-.6)); o = smax(np.abs(r-6.6-.3*np.sin(a*.8))-1.75, np.abs(X[0])-.62-.12*np.sin(a*34), .2); return smax(smax(o, .42-a*(a > -1.2)-9*(a < -1.2)*0, .1), a-2.95, .1)
            sdf('leather', crest, (-1.4, -9, HZ-3), (1.4, 10.4, HZ+10), .2, '#b03426', ratio=.1)
            tube('smooth', [(0, 4.55*math.cos(a)-.6, HZ+.7+4.75*math.sin(a)) for a in np.linspace(.45, 2.9, 15)], .45, 5, BRONZE, 1, smooth=False)
        # the shield on his back: an eye painted on it
        with at(tr(0, -6.2, 22.6), rot('z', math.pi), rot('x', .06)):
            lathe('metal', [(.1, 1.9), (4, 1.5), (7.2, .5), (7.4, -.1), (8.6, -.1), (8.6, .45), (7.6, .75), (7.2, .85), (4, 1.85), (.1, 2.25)][::-1], 28, (0, 0, 0), '#d8a050', 'v', jit=.01)
            E = [(4.7*math.cos(a), 2.3*math.sin(a)*abs(math.sin(a))**.3) for a in np.linspace(0, 2*math.pi, 21)[:-1]]; prism('smooth', E, 1.6, 2.35, 0, '#f0ead8', 0); prism('smooth', circle(0, 0, 2.05, 16)[:-1], 1.7, 2.55, 0, BLUE, 0); prism('smooth', circle(0, 0, .95, 12)[:-1], 1.8, 2.7, 0, K, 0)
            tube('smooth', [(-5.2, 1.75, 2.0), (-2.4, 2.1, 3.6), (0, 2.2, 4.0), (2.4, 2.1, 3.6), (5.2, 1.75, 2.0)], .32, 5, K, 4)
        # the spear, upright in his right hand; the lantern held out in the other
        q = bare((5.4, .35, 29.3), (7.2, -.4, 23.8), (7.2, -5.0, 22.8), .25, 1, 1.35)
        with ext(part=q): tube('wood', [(7.3, 6.8, .4), (7.3, 6.8, 25), (7.3, 6.8, 47.4)], .42, 7, WOODL, 1, smooth=False); lathe('metal', [(.5, 46.6), (.62, 47.4), (.5, 48.2), (1.15, 49.4), (.7, 51.4), (.05, 53.4)], 6, (7.3, 6.8, 0), '#d8a050'); lathe('metal', [(.1, -.1), (.6, .8), (.5, 2)], 6, (7.3, 6.8, 0), BRONZE)
        q = bare((-5.4, .35, 29.3), (-7.2, -.2, 23.6), (-6.7, -5.2, 21.6), .8, -1, 1.35)
        with ext(part=q), at(tr(-6.6, 7.4, 0)):
            tube('metal', [(1.6*math.cos(a), 0, 19.4+1.9*math.sin(a)) for a in np.linspace(0, math.pi, 9)], .22, 5, BRONZE, 1, smooth=False); lathe('metal', [(.3, 20.2), (.7, 19.6), (2.3, 18.4), (2.3, 17.9)], 10, (0, 0, 0), '#d8a050'); lathe('metal', [(2.3, 12.4), (2.3, 13), (1.9, 13.2)], 10, (0, 0, 0), '#d8a050')
            with ext(e=.6): lathe('smooth', [(1.7, 13), (1.7, 18)], 10, (0, 0, 0), '#ffd48a', jit=0)
            for k in range(5): a = 2*math.pi*k/5+.3; tube('metal', [(2.05*math.cos(a), 2.05*math.sin(a), 12.8), (2.05*math.cos(a), 2.05*math.sin(a), 18.2)], .2, 4, BRONZE, 1, smooth=False)

PEOPLE = {'scribe': (scribe, (8000, 1000)), 'scribe_sit': (scribe_sit, (8000, 1000)), 'adept': (adept, (6300, 850)), 'watch': (watch, (8400, 1000))}
