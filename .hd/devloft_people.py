# Dev Loft's people, stylised figures of our own. The session (scribe): a T-shirt, jeans, trainers, a badge on a lanyard in the
# department's colour; an open hoodie from the standard rank, headphones for the high one. The helper (adept) with a laptop and
# a mug, the person on call at night (watch) in a cardigan with a thermos and a lantern, the lead (MAGOS) in a jumper, a laptop
# on their knees.
from workplace_people import *

JEAN, JEAND, SOLE = '#4a6285', '#39424f', '#f1efe9'
def shoe(x, y, part, col):  # a trainer: its white sole and laces
    with ext(part=part):
        up = lambda X: smax(smax(smin(cap(X, (x, y+.3, 1.9), (x, y-2.2, 1.35), 1.5, 1.3), cap(X, (x, y+.4, 2), (x, y+.4, 4.2), 1.5, 1.5), .7), .9-X[2], .2), X[2]-4.3, .2)
        sdf('cloth', up, (x-2.6, y-4.4, .4), (x+2.6, y+2.8, 5), .24, col, ratio=.1)
        sdf('smooth', lambda X: smax(cap([X[0], X[1], 0*X[2]+.6], (x, y+.5, .6), (x, y-2.3, .6), 1.85, 1.7), np.abs(X[2]-.6)-.6, .2), (x-2.6, y-5, -.2), (x+2.6, y+3, 1.6), .24, SOLE, ratio=.08)
        for k in range(3): tube('smooth', [(x-.7, -(y-1.5+k*.35), 2.6+k*.45), (x+.7, -(y-1.5+k*.35), 2.6+k*.45)], .15, 4, SOLE, smooth=False)
def bare(S, E, Wr, w, s, curl=.9, skin=SKIN, r=(1.75, 1.45, 1.05), tee='#ffffff', tint=2/4, hood=None, dz=0.):
    """a bare arm under a short sleeve; hood: the hoodie's sleeve over it, from the standard rank"""
    S, E, Wr = (np.array(x, float) for x in (S, E, Wr)); i = 1 if s < 0 else 2; lo = np.minimum(np.minimum(S, E), Wr)-3.4; hi = np.maximum(np.maximum(S, E), Wr)+3.4; u = (E-S)/np.linalg.norm(E-S)
    def part(P):
        o = np.zeros((len(P), 4)); o[:, i] = w*ramp(np.linalg.norm(P-S, axis=1), 1, 5); return o
    sdf('smooth', lambda X: smin(cap(X, S, E, r[0], r[1]), cap(X, E, Wr, r[1], r[2]), .5), lo, hi, .34, skin, part=part, ratio=.07)
    L = np.linalg.norm(E-S)*.7
    def sl(X): t = sum((X[k]-S[k])*u[k] for k in range(3)); return smax(cap(X, S, E, r[0]+.4, r[1]+.55), t-L, .15)
    with ext(tint=tint): sdf('cloth', sl, lo, hi, .3, tee, part=part, ratio=.07)
    q = [0, 0, 0, 0]; q[i] = w; d = (Wr-E)/np.linalg.norm(Wr-E)
    with ext(part=tuple(q)): hand(Wr-d*.1, d, (-s, 0, .25), curl, skin)
    if hood:
        f, a, b = sleeve(S, E, Wr-d*.6, (r[0]+1.05, r[1]+1.15, r[2]+.8))
        with ext(tint=1/4, rank=2):
            sdf('cloth', f, a, b, .32, hood, part=part, ratio=.06)
            with ext(part=tuple(q)): tube('cloth', [uv(Wr-d*2), uv(Wr-d*.9)], r[2]+.72, 12, hood, 1, smooth=False)
def tee(col='#ffffff', tint=2/4, neck=SKIN):
    with ext(tint=tint):
        sdf('cloth', trunk, (-8, -5, 18), (8, 5, 33), .3, col, ratio=.055)
        tube('cloth', [(-2.2, 1.5, 31.4), (0, 2.5, 30.7), (2.2, 1.5, 31.4), (2.4, -.6, 32.1), (0, -2.4, 32.3), (-2.4, -.6, 32.1), (-2.2, 1.5, 31.4)], .36, 6, col, 4)
