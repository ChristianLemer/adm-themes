# Breaking Bad's walls: the lab windows, the way out, ducts, steel posts, the tiles, the honours clipboard, the drop safe.
from breakingbad_kit import *

def window(far=False):  # 36 wide: two frosted sashes in steel; the pane is the app's, u 6..30, z 16..86
    ring('smooth', rect(3, 33, 13, 89), rect(6.6, 29.4, 16.6, 85.4), .5, 3.4, STEELD)
    box('smooth', 17, 19, .9, 3, 16, 86, STEEL, 0 if far else .3)
    box('smooth', 2, 34, .5, 5, 10.6, 13.4, CHROME, 0 if far else .4)
    if far: return
    ring('smooth', rect(6.4, 29.6, 16.4, 85.6), rect(7.4, 28.6, 17.4, 84.6), .95, 2.6, K)
    for u in (15.6, 20.4): bx(u-.5, u+.5, 3, 4.2, 46, 54, CHROME)
    for z in (15, 87): bx(5, 31, 3.4, 3.8, z-.5, z+.5, CHROME)
def gate(far=False):  # 64 x 60: the freight door's frame under its lit header, its opening u 16..48 under z 47
    for u0, u1 in ((3, 16), (48, 61)):
        box('smooth', u0, u1, .5, 12, 0, 48, STEEL, 0 if far else .8, jit=.01); box('smooth', u0-1, u1+1, .5, 13.4, 0, 3, STEELD, 0 if far else .4)
        bx(u0+2, u1-2, 12, 12.6, 4, 16, YELLOW) if far else stripes(u0+2, u1-2, 4, 16, 12.6, 5)
        with ext(e=.4): box('smooth', (u0+u1)/2-1.3, (u0+u1)/2+1.3, 12, 13, 22, 42, '#e8f4ff', 0 if far else .4, jit=0)
    box('smooth', 2, 62, .5, 12.6, 47, 50, STEELD, 0 if far else .5); box('smooth', 7, 57, 1, 13, 50, 58, BLUE, 0 if far else .7, jit=0)
    for k in range(4): lit(12+k*11.4, 18.4+k*11.4, 12.8, 13.7, 52, 56, '#f4faff', .5, 0 if far else .2)
    bx(16, 48, .5, 14, 0, .6, STEELD)
def leaf(far=False):  # 16 x 47, hinged at u 0: half the door, a wired pane, a push bar
    box('smooth', 0, 16, .4, 2.4, .4, 46.6, STEEL, 0 if far else .4, jit=.01); ring('smooth', rect(3, 13, 26, 42), rect(4, 12, 27, 41), 2.2, 3.2, STEELD)
    bx(4, 12, 1.8, 2.6, 27, 41, VISOR)
    tube('smooth', [(2, 2.4, 20), (2, 4, 20), (14, 4, 20), (14, 2.4, 20)], .6, 5 if far else 8, CHROME, smooth=False); bx(1.4, 14.6, 2.4, 2.9, 2, 9, CHROME)
    if not far:
        for z in (30.5, 34, 37.5): bx(4, 12, 2.6, 2.75, z-.12, z+.12, STEELD)
def pilaster(far=False):  # 14 x 8 x 124: a steel channel post, a conduit and its junction box
    box('smooth', 2, 12, .2, 2.4, 0, 123, STEEL, 0 if far else .4, jit=.01)
    for u in (2, 10.4): box('smooth', u, u+1.6, 2.2, 5.6, 0, 123, STEEL, 0 if far else .3, jit=.01)
    for z in (0, 119): box('smooth', .8, 13.2, .2, 6.4, z, z+4.6, STEELD, 0 if far else .5)
    if far: return
    tube('smooth', [(7, 3.4, 4), (7, 3.4, 119)], .8, 7, IRON, smooth=False); box('smooth', 4.2, 9.8, 2.4, 5.8, 50, 58, PANEL, .4); lit(6.4, 7.6, 5.8, 6.2, 55, 56.2, GREEN, .5)
    for z in (24, 86): box('smooth', 5, 9, 2.4, 4.8, z, z+1.4, STEELD, .2)
def censer(far=False):  # 10 x 10 x 20: a lab lamp hung from its bracket
    tube('smooth', [(5, .4, 18.6), (5, 5, 19.4), (5, 5.4, 12)], .55, 5 if far else 7, K, n=2 if far else 4); box('smooth', 3.4, 6.6, .2, 1.2, 16.6, 19.8, IRON, 0 if far else .3)
    lathe('smooth', [(4.6, 7.6), (4.4, 8.6), (1.8, 11.4), (1, 12.8)], 10 if far else 20, (5, 5.4, 0), STEEL)
    with ext(e=.6): lathe('smooth', [(.2, 5.6), (2, 6.2), (2.8, 7.8), (2.6, 8.2)], 8 if far else 16, (5, 5.4, 0), '#f2f9ff')
def duct(b=False, far=False):  # 26 x 100: the extraction duct, floor to pipes, in flanged lengths
    z = [2, 28, 60, 98] if not b else [2, 20, 48, 76, 98]
    for i, (p, q) in enumerate(zip(z, z[1:])): box('smooth', 6, 20, .4, 7.4, p+.6, q-.6, STEEL, 0 if far else .5, jit=.03)
    for q in z: box('smooth', 5, 21, .3, 8.4, q-.9, q+.9, STEELD, 0 if far else .25)
    k = 40 if not b else 58  # the grille
    box('smooth', 8, 18, 7.2, 8, k-6, k+6, K, 0)
    for i in range(3 if far else 6): bx(8, 18, 7.8, 8.7, k-5.4+i*(4 if far else 2), k-4.4+i*(4 if far else 2), CHROME)
    if not far: rivets([(u, q) for u in (6.6, 13, 19.4) for q in z[1:-1]], 8.4, CHROME, .5)
