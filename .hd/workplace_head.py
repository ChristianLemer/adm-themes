# The head of Workplace's people, in both its looks (workplace_people.py, devloft_people.py): Breaking Bad's
# (breakingbad_body.skin_field, breakingbad_people.face) with a plainer cheek, one line from the temple to the jaw, and a short
# beard that is the skin itself, a hair thicker and tinted.
from breakingbad_people import *

def skin(wide=1., beard=False):
    def f(X):
        A = np.abs(X[0])/wide; Y = [A, X[1], X[2]-HZ]
        q = smin(ell(Y, (0, .3, .7), (2.8764, 3.2, 3.45)), ell(Y, (0, -.9, -2.0), (2.1, 2.1, 2.35)), 1.376)
        q = smin(q, ell(Y, (0, -2.35, -3.55), (.95, .75, .72)), .6)  # the chin
        q = smin(q, cap(Y, (.35, -2.75, .9), (1.9, -2.2, .85), .42, .34), .5)  # the brow
        q = smax(q, -ell(Y, (1.15, -3.15, .2), (.85, .7, .52)), .35)  # the sockets
        q = smin(q, cap(Y, (0, -2.8, .35), (0, -3.5, -1.05), .24, .42), .3)  # the nose, its wings
        q = smin(q, ell(Y, (.4, -3.05, -1.15), (.36, .42, .3)), .2)
        q = smin(q, cap(Y, (1.2, -2.3, -.9236), (1.978, -1.016, -.952), .4856, .3396), .7)  # the cheekbone: small and set in, it only holds the skin under the eye
        q = smin(q, cap(Y, (0, -2.95, -2.12), (.95, -2.55, -2.14), .28, .14), .16)  # the lips and the line between them
        q = smin(q, cap(Y, (0, -2.82, -2.6), (.75, -2.5, -2.45), .32, .15), .16)
        q = smax(q, -cap(Y, (0, -3.2, -2.36), (1.05, -2.6, -2.3), .11, .08), .08)
        ear = smax(ell(Y, (2.92, .5, -.2), (.42, .72, 1.05)), -ell(Y, (3.3, .3, -.15), (.3, .38, .6)), .15)
        q = smin(q, ear, .25)
        q = smin(q, cap(Y, (0, .6, -2), (0, .8, -6.2), 1.55, 1.7), .7)  # the neck
        q = smin(q, ell(Y, (.85, -.35, -1.75), (1.13, 1.56, 1.85)), .5)  # the cheek, down to the jaw; the lips stay clear of it
        q = smin(q, ell(Y, (0, -1.35, -3.3), (1.475, 1.2, 1.0)), .4)  # the jaw, rounder
        return q-.1*beard_at(X, wide) if beard else q
    return f
def beard_at(X, wide=1.):  # how much of the beard: 0 outside, 1 well inside, fading toward its edge and round the lips
    z = X[2]-HZ; A = np.abs(X[0])/wide; lips = (A/.95)**2+((z+2.33)/.36)**2
    d = np.clip(-mx([z+1.35-1.25*ramp(A, 1.2, 2.9), -4.9-z+0*A, X[1]-.9])/.5, 0, 1); d = d*np.clip((lips-.75)/.6, 0, 1); return d*d*(3-2*d)
def face(wide=1., brow=HAIRD, eyes='#5a4632', col=SKINB, beard=None):  # the skin, the eyes, lids and brows; beard: its colour
    def ink(V):
        A = np.abs(V[:, 0])/wide; y = V[:, 1]; z = V[:, 2]-HZ; c = np.tile(hexc(col), (len(V), 1))
        c[(y < -2.3) & (((A/1.05)**2+((z+2.33)/.42)**2) < 1)] = hexc(LIP)
        if not beard: return c
        d = (beard_at([V[:, 0], V[:, 1], V[:, 2]], wide)*.82*(1+.13*np.sin(V[:, 0]*23+V[:, 2]*31)*np.sin(V[:, 1]*27)))[:, None]; return c*(1-d)+hexc(beard)*d
    with ext(part=HEAD):
        sdf('smooth', skin(wide, bool(beard)), (-4.2, -4.8, HZ-6.6), (4.2, 4.2, HZ+4.8), .14 if beard else .17, colf=ink, ratio=.17)
        for s in (-1, 1):
            x = s*1.15*wide
            lathe('smooth', [(.05, -.34), (.56, -.2), (.6, .1), (.4, .32), (.05, .38)], 10, (x, 2.55, .2+HZ), '#f0ece4', 'v', jit=0)
            disc(x, 2.96, HZ+.17, .29, .16, eyes, 'smooth', 10, .03); disc(x, 3.07, HZ+.17, .13, .1, '#0c0c10', 'smooth', 8, 0)
            tube('smooth', [(x-.68, 2.75, HZ+.3), (x-.3, 3.08, HZ+.5), (x+.3, 3.08, HZ+.5), (x+.68, 2.75, HZ+.3)], .15, 6, '#c08c70', 4)
            tube('leather', [(s*.45*wide, 3.28, HZ+.98), (s*1.25*wide, 3.28, HZ+1.2), (s*2.05*wide, 2.6, HZ+.98)], .19, 5, brow, 4)