def hips(col): band(lambda X: np.abs(X[2]-18.9)-1.0+0*X[0], .3, .6, (-7, -5, 17), (7, 5, 21), col)
def hoodie(col='#ffffff'):
    with ext(tint=1/4):
        sdf('cloth', shell(trunk, .62, lambda z: 1.5+np.clip(z-22, 0, 10)*.14, 18.0, 31.8), (-8, -6, 17), (8, 6, 33), .28, col, ratio=.08)
        sdf('cloth', lambda X: smax(ell(X, (0, 2.5, 31.2), (3.7, 2.3, 2.5)), -ell(X, (0, 1.4, 32.8), (2.7, 2.3, 2.2)), .3), (-5, -2, 28), (5, 6, 35), .26, col, ratio=.1)  # the hood, down
        for s in (-1, 1): tube('cloth', [(s*2.4, -2.0, 32.2), (s*2.8, .2, 32.2), (s*2.3, 2.4, 31)], .7, 7, col, 4)
    for s in (-1, 1): y = front(trunk, s*2.6, 29); tube('smooth', [(s*2.5, y+.6, 30.8), (s*2.6, y+1, 28.4), (s*2.5, y+1, 26.6)], .15, 4, SOLE, 3)
def mop(col, big=.45, h=.22):  # thick curly hair
    def f(X):
        o = ell(X, (0, .5, HZ+1.2), (3.45, 3.65, 3.9)); o = o-big*.5*(np.sin(X[0]*2.7+1)*np.sin(X[1]*2.5)*np.sin(X[2]*2.6+.6))-.12
        o = smax(o, HZ+2.1-4.4*ramp(X[1], -2.0, 1.2)-X[2], .3); return smax(o, -ell(X, (0, .3, HZ+.3), (2.8, 3.05, 3.2)), .1)
    with ext(part=HEAD): sdf('leather', f, (-5, -5, HZ-4), (5, 5.4, HZ+6), h, col, ratio=.11)
def beard(col, lo=HZ-4.7, grow=.16, wide=1.):
    def reg(X): z = X[2]-HZ; A = np.abs(X[0]); return mx([z+1.35+.5*g(A, 0, 1.2)-.9*ramp(A, 1.9, 2.8), lo-X[2]+0*A, X[1]-.9, .5*(1-(A/1.15)**2-((z+2.3)/.55)**2)])
    with ext(part=HEAD): band(reg, grow, .45, (-4, -5, HZ-6), (4, 2, HZ+1), col, 'leather', .17, ratio=.12, on=skin_field(wide))
def beanie(col, wide=1.):
    with ext(part=HEAD):
        sdf('cloth', lambda X: smax(smax(ell(X, (0, .6, HZ+1.7), (3.55*wide, 3.8, 3.9)), HZ+1.55-X[2]-.12*X[1], .2), -ell(X, (0, .3, HZ+.5), (2.9*wide, 3.1, 3.2)), .1), (-5, -5, HZ), (5, 6, HZ+7), .24, col, ratio=.1)
        tube('cloth', [(3.5*math.cos(a)*wide, 3.65*math.sin(a)-.6, HZ+1.9-.12*math.sin(a)*3.6) for a in np.linspace(0, 2*math.pi, 17)], .55, 6, col, 2)
def headphones(col='#2b2f36', ear='#d99a2b'):
    with ext(part=HEAD):
        tube('smooth', [(-3.75, -.2, HZ+.6), (-3.85, -.3, HZ+2.6), (-2.5, -.4, HZ+4.9), (0, -.4, HZ+5.65), (2.5, -.4, HZ+4.9), (3.85, -.3, HZ+2.6), (3.75, -.2, HZ+.6)], .42, 7, col, 4)
        for s in (-1, 1): cyl('leather', (s*3.45, -.3, HZ-.1), 1.5, .9, 14, .3, col, 'u'); cyl('smooth', (s*4.05, -.3, HZ-.1), 1.25, .5, 14, .15, ear, 'u')
def laptop(w=7, d=4.6, open_=.35, col='#c9ced4'):  # at its hinge, the keys toward +v's opposite; the lid's back faces +v
    box('smooth', -w/2, w/2, -d, 0, 0, .45, col, .12, jit=0); bx(-w/2+.6, w/2-.6, -d+1.6, -.5, .45, .55, INK)
    with at(rot('x', -open_)):
        box('smooth', -w/2, w/2, -.1, .3, .2, d+.2, col, .12, jit=0); lit(-w/2+.4, w/2-.4, -.2, -.1, .7, d-.1, SCRW, .35)
        disc(0, .35, d*.55, .7, .1, '#d99a2b', 'smooth', 10, 0); bx(-w/2+.7, -w/2+2.1, .3, .42, .9, 1.9, '#5f9e5a'); bx(w/2-2.2, w/2-.8, .3, .42, d-1.8, d-.8, '#c8543a')  # stickers