def cog_mech(far=False):  # 36 x 3 x 36 behind the master, clear of the chair: the tile on two steel feet
    with at(tr(0, -1.7, 0)):
        for u in (7, 30.6): bx(u, u+2.4, .2, 1.4, 0, 6, STEELD); bx(u-.8, u+3.2, -.2, 5, 0, 1.2, STEELD)
        tile(20, 20, .4, 35, 'Br', '35', far)
def banner(far=False):  # 24 x 30: the board on its feet, the two tiles
    for u in (4, 18.6): bx(u, u+1.4, .6, 2, 0, 6, STEELD); bx(u-.8, u+2.2, -1.4, 4.2, 0, .9, STEELD)
    box('smooth', 1, 23, .4, 2, 4.6, 29.6, K, 0 if far else .3, jit=0); bx(1.8, 22.2, 1.9, 2.3, 5.4, 28.8, WHITE)
    tile(8, 22.4, 2.3, 10.6, 'Br', '35', far); tile(15.8, 12, 2.4, 10.6, 'Ba', '56', far)
def honours(far=False):  # 72 x 96: a steel clipboard; its title and four fields left plain, the app writes on them
    box('smooth', 1, 71, .3, 2.6, 3, 93, STEEL, 0 if far else 1.4, jit=0); bx(4, 69, 2.6, 2.9, 6, 90.4, PANEL)
    box('smooth', 26, 46, 2, 6, 89.4, 95.6, CHROME, 0 if far else .6); bx(30, 42, 5.8, 6.4, 91.6, 93.4, STEELD)
    bx(6, 68, 2.9, 3.4, 77.6, 89, '#3f6e3b')
    for k in range(4):
        z1 = 96-(11.5+8.5*k)*2; z0 = z1-14.6; z = (z0+z1)/2; bx(18.4, 68, 2.9, 3.4, z0, z1, VISOR)
        if k == 0: prism('smooth', [(11, z-6), (15, z), (11, z+6), (7, z)], 2.8, 4, .3, BLUE)
        elif k == 1: prism('smooth', [(5.6, z-5.4), (16.4, z-5.4), (12.4, z+2), (12.4, z+5.6), (9.6, z+5.6), (9.6, z+2)], 2.8, 3.8, .2, ICE); prism('smooth', [(6.9, z-4.6), (15.1, z-4.6), (13.2, z-1), (8.8, z-1)], 3.6, 4.1, 0, LIQ)
        elif k == 2: bx(9.4, 12.6, 2.9, 4, z-6, z-.6, STEELD); prism('smooth', [(9.2, z), (12.8, z), (13, z+2.4), (11, z+6.4), (9, z+2.4)], 2.8, 3.8, .2, '#2f8cff')
        else:
            box('smooth', 7, 15, 2.8, 4, z-5.4, z+5.4, BLUE, 0 if far else .5)
            for q in (-2, 2): bx(6.6, 15.4, 3.9, 4.3, z+q-.4, z+q+.4, WHITE)
def mailbox(far=False):  # 20 x 19 x 32: the drop safe, its slot, its blue band, its hazard stripes
    box('smooth', .8, 19.2, 1.4, 17.4, 0, 3, IRON, 0 if far else .4); box('smooth', 2, 18, 2.4, 16, 3, 31.4, STEEL, 0 if far else .7, jit=.01)
    box('smooth', 3.6, 16.4, 15.8, 16.8, 25, 29.4, STEELD, 0 if far else .3); bx(5, 15, 16.8, 17, 26.6, 27.8, K); bx(3.4, 16.6, 16, 16.5, 22, 23.6, BLUE)
    if far: bx(2.6, 17.4, 16, 16.5, 3.8, 6.8, YELLOW); return
    stripes(2.6, 17.4, 3.8, 6.8, 16.6, 3.6); ring('smooth', rect(4, 16, 8.6, 20.6), rect(4.6, 15.4, 9.2, 20), 15.9, 16.5, STEELD)
    cyl('smooth', (13.2, 16.6, 14.6), 1.3, 1.6, 12, .2, CHROME, 'v'); tube('smooth', [(6.4, 16, 12), (6.4, 17.6, 12), (6.4, 17.6, 17), (6.4, 16, 17)], .4, 6, CHROME, smooth=False)
def seal(far=False):  # 1..11 x 3 x 20, its back on the desk's front, the worktop's top at z 11.5: a carbon tile hung from it
    box('smooth', 1.6, 10.4, .2, 1.3, .4, 9.2, K, 0, jit=0); bx(2.1, 9.9, 1.2, 1.7, .9, 8.7, GREEN); word('C', 6, 1.7, 4.8, 5.2, w=.24)
    for u in (3.4, 7.8): bx(u, u+.8, -.2, .5, 9, 11, STEEL)

T_ = {'WINDOW': (window, 600, 200), 'GATE': (gate, 1500, 500), 'LEAF': (leaf, 500, 200), 'PILASTER': (pilaster, 700, 200), 'CENSER': (censer, 700, 300), 'HANGING': (duct, 1100, 250),
      'COG_MECH': (cog_mech, 900, 400), 'BANNER': (banner, 1500, 910), 'HONOURS': (honours, 900, 400), 'MAILBOX': (mailbox, 1000, 200), 'SEAL': (seal, 160, 160)}
PIECES = {**T_, 'HANGING_B': (lambda: duct(True), 1100, 260)}
FARS = {**{n: (lambda f: lambda: f(True))(T_[n][0]) for n in T_ if n != 'HANGING'}, 'HANGING': lambda: duct(False, True), 'HANGING_B': lambda: duct(True, True)}
