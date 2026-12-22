# Chiron, the hall's master: the centaur at rest on folded legs on his fleece. The horse lies aslant, its croup to the
# right and back; the man rises from its chest and faces the hall, a staff in one hand, the other on the roll on his back.
from pelion_body import *

COAT, COATD, HOOF, TAIL, GREY, SK = '#8e5a34', '#54341e', '#3a2a1e', '#40281a', '#b4b2ac', '#c89068'
S_, O = 1.3, np.array((-9.5, -7.5, -8.4))  # the man's scale, where he stands over the horse's chest (Blender's axes)
def man(X): return [(X[i]-O[i])/S_ for i in range(3)]
def torso(X):  # his bare body: chest and belly drawn a little
    Y = man(X); A = np.abs(Y[0]); q = trunk([Y[0], Y[1], np.maximum(Y[2], 18.7)])
    q = smin(q, ell([A, Y[1], Y[2]], (1.95, -2.75, 28.5), (2.0, .75, 1.5)), .5); q = q+.13*g(Y[0], 0, .35)*g(Y[2], 26, 5)*(Y[1] < 0)
    for z in (22.4, 24.4): q = q+.1*g(Y[2], z, .3)*(A < 1.9)*(Y[1] < 0)
    return smin(q, cap(Y, (0, .6, 30), (0, .75, 33.6), 1.75, 1.7), .8)*S_
def horse(X):
    q = smin(ell(X, (-9.3, -7.4, 11.4), (7.6, 7.2, 8.6)), ell(X, (2.0, -4.0, 10.6), (11.5, 7.0, 7.3)), 3.)  # the chest, the barrel
    q = smin(q, ell(X, (14.0, -.4, 11.3), (9.2, 7.4, 8.6)), 3.)  # the croup
    q = smin(q, ell(X, (11.2, -7.0, 7.6), (7.2, 4.3, 5.8)), 1.6)  # the near thigh
    q = smin(q, cap(X, (17.2, -8.2, 6.4), (20.4, -8.4, 3.6), 3.3, 1.9), 1.2)  # to the hock
    q = smin(q, cap(X, (20.2, -9.2, 3.1), (11.6, -13.4, 2.5), 1.55, 1.25), .7)  # the cannon, forward along the ground
    q = smin(q, cap(X, (-12.0, -12.0, 9.0), (-18.6, -15.6, 5.3), 3.2, 2.15), 1.4)  # the near foreleg to its knee
    q = smin(q, cap(X, (-18.9, -16.0, 4.7), (-10.8, -17.4, 2.5), 1.75, 1.2), .7)
    q = smin(q, cap(X, (-14.0, -6.0, 8.6), (-21.2, -8.6, 4.9), 2.9, 1.95), 1.4)  # the far one
    q = smin(q, cap(X, (-21.4, -9.0, 4.3), (-14.4, -11.4, 2.6), 1.6, 1.15), .7)
    return q+.16*g(X[0]-4.8+.6*X[2]*.3, 0, .8)*g(X[1], -10, 3)
def both(X): return smin(horse(X), torso(X), 2.6)
def hide(P):  # chestnut below, skin above: the coat runs up into the belly
    X = [P[:, i] for i in range(3)]; edge = 18.6+.9*np.sin(X[0]*1.3)+.5*np.sin(X[0]*3.1+X[1]); t = np.clip((X[2]-edge)/1.8+.5, 0, 1)*(np.abs(X[0]-O[0]) < 9)*(np.abs(X[1]-O[1]) < 7.5)
    n = .5+.5*np.sin(X[0]*1.9+2*np.sin(X[2]*1.1))*np.sin(X[1]*1.7+X[2]*.9); low = np.clip((5.5-X[2])/3.5, 0, 1); c = hexc(COAT)[None]*(.85+.3*n)[:, None]; c = c*(1-low)[:, None]+hexc(COATD)[None]*low[:, None]
    return c*(1-t)[:, None]+hexc(SK)[None]*t[:, None]
def hoof(a, b):  # from the fetlock on
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a)
    def f(X): t = sum((X[i]-a[i])*d[i] for i in range(3)); return smax(smax(cap(X, a, a+d*6, 1.3, 2.1), t-np.linalg.norm(b-a), .15), -t, .15)
    sdf('leather', f, np.minimum(a, b)-3, np.maximum(a, b)+3, .24, HOOF, ratio=.12)
def fleece():  # a sheepskin under him, its locks over the edge
    def f(X):
        o = (np.sqrt((np.abs((X[0]-.5)/25.0))**2.6+(np.abs((X[1]+6.6)/13.6))**2.6)-1)*11; o = smax(o+.6*np.sin(X[0]*.7+np.sin(X[1]*.6))*np.sin(X[1]*.6), np.abs(X[2]-.9)-.95, 1.0)
        return o-.2*np.sin(X[0]*1.5+X[1]*.4)*np.sin(X[1]*1.4-X[0]*.3)
    sdf('cloth', f, (-27, -22, -.3), (27, 8, 3), .34, LINEN, ratio=.055)
def tail():
    P = [np.array(q) for q in cat([(21.6, 1.2, 14.6), (24.2, 1.0, 12.6), (24.6, -1.6, 7.6), (23.6, -4.8, 3.8), (20.8, -7.8, 2.6)], 5)]; r = np.interp(np.linspace(0, 1, len(P)), [0, .3, .75, 1], [1.0, 1.9, 1.7, .4])
    def f(X):
        o = 99
        for i, (a, b) in enumerate(zip(P, P[1:])): c = cap(X, a, b, r[i], r[i+1]); o = c if i == 0 else smin(o, c, .8)
        return o-.2*np.sin(X[0]*3.4+X[1]*2.6+X[2]*.7)
    sdf('leather', f, (17, -11, 0), (27.4, 4.4, 17), .27, TAIL, ratio=.08)