SKA = '#c18b62'
def person():
    tee(); hips(JEAN); face(col=SKA, brow='#2b1f19'); mop('#2b1f1a'); beard('#3a2820'); lanyard()
    with ext(rank=2): hoodie()
    with ext(rank=3): headphones()
def scribe():
    legs([((s*2.2, .15, 19.6), (s*2.6, -.1, 11.4), (s*2.8, .5, 4.2)) for s in (-1, 1)], walk(), JEAN, 0, (2.5, 2.0, 1.75))
    for s in (-1, 1): shoe(s*2.8, .2, (0, 0, 0, .8), '#c8543a')
    person()
    for s in (-1, 1): bare((s*4.9, .35, 29.3), (s*6.7, 1.0, 24.0), (s*6.5, -.8, 18.6), 1., s, skin=SKA, hood='#ffffff')
def scribe_sit():
    dz = -4.2; legs([((s*2.3, .3, 15.2), (s*2.9, -7.8, 15.0), (s*3.0, -8.2, 4.4)) for s in (-1, 1)], None, JEAN, 0, (2.5, 2.05, 1.75))
    for s in (-1, 1): shoe(s*3.0, -8.5, STILL, '#c8543a')
    with at(tr(0, 0, dz)): person()
    for s in (-1, 1): bare((s*4.9, .35, 29.3+dz), (s*6.4, -2.9, 21.0), (s*3.4, -8.6, 21.6), 0., s, .55, skin=SKA, hood='#ffffff')
    chair()

def adept():
    k = .69; SA = '#8a5a3e'
    with at(sc(k)):
        legs([((s*2.1, .15, 19.8), (s*2.4, -.1, 11.4), (s*2.6, .5, 4.2)) for s in (-1, 1)], walk(k), JEAND, 0, (2.4, 1.95, 1.7))
        for s in (-1, 1): shoe(s*2.6, .2, (0, 0, 0, .8), '#4f8a55')
        tee(); hips(JEAND); face(.97, '#2a1c16', col=SA, eyes='#33241c'); mop('#1f1714', .3)
        with ext(part=HEAD):
            for s in (-1, 1): sdf('leather', lambda X, s=s: ell(X, (s*3.3, 1.6, HZ+3.6), (2.1, 2.1, 2.1))-.2*np.sin(X[0]*4)*np.sin(X[1]*4)*np.sin(X[2]*4), (s*3.3-3, -2, HZ+.8), (s*3.3+3, 5, HZ+6.4), .26, '#1f1714', ratio=.12); lathe('cloth', [(.9, -.4), (1.1, 0), (.9, .4)], 10, (s*2.2, -1.3, HZ+3.1), '#d99a2b')
        lanyard()
        bare((4.8, .35, 29.3), (6.6, .8, 24.0), (4.6, -4.4, 23.4), .5, 1, 1.3, SA); bare((-4.8, .35, 29.3), (-6.7, 1.0, 24.0), (-6.2, -1.6, 18.8), 1., -1, 1.2, SA)
        with ext(part=(0, 0, .5, 0)): mug(4.2, 6.8, 22.0, '#d99a2b')
        with ext(part=(0, .9, 0, 0)), at(tr(-7.0, 1.8, 17.4), rot('y', .1)): box('smooth', -.45, .45, -3.6, 3.4, -2.6, 2.6, '#c9ced4', .2, jit=0); bx(-.6, -.45, -.8, .8, -.8, .8, '#d99a2b')
        with ext(rank=2):  # an open shirt over the T-shirt
            sdf('cloth', shell(trunk, .55, lambda z: 1.9+np.clip(z-22, 0, 10)*.12, 17.8, 31.8), (-8, -6, 17), (8, 6, 33), .28, '#a8553f', ratio=.08)
        with ext(rank=3): headphones()