def himation():  # over the left shoulder and round him, a blue border
    e = lambda X: man(X)[2]-24.6-1.42*man(X)[0]; near_ = lambda X: smax(np.abs(X[0]-O[0])-9.5, np.abs(X[1]-O[1])-8, .1); on = lambda X: torso(X)
    lo, hi = (-20, -16, 15), (1, 2, 36)
    def f(X):
        s = e(X); o = on(X)-1.0-.42*np.sin(s*1.9+.3*X[0])-.2*np.sin(s*4.1); return smax(smax(smax(o, np.abs(s+.2)-2.9, .5), -(on(X)-.05), .1), near_(X), .1)
    sdf('cloth', f, lo, hi, .29, LINEN, ratio=.07)
    for d in (-2.75, 2.35): sdf('cloth', strip(lambda X: on(X)-.8, lambda X, d=d: smax(np.abs(e(X)-d)-.42, near_(X), .1), .62, 1.0), lo, hi, .27, BLUE, ratio=.08)
def old():  # his head: grey hair to the shoulders, a long groomed beard, a laurel wreath
    face(1.0, '#8e8a82', col=SK, eyes='#4a5a48', turn_=(.35, 0, 0, 0))
    def hair(X):
        A = np.abs(X[0]); o = ell(X, (0, .55, HZ+.8), (3.55, 3.75, 3.75)); o = smin(o, cap([A, X[1], X[2]], (2.7, .9, HZ), (3.1, 1.1, HZ-6.6), 1.35, 1.1), 1.0); o = smin(o, ell(X, (0, 2.5, HZ-3), (3.3, 1.7, 5.4)), 1.0)
        line = HZ+2.3-9.5*ramp(X[1], -2.4, .4); o = o-.2*np.sin(np.arctan2(X[0], -X[1])*13+1.1*np.sin(X[2]*.9)); return smax(smax(o, line-X[2], .3), -ell(X, (0, .1, HZ+.2), (2.85, 3.05, 3.3)), .1)
    def whisk(X):
        A = np.abs(X[0]); o = smin(ell(X, (0, -2.3, HZ-3.6), (2.6, 1.5, 2.6)), cap(X, (0, -2.7, HZ-4.6), (0, -3.6, HZ-9.6), 2.1, .55), 1.2); o = smin(o, cap([A, X[1], X[2]], (2.75, -.5, HZ-.6), (1.9, -2.0, HZ-3.0), .62, 1.0), .7)
        o = smin(o, cap([A, X[1], X[2]], (.25, -3.55, HZ-1.75), (1.7, -2.95, HZ-3.0), .5, .32), .25); o = o-.17*np.sin(X[0]*4.2+1.3*np.sin(X[2]*1.1+A)); return smax(o, -ell(X, (0, -3.6, HZ-2.42), (.85, 1.0, .26)), .12)
    with ext(part=(.35, 0, 0, 0)):
        sdf('leather', hair, (-5.2, -4.4, HZ-9), (5.2, 5.4, HZ+5.4), .21, GREY, ratio=.1); sdf('leather', whisk, (-4, -5.4, HZ-11), (4, 1, HZ), .19, '#c4c2bc', ratio=.1)
        laurel(HZ+2.2, (3.95, 4.2), LEAF, OLIVE, n=13, s=1.05)
def magos():  # the head turns less than its share: it stands off the axis the app turns it on
    fleece(); sdf('smooth', both, (-26, -21, 1.0), (26, 9, 37), .36, colf=hide, ratio=.065)
    hoof((-11.6, -17.3, 2.6), (-8.4, -17.8, 2.3)); hoof((-15.0, -11.2, 2.7), (-12.0, -12.2, 2.3)); hoof((12.2, -13.1, 2.6), (8.9, -14.5, 2.2)); tail(); himation()
    with at(tr(O[0], -O[1], O[2]), sc(S_)):
        with ext(part=(.35, 0, 0, 0)): old()
    w = lambda x, y, z: (O[0]+x*S_, O[1]+y*S_, O[2]+z*S_)
    bare(w(-5.1, .3, 29.4), w(-7.6, -.6, 24.0), (-21.2, -13.4, 25.2), 0., -1, 1.35, 1.32, SK, BRONZE)  # the staff's hand
    tube('wood', [(-21.6, 15.6, .3), (-21.4, 15.7, 20), (-21.7, 15.6, 40), (-21.3, 15.6, 55)], .75, 7, WOOD, 4); lathe('wood', [(.7, 54.4), (1.35, 55.4), (1.5, 56.6), (1.0, 57.8), (.1, 58.2)], 9, (-21.3, 15.6, 0), WOODL)
    bare(w(5.1, .3, 29.4), (.6, -6.6, 22.2), (6.2, -8.0, 19.6), 0., 1, .5, 1.32, SK); drape(w(5.1, .3, 29.4), (.6, -6.6, 22.2), 3.2, 3.5, 0., 1, -.3, LINEN, 0)
    roll(9.6, 8.2, 18.9, 10, 1.25, PAPYRUS, -.35)  # what he was reading
    y = O[1]-S_*0; v = front(torso, O[0], 27.2); tube('leather', [(O[0]-3.6, v-1.4, 32.2), (O[0]-1.6, v+.2, 29.6), (O[0], v+.45, 28.2), (O[0]+1.6, v+.2, 29.6), (O[0]+3.6, v-1.4, 32.2)], .24, 5, '#5a3a20', 4)
    disc(O[0], v+.55, 27.2, 1.45, .6, GILT, 'smooth', 14, .2); disc(O[0], v+.95, 27.2, .55, .4, BLUE, 'smooth', 8, .1)