def watch():
    KN, KD, SW = '#c08a34', '#9a6c26', '#efc4a2'
    with at(sc(1.1)):
        legs([((s*2.3, .15, 19.8), (s*2.7, -.1, 11.4), (s*2.95, .5, 4.2)) for s in (-1, 1)], walk(1.1), JEAND, 0, (2.55, 2.1, 1.9))
        for s in (-1, 1): shoe(s*2.95, .2, (0, 0, 0, .8), '#6b4a34')
        tee('#e9e4d8', 0); hips(JEAND); hem = blazer(KN, KD, lambda z: .9+np.clip(z-22, 0, 10)*.16, 16.6, 1.05)
        for z in (20.6, 22.4): y = front(hem, .9, z); disc(1.6, y+1.25, z, .34, .2, '#5a3d28', 'smooth', 8, 0)
        face(1.03, '#8a8378', col=SW, eyes='#4a6a80'); beard('#b5afa4', HZ-5.2, .3, 1.03); crop('#8a8378', 1.6, 1.03); beanie('#4f7a55', 1.06)
        arm((5.1, .35, 29.3), (7.1, 1.0, 24.0), (7.0, -.9, 18.4), .8, 1, 1.3, (2.6, 2.1, 1.75), 0, KN, False, skin=SW, cuff=KD)
        arm((-5.1, .35, 29.3), (-7.0, .4, 23.8), (-6.6, -5.0, 22.2), .8, -1, 1.3, (2.6, 2.1, 1.75), 0, KN, False, skin=SW, cuff=KD)
        with ext(part=(0, 0, .8, 0)): lathe('smooth', [(1.3, 0), (1.35, .3), (1.35, 6), (1.05, 6.6)], 14, (7.0, 2.2, 12.6), '#3f6b4a', jit=0); lathe('smooth', [(1.15, 6.5), (1.15, 8.2), (.9, 8.5), (.05, 8.5)], 14, (7.0, 2.2, 12.6), '#c9ced4', jit=0)  # the thermos
        with ext(part=(0, .8, 0, 0)):  # the lantern, hanging from the hand
            tube('smooth', [(-7.9, 7.4, 18.6), (-7.6, 7.4, 21), (-6.5, 7.4, 21.8), (-5.4, 7.4, 21), (-5.1, 7.4, 18.6)], .2, 5, INK, 4)
            for a, b in ((12.6, 13.5), (18.0, 19.0)): cyl('smooth', (-6.5, 7.4, (a+b)/2), 1.75, b-a, 14, .15, '#3f6b4a')
            with ext(e=.6): cyl('smooth', (-6.5, 7.4, 15.75), 1.25, 4.5, 12, .1, '#fff0cc')
            for q in range(4): a = q*math.pi/2+.78; tube('smooth', [(-6.5+1.5*math.cos(a), 7.4+1.5*math.sin(a), 13.4), (-6.5+1.5*math.cos(a), 7.4+1.5*math.sin(a), 18.2)], .15, 4, INK, smooth=False)

def magos():
    JU, JUD, S_, dz, SM = '#5f8a66', '#4a6f50', 1.27, -10.6, '#d8a27c'
    legs([((s*2.9, .4, 15.0), (s*4.1, -8.4, 14.8), (s*4.3, -8.6, 4.4)) for s in (-1, 1)], None, JEAN, 0, (3.0, 2.45, 2.05))
    for s in (-1, 1): shoe(s*4.3, -8.9, STILL, '#e4e0d6')
    with at(tr(0, 0, dz), sc(S_)):
        sdf('cloth', lambda X: smax(trunk(X)-.45, 18.6-X[2], .3), (-8, -6, 18), (8, 6, 34), .3, JU, ratio=.055)
        tube('cloth', [(-2.3, 1.6, 31.7), (0, 2.6, 31.2), (2.3, 1.6, 31.7), (2.5, -.6, 32.4), (0, -2.6, 32.6), (-2.5, -.6, 32.4), (-2.3, 1.6, 31.7)], .62, 8, JUD, 4)
        face(.98, '#2a2320', col=SM, eyes='#5a3d28'); bob('#2a2224'); glasses('#8a4a34')
    for s in (-1, 1):
        arm((s*6.5, .4, 26.4), (s*8.4, -2.4, 20.6), (s*3.6, -7.4, 20.2), 0., s, .6, (2.9, 2.4, 1.85), 0, JU, False, skin=SM, cuff=JUD)
    with at(tr(0, 12.4, 18.6), rot('x', .06)): laptop(12, 7.6, .5)

PEOPLE = {'scribe': (scribe, (12000, 1300)), 'scribe_sit': (scribe_sit, (12500, 1400)), 'adept': (adept, (10500, 1100)), 'watch': (watch, (11000, 1200)), 'MAGOS': (magos, (12000, 1200))}
