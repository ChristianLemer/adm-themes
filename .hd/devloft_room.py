# Dev Loft's room: standing desks in light wood, the racks among the task boards, bookshelves on black pipe, the lead's armchair
# and trestle desk, steel-framed windows, the bike over a whiteboard, the neon, a rubber duck, a beanbag, the hills outside.
# `worn` draws a piece of Head Office's in this style's colours.
import workplace_office as O, workplace_walls as W_, workplace_store as S_
from workplace_kit import *
from figures import ramp

OAK, OAKD, PLY, BLACK, MUST, GRN, GRND, BRICK, CREAM_ = '#c89f6c', '#a37a4c', '#dcc094', '#2b2e33', '#d99a2b', '#4f7a55', '#3c5e42', '#a9573f', '#efe9dc'
NOTES = ('#ffd75e', '#ff9d6e', '#9fd68a', '#8fd0ea', '#f3a6c0')
def worn(mod, f, far=False, **cols):
    was = {k: getattr(mod, k) for k in cols}
    for k, c in cols.items(): setattr(mod, k, c)
    try: f(far=far)
    finally:
        for k, c in was.items(): setattr(mod, k, c)
def notes(u0, z0, nu, nz, v, s=2.6, gap=.7, seed=1, miss=.3):
    R.seed(seed)
    for i in range(nu):
        for j in range(nz):
            if R.random() > miss: du = R.uniform(-.2, .2); bx(u0+i*(s+gap)+du, u0+i*(s+gap)+s+du, v, v+.22, z0+j*(s+gap), z0+j*(s+gap)+s, NOTES[R.randrange(5)])
def line(P, v, col=INK, r=.28): 
    for a, b in zip(P, P[1:]): tube('smooth', [(a[0], v, a[1]), (b[0], v, b[1])], r, 4, col, smooth=False)
def diagram(u0, u1, z0, z1, v, far=False, foot='', out=''):  # boxes and arrows in marker on a whiteboard; out: in its last box, foot: a line at its bottom
    w, h = u1-u0, z1-z0; B = [(.08, .68, .3, .2, ACC), (.56, .68, .34, .2, INK), (.08, .36, .3, .2, INK), (.56, .3, .34, .24, '#c8543a')]
    for x, y, a, b, c in B: ring('smooth', rect(u0+x*w, u0+(x+a)*w, z0+y*h, z0+(y+b)*h), rect(u0+x*w+.45, u0+(x+a)*w-.45, z0+y*h+.45, z0+(y+b)*h-.45), v-.1, v+.2, c)
    if out: word(out, u0+.73*w, v, z0+.42*h, h*.125, INK, w=.2, d=.2)
    for k, c in enumerate(foot): word(c, u0+w*(.1+.08*k), v, z0+.1*h, h*.062, INK, w=.26 if far else .2, d=.2)
    if far: return
    for P in ([(.38, .78), (.56, .78)], [(.23, .68), (.23, .56)], [(.38, .46), (.56, .42)], [(.73, .68), (.73, .54)]): line([(u0+a*w, z0+b*h) for a, b in P], v+.1)
    for k in range(1 if foot else 3): bx(u0+.08*w, u0+(.5-.1*k)*w, v, v+.2, z0+(.2-.07*k)*h, z0+(.2-.07*k)*h+.45, GREYD)

GLYPH.update({'0': [[(-.5, -1), (-.5, 1), (.5, 1), (.5, -1), (-.5, -1)]], '1': [[(-.3, .6), (.1, 1), (.1, -1)]], '2': [[(-.5, .7), (-.2, 1), (.3, 1), (.5, .7), (.5, .3), (-.5, -1), (.5, -1)]], '4': [[(.25, -1), (.25, 1), (-.5, -.3), (.55, -.3)]],
              '7': [[(-.5, 1), (.5, 1), (-.1, -1)]], '8': [[(-.5, -1), (-.5, 1), (.5, 1), (.5, -1), (-.5, -1)], [(-.5, 0), (.5, 0)]], '.': [[(-.08, -1), (.08, -1)]], 'A': [[(-.5, -1), (0, 1), (.5, -1)], [(-.3, -.3), (.3, -.3)]],
              'u': [[(0, -.9), (0, .9)], [(-.5, .3), (0, .9), (.5, .3)]], 'd': [[(0, .9), (0, -.9)], [(-.5, -.3), (0, -.9), (.5, -.3)]], 'l': [[(.6, 0), (-.6, 0)], [(-.1, .6), (-.6, 0), (-.1, -.6)]], 'r': [[(-.6, 0), (.6, 0)], [(.1, .6), (.6, 0), (.1, -.6)]]})
def d20(u, v, z, r):  # a twenty-sided die, resting on a face
    g = (1+5**.5)/2; P = [np.array(p, float) for a in (-1, 1) for b in (-g, g) for p in ((0, a, b), (a, b, 0), (b, 0, a))]
    T = [(i, j, k) for i in range(12) for j in range(i) for k in range(j) if all(abs(np.linalg.norm(P[x]-P[y])-2) < .01 for x, y in ((i, j), (j, k), (i, k)))]
    n = sum(P[q] for q in T[0]); n /= np.linalg.norm(n); a = np.cross(n, (0, 0, -1)); s_, c = np.linalg.norm(a), -n[2]; a /= s_; K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); M = np.eye(3)+s_*K+(1-c)*K@K
    Q = [M@p*r/1.902 for p in P]; lo = min(q[2] for q in Q); V = [(u+q[0], -v+q[1], z+q[2]-lo) for q in Q]
    F = [t if np.dot(np.cross(Q[t[1]]-Q[t[0]], Q[t[2]]-Q[t[0]]), Q[t[0]]) > 0 else t[::-1] for t in T]; add('smooth', V, F, [(V[i][0]*TILE, V[i][2]*TILE) for t in F for i in t], '#a63f2e', .06)
def desk(lectern=False, far=False):  # a standing desk, its oak top on two lifting columns; no partition
    W, T = (44, 21) if lectern else (64, 21); m = 19 if lectern else 24
    box('wood', .6, W-.6, 2.2, 23, T-1.7, T, OAK, b_(far, .5), jit=.04)
    for u in (7, W-10):
        box('smooth', u, u+3, 10.4, 13.6, 1.4, 11, BLACK, b_(far, .3), jit=0); box('smooth', u+.4, u+2.6, 10.8, 13.2, 11, T-1.7, GREY, 0, jit=0); box('smooth', u-.2, u+3.2, 3, 21.6, .2, 1.6, BLACK, b_(far, .5), jit=0); bx(u, u+3, 4, 21, T-2.6, T-1.7, BLACK)
    bx(8, W-8, 11.2, 12.8, T-3, T-1.8, BLACK); bx(W-17, W-12.6, 22.4, 23.4, T-2.6, T-1.8, BLACK)
    if not far: lit(W-16.4, W-15, 23.4, 23.5, T-2.4, T-2, GREEN, .5)
    monitor(m-(0 if lectern else 5), 5.4, T, 17 if lectern else 20, 11.6, 0, far)
    if not lectern:  # a second screen, upright
        box('smooth', 34.6, 38.6, 3.4, 7.4, T, T+.5, BLACK, 0); box('smooth', 31.6, 41.6, 5, 6.7, T+2, T+15.6, INK, b_(far, .4), jit=0); screen(32.4, 40.8, T+2.8, T+14.8, 7.3, 1, SCRW, .5, INK)
    keyboard(m-6.5, m+6.5, 13.6, 18.4, T, 5 if far else 10, 2 if far else 4, BLACK, '#e8e2d4'); mug(6 if lectern else 7, 16.6, T, MUST, far)
    if far: return
    mouse(m+9.4, 16, T); u = 36 if lectern else 57; pot(u, 7, T, 2.5, 3.6, '#c4704e'); leafy(u, 7, T+2.8, 3.8, 8.6, 13)
    paper(37 if lectern else 48, 17.2, 6, 7.6, T, .1, 4)
    if lectern: return
    for k, c in enumerate((NOTES[0], NOTES[2], NOTES[4])): bx(17+k*2.8, 19.2+k*2.8, 7.15, 7.3, T+15-(k % 2)*.4, T+17-(k % 2)*.4, c)
    lathe('smooth', [(1.7, 0), (2.1, .9), (1.8, 2), (.9, 2.5), (.05, 2.6)], 12, (58, 16.6, T), YELLOW, jit=0); lathe('smooth', [(1.1, 0), (1.35, .9), (1, 1.9), (.05, 2.2)], 12, (58, 17.2, T+2.3), YELLOW, jit=0); box('smooth', 57.4, 58.6, 18.2, 19.3, T+2.9, T+3.4, '#e8792e', .15)  # the duck one explains the bug to
def lifts(us, v0, v1, T, far=False):  # a small standing desk's lifting columns, each on its foot
    m = (v0+v1)/2
    for u in us: box('smooth', u-1.1, u+1.1, m-1.1, m+1.1, 1.2, T*.52, BLACK, b_(far, .25), jit=0); box('smooth', u-.8, u+.8, m-.8, m+.8, T*.52, T-1.2, GREY, 0, jit=0); box('smooth', u-1.3, u+1.3, v0, v1, .1, 1.3, BLACK, b_(far, .4), jit=0)
def console(far=False):  # 28 x 14 x 20: a helper's small standing desk, a laptop
    T = 15.4; box('wood', 2, 26, 1.6, 12.6, T-1.2, T, OAK, b_(far, .35), jit=.04); lifts((6, 22), 2.4, 11.8, T, far)
    box('smooth', 8.4, 19.6, 5.4, 11, T, T+.6, ALU, b_(far, .2), jit=0)
    if not far: bx(9.4, 18.6, 6.6, 9.6, T+.6, T+.75, INK)
    with at(tr(14, 5.4, T+.6), rot('x', .16)): box('smooth', -5.6, 5.6, -.45, .35, 0, 5.9, ALU, b_(far, .2), jit=0); screen(-4.9, 4.9, .6, 5.3, .85, 0, SCRW, .4, INK)
    if not far: mug(23.4, 8.4, T, GRN)
def roomcog(far=False):  # 32 x 10 x 24: the team's shared screen on a standing desk
    T = 15.6; box('wood', .8, 31.2, .6, 9.4, T-1.2, T, OAK, b_(far, .35), jit=.04); lifts((6, 26), .8, 9.2, T, far)
    box('smooth', 12.4, 19.6, 1.8, 5, T, T+.4, ALU, 0); box('smooth', 15.2, 16.8, 2.4, 3.2, T+.4, T+3, ALU, 0)
    box('smooth', 7.4, 24.6, 2.8, 4.4, T+1.4, 25.8, INK, b_(far, .3), jit=0); screen(8.2, 23.8, T+2.2, 25, 5, 0, SCRW, .5, INK)
    if not far: keyboard(10.4, 20.4, 6, 8.8, T, 8, 3, BLACK, '#e8e2d4'); mug(27.4, 5.6, T, MUST)
def cogitator(far=False):  # 164 x 24 x 98: a rack at each end, between them a plywood wall: the screens, the task boards
    box('smooth', .6, 163.4, .8, 22.6, 0, .9, BLACK, 0)
    for i, (a, b) in enumerate(((2, 25), (139, 162))): O.rack(a, b, far, i)
    for a, b in ((25.6, 52), (52, 112), (112, 138.4)): box('wood', a, b, 2, 11.6, .9, 91, PLY, b_(far, .4), jit=.05)
    box('smooth', 1, 163, 1.4, 13, 91, 94, BLACK, b_(far, .5), jit=.01)
    with ext(e=.55): bx(27, 137, 13, 13.6, 92, 93, MUST)
    box('smooth', 54, 110, 11.4, 14.2, 47, 85, INK, b_(far, .5), jit=0); screen(55.4, 108.6, 48.4, 83.6, 14.9, 1, SCRW, .8, INK)
    for a, b, k in ((54, 81, 0), (83, 110, 1)): box('smooth', a, b, 11.4, 14, 27, 45, INK, b_(far, .4), jit=0); screen(a+1.2, b-1.2, 28.2, 43.8, 14.7, k, SCRW, .7, INK)
    for q, u0 in enumerate((27.4, 114)):  # the task boards: three columns of notes
        box('smooth', u0, u0+22.6, 11.4, 12.6, 30, 86, ALU, b_(far, .3), jit=0); bx(u0+.8, u0+21.8, 12.6, 12.9, 30.8, 85.2, '#fbfbf8')
        for k in range(3): bx(u0+1.6+k*6.9, u0+6.8+k*6.9, 12.9, 13.1, 81.4, 83, (INK, ACC, GREEN)[k])
        for k in (1, 2): bx(u0+.75+k*6.9, u0+1+k*6.9, 12.9, 13, 32, 84, GREY)
        if far: notes(u0+1.6, 50, 3, 3, 12.9, 5, 1.9, 5+q, .2)
        else:
            for k in range(3): notes(u0+1.8+k*6.9, 34+(k*9 if q else (2-k)*8), 1, 8-k*2 if q else 4+k*2, 12.9, 4.6, 1.1, 10+k+q*3, .12)
    box('wood', 50, 114, 8, 21.6, 18, 20, OAK, b_(far, .4), jit=.03)
    for u in (52, 81, 110): box('smooth', u, u+2, 9, 20, .9, 18, BLACK, b_(far, .3), jit=0)
    keyboard(64, 77, 14.6, 19.4, 20, 5 if far else 10, 2 if far else 4, BLACK, '#e8e2d4'); keyboard(88, 101, 14.6, 19.4, 20, 5 if far else 10, 2 if far else 4, BLACK, '#e8e2d4'); mug(82, 17, 20, MUST, far)
    for u in (32, 132): pot(u, 16.6, .9, 4.6, 8, '#c4704e', far); leafy(u, 16.6, 7.4, 6.4, 19, 18, far, int(u))
def lord_desk(far=False):  # 88 x 20 x 22 (the app hangs SEAL at v 20), top 17.5: a long board on trestles, plants, books, the rubber duck
    T = 17.5; box('wood', 1, 87, 1, 19.8, T-2, T, OAK, b_(far, .5), jit=.04)
    for u, v, a, c in ((22, 17.4, .15, NOTES[4]), (68.4, 15.2, -.1, NOTES[0]), (70.6, 17.2, .22, NOTES[2])):  # notes lying near the edge, over the ones that hang (SEAL)
        with at(tr(u, v, T), rot('z', a)): bx(-1.4, 1.4, -1.4, 1.4, .02, .1+(u > 70)*.08, c); [bx(-.9, .8-.5*k, -.7+k*.7, -.55+k*.7, .1, .22, INK) for k in range(0 if far else 2)]
    for u in (12, 76):
        for v in (4, 17): tube('wood', [(u-1, v, T-2), (u-6, v, 0)], .9, 5 if far else 7, OAKD, smooth=False); tube('wood', [(u+1, v, T-2), (u+6, v, 0)], .9, 5 if far else 7, OAKD, smooth=False)
        box('wood', u-4.4, u+4.4, 3.4, 17.6, 6, 7.2, OAKD, b_(far, .2), jit=.03)
    rubber_duck(27, 14, T, far); box('wood', 37, 53, 16.4, 19, T, T+2.2, OAKD, b_(far, .3)); bx(38, 52, 19, 19.2, T+.3, T+1.9, CREAM_)
    if not far: word('127.0.0.1', 45, 19.2, T+1.1, 1.15, INK, w=.22, gap=.95, d=.1); d20(56, 16.4, T, 1.5)  # home, sweet home; the die that settles the estimates
    pot(80, 12, T, 2.6, 2.2, '#c4704e', far); leafy(80, 12, T+1.6, 4.4, 2.9, 14, far, 3); mug(33, 8, T, MUST, far)
    for k, (c, w) in enumerate(((GRN, 12), (MUST, 11), ('#a9573f', 10))):
        with at(tr(13, 12, T+k*1.7), rot('z', .1-k*.12)): box('smooth', -w/2, w/2, -4.2, 4.2, 0, 1.6, c, b_(far, .2), jit=.03); bx(-w/2+.3, w/2-.1, -4.3, 4.0, .3, 1.3, PAPER)
    paper(46, 9, 8, 9, T, .05, 0 if far else 5); paper(60, 13, 7, 9, T, -.15, 0 if far else 4)
def armchair(far=False):  # 36 x 24 x 40 in u 2..38, seat z 12, its front short of the shins (v 16): a wide green armchair on wooden legs
    C, s_ = '#5b7f62', 1 if far else 3; g_ = 'cloth'; b = b_(far, 1.7)
    for u in (8, 32):
        for v in (1.6, 13.4): tube('wood', [(20+(u-20)*.95, v, 6), (u+(1.6 if u > 20 else -1.6), v, 0)], 1, 5 if far else 8, OAKD, smooth=False)
    box(g_, 5, 35, -.6, 15, 4.6, 8.6, C, b, seg=s_, jit=.02); box(g_, 8.4, 31.6, 1, 15.6, 8.2, 12, '#6f9676', b, seg=s_, jit=.02)
    box(g_, 6.4, 33.6, -1.9, 2, 8, 35, C, b_(far, 2.2), seg=s_, jit=.02); box(g_, 9, 31, .6, 3.6, 12, 32.4, '#6f9676', b, seg=s_, jit=.02)
    for u in (3.4, 31.6): box(g_, u, u+5, -1, 16.6, 6, 19.6, C, b_(far, 2.1), seg=s_, jit=.02)
    if not far:
        with at(tr(12, 5, 13), rot('y', .3)): box('cloth', -3.6, 3.6, -1.4, 1.4, -.4, 7, MUST, 1.3, seg=3, jit=.02)  # a cushion

def window(far=False):  # 36 wide, the pane u 3..33, z 14..92: a workshop's window, its small panes in black steel
    ring('smooth', rect(1.4, 34.6, 11.6, 94.4), rect(3.4, 32.6, 14.4, 91.6), .5, 3, BLACK)
    for u in (10, 18, 26): box('smooth', u-.45, u+.45, .95, 2, 14, 92, BLACK, 0, jit=0)
    for z in range(27, 92, 13): box('smooth', 3, 33, .95, 2, z-.45, z+.45, BLACK, 0, jit=0)
    box('wood', .6, 35.4, .5, 6.4, 9.4, 11.8, OAK, b_(far, .4), jit=.03); box('smooth', 0, 36, .3, 2.6, 94.4, 97, '#8a4532', b_(far, .3), jit=.03)
    if not far:
        for u, r, h, s in ((9, 1.8, 5.6, 5), (26, 2.1, 7.4, 8)): pot(u, 3.6, 11.8, r, 2.8, CREAM_); leafy(u, 3.6, 13.8, r*1.2, h, 9, False, s)
def gate(far=False):  # 64 x 60, its opening u 16..48 under z 47: a glazed steel front under an oak beam
    for u0, u1 in ((3, 16), (48, 61)):
        ring('smooth', rect(u0, u1, 0, 48), rect(u0+1.4, u1-1.4, 1.8, 46.4), 1, 6, BLACK); bx(u0+1.4, u1-1.4, 2.6, 3.4, 1.8, 46.4, '#b9d3d8'); bx((u0+u1)/2-.4, (u0+u1)/2+.4, 2.4, 4, 1.8, 46.4, BLACK)
        for z in (16.6, 31.6): bx(u0+1.4, u1-1.4, 2.4, 4, z, z+.8, BLACK)
    box('wood', 1.6, 62.4, .4, 9.4, 47.6, 58.6, OAKD, b_(far, .7), jit=.04)
    with ext(e=.6): [tube('smooth', P, .5, 5, '#ffe2a0', smooth=False) for P in ([(26, 10, 56), (22, 10, 53), (26, 10, 50)], [(38, 10, 56), (42, 10, 53), (38, 10, 50)], [(33.6, 10, 56.4), (30.4, 10, 49.6)])]  # </> in bulbs
    bx(16, 48, .5, 14, 0, .5, '#6f5a40')
def leaf(far=False):
    ring('smooth', rect(0, 16, .4, 46.6), rect(1.3, 14.7, 3.4, 45.2), .5, 2.4, BLACK); bx(1.3, 14.7, 1.1, 1.8, 3.4, 45.2, '#c3dade')
    for z in (16.6, 31.6): bx(1.3, 14.7, .9, 2.2, z, z+.8, BLACK)
    tube('smooth', [(12.8, 2.4, 18), (12.8, 4, 18), (12.8, 4, 30), (12.8, 2.4, 30)], .5, 5 if far else 8, OAKD, smooth=False)
def pilaster(far=False):  # 14 x 8 x 124: a steel beam painted black
    for a, b in ((0, 12), (12, 60), (60, 110), (110, 123.6)): box('smooth', 1.4, 12.6, 5, 6.2, a, b, '#3a3e44', 0, jit=0); bx(5.8, 8.2, .3, 5, a, b, '#33373d'); box('smooth', 1.4, 12.6, .2, 1, a, b, '#3a3e44', 0, jit=0)
    if not far: rivets([(u, z) for z in range(8, 122, 14) for u in (3, 11)], 6.2, '#565b63', .55)
    box('smooth', .6, 13.4, .2, 7, 0, 2, BLACK, 0, jit=0)
def bike(far=False):  # 26 x 100: a bike hung by its front wheel, a whiteboard under it
    box('smooth', 1, 25, .4, 1.6, 5, 33, ALU, b_(far, .3), jit=0); bx(1.8, 24.2, 1.6, 1.9, 5.8, 32.2, '#fbfbf8'); diagram(2, 24, 6.4, 31.6, 2, far, foot='uuddlrlrBA')  # up up down down left right left right B A; bx(4, 22, 1.6, 3.4, 4.2, 5, ALU)
    n = 12 if far else 26; F = MUST
    for z in (84, 52): 
        P = circle(14.5, z, 9.2, n); tube('smooth', [(a, 3.4, b) for a, b in P], .62, 5 if far else 6, BLACK, smooth=False); disc(14.5, 3.4, z, 1, 1.6, ALU, 'smooth', 8, 0)
        if not far:
            for k in range(9): a = k*2*math.pi/9; tube('smooth', [(14.5, 3.4, z), (14.5+9*math.cos(a), 3.4, z+9*math.sin(a))], .1, 3, GREY, smooth=False)
    q = lambda *P, r=.62: tube('smooth', [(a, 3.4, b) for a, b in P], r, 5 if far else 7, F, smooth=False)
    CR, HD, ST = (14, 63), (7.4, 78.4), (5.6, 60)  # the crank, the head tube, the seat tube's top
    q(CR, HD); q(HD, ST); q(ST, CR); q(CR, (14.5, 52), r=.45); q(ST, (14.5, 52), r=.42); q(HD, (14.5, 84), r=.5)
    tube('smooth', [(5.6, 3.4, 60), (3.8, 3.4, 59.6)], .5, 5, ALU, smooth=False); box('leather', 2.6, 4, 2.5, 4.3, 56.6, 62, '#5a3d28', b_(far, .4), jit=0)
    tube('smooth', [(7.4, 3.4, 78.4), (5, 3.4, 77.6)], .5, 5, ALU, smooth=False); tube('smooth', [(5, 1.6, 77.6), (5, 7, 77.6)], .5, 5, BLACK, smooth=False)
    disc(14, 4.4, 63, 2.2, .4, INK, 'smooth', 10 if far else 16, 0); tube('smooth', [(14, 4.8, 63), (17, 4.8, 60.4)], .4, 4, ALU, smooth=False); tube('smooth', [(15.4, 4.2, 61.4), (15.6, 4.2, 52.8)], .16, 3, INK, smooth=False)
    tube('smooth', [(14.5, .4, 94.6), (14.5, 4.4, 94.6), (14.5, 4.6, 92.2)], .5, 5, INK, smooth=False)  # the hook
def neon(far=False):  # 36 x 3 x 36 behind the lead, clear of the chair: braces in neon on an oak round, on its easel
  with at(tr(0, -1.6, 0)):
    for u in (9, 31): tube('wood', [(20+(u-20)*.5, .6, 30), (u, .9, 0)], .7, 3 if far else 7, OAKD, smooth=False)
    box('wood', 8, 32, -.2, 3.6, 2.4, 3.8, OAKD, 0 if far else .3, jit=.02)
    cyl('wood', (20, 1.1, 19.8), 16, 1.6, 16 if far else 34, .3, OAKD, 'v'); s = 5 if far else 7
    with ext(e=.9):
        for k in (-1, 1): tube('smooth', [(20+k*x, 2.8, z+1.8) for x, z in ((4, 28), (7, 27), (7.2, 21), (10.4, 18), (7.2, 15), (7, 9), (4, 8))], .75, s, '#ffb347', 4)
        for z in (16.2, 23.4): lathe('smooth', [(.05, -1.1), (1.1, 0), (.05, 1.1)], 8, (20, 2.8, z), '#7ff0c0')
def banner(far=False):  # 24 x 30: a whiteboard leaning on its easel: the front legs behind the board, along it, the third behind
    with at(tr(0, 2.4, 0), rot('x', -.11)):
        for u in (3, 20): tube('smooth', [(u+.5, .6, 28), (u-.4, .6, .3)], .5, 5 if far else 7, OAKD, smooth=False)
        bx(2, 22, .9, 3.1, 6.1, 7, OAKD)
        box('smooth', 1, 23, 1.2, 2.2, 7, 29.6, ALU, b_(far, .3), jit=0); bx(1.8, 22.2, 2.2, 2.5, 7.8, 28.8, '#fbfbf8'); diagram(2.4, 21.6, 8.4, 28.4, 2.55, far, out='42')
    tube('smooth', [(12, 0, 26), (12, -1.4, .2)], .5, 5, OAKD, smooth=False)
def rubber_duck(u, v, z, far=False):  # 5 wide, 6 high, on the lead's desk, facing whoever comes
    n = 6 if far else 12
    with at(tr(u, v, z), np.diag([.68, .68, .68, 1]), tr(-6, -1.6, -6)):
        lathe('smooth', [(.05, 0), (2.4, .4), (3.3, 2.4), (2.6, 4.6), (1.4, 5.6)], n, (6, 1.6, 6), YELLOW, jit=0); lathe('smooth', [(1, 0), (2.1, 1.4), (2, 3), (.05, 4)], n, (6, 1.6, 11), YELLOW, jit=0); box('smooth', 4.9, 7.1, 3.2, 4.8, 12.6, 13.4, '#e8792e', b_(far, .3))
        for u_ in (5.2, 6.8): disc(u_, 3.55, 13.9, .28, .2, INK, 'smooth', 6, 0)
def sticky(w, h, col, curl=.8, lines=2, far=False):  # a sticky note hanging from the origin, its glued strip on a south face, its foot curling out
    n = 2 if far else 5; P = [(-h*k/n, .08+curl*(k/n)**2.2) for k in range(n+1)]; V = [(x, -v, z) for z, v in P for x in (-w/2, w/2)]; F = []
    for k in range(n): q = (2*k+2, 2*k+3, 2*k+1, 2*k); F += [q, q[::-1]]
    add('smooth', V, F, [(V[i][0]*TILE, V[i][2]*TILE) for t in F for i in t], col, .02)
    for k in range(0 if far else lines): z = -h*(.32+.2*k); v = .12+curl*(-z/h)**2.2; bx(-w*.34, w*(.3-.2*k), v, v+.05, z, z+.16, INK)
def stickies(far=False):  # 1..11 x 3 x 20, its back on the desk's front edge (z 9.5..11.5): notes stuck on it, hanging
    for u, z, a, w, h, c, q in ((3.6, 11.2, .07, 2.7, 2.9, NOTES[0], .7), (7, 10.9, -.12, 2.7, 3.1, NOTES[2], 1.2)):
        with at(tr(u, -.2, z), rot('y', a)): sticky(w, h, c, q, 2, far)

BK = ['#a9573f', GRN, MUST, '#39506e', CREAM_, '#7a4a30', '#5f8f96']
def books_row(u0, u1, z, far, h0=8, h1=11, seed=0):
    R.seed(100+seed); u = u0
    while u < u1-1.4:
        w = R.uniform(1.1, 2.4)*(2.2 if far else 1); w = min(w, u1-u); h = R.uniform(h0, h1); d = R.uniform(5, 6.4)
        if R.random() < .93:
            c = BK[R.randrange(7)]; box('smooth', u+.05, u+w-.05, 1.6, 1.6+d, z, z+h, c, 0, jit=.06)
            if not far and w > 1.5: bx(u+.3, u+w-.3, 1.6+d, 1.7+d, z+h*.62, z+h*.76, CREAM_ if c != CREAM_ else INK)
        u += w
def shelf(b=False, far=False):  # 64 x 10 x 42: oak boards on black pipe
    n = 4 if far else 7
    for u in (2, 32, 62):
        for v in (1.6, 8): tube('smooth', [(u, v, 0), (u, v, 42)], .6, n, BLACK, smooth=False)
    for z in (3, 15.4, 27.8, 40.4): box('wood', 0, 64, .4, 9.4, z, z+1.4, OAK, b_(far, .25), jit=.04)
    q = 7*b; books_row(3.4, 30.6, 16.8, far, seed=1+q); books_row(33.6, 50, 16.8, far, seed=2+q); books_row(3.4, 20, 29.2, far, seed=3+q); books_row(42, 60.6, 29.2, far, seed=4+q)
    for i, u in enumerate((4, 18.6, 33.6, 48.2)):  # crates and baskets on the lowest board
        if (i+b) % 2: box('wood', u, u+12.6, 1.2, 8.8, 4.4, 13, PLY, b_(far, .25), jit=.05); bx(u+4, u+8.6, 8.8, 9, 9.6, 11, INK)
        else: books_row(u, u+12.4, 4.4, far, 7.4, 10, 20+i+q)
    pot(56, 5, 16.8, 2.9, 4, '#c4704e', far); leafy(56, 5, 20, 3.6, 7, 12, far, 6+b); pot(25.6, 5, 29.2, 2.8, 3.8, CREAM_, far); leafy(25.6, 5, 32.2, 3.8, 8, 12, far, 7+b)
    if b: box('smooth', 33.6, 40.4, 2, 7.4, 29.2, 33.6, '#39506e', b_(far, .3), jit=0); box('smooth', 34, 40, 2.4, 7, 33.6, 36.4, '#c8543a', b_(far, .3), jit=0)  # board games
    else: lathe('smooth', [(1.6, 0), (2.4, 2), (1.9, 5.4), (.9, 6.6), (.9, 8)], 8 if far else 16, (37, 5, 29.2), '#5f8f96', jit=0)
def coffee(far=False):  # the coffee machine, its screen reading 418: it is a teapot, it says
    worn(S_, S_.recaff, far, GREY=PLY, ALU=CREAM_, INK='#a63f2e', TOP=OAK, GREYD=BLACK); word('418', 13, 12.9, 29.2, 1.3, INK, w=.22, gap=.9, d=.12); [bx(7.8, b, 12.9, 13, z, z+.35, INK) for z, b in ((31.4, 12.6), (30.5, 11))]
def beanbag(far=False):  # 28 x 24 x 24
    if far: lathe('cloth', [(8, 0), (12, 4), (10.6, 11), (6, 18), (2, 22.6), (.1, 23)], 12, (14, 12, 0), MUST); return
    f = lambda X: smin(ell(X, (14, -12.6, 6.4), (12.6, 10.8, 7.6)), ell(X, (14, -8.4, 13), (8.4, 6.6, 8.6)), 4)
    def h(X): a = np.arctan2(X[1]+12, X[0]-14); return smax(f(X)-.28*np.sin(a*8)*ramp(X[2], 3, 20), .1-X[2], .4)
    sdf('cloth', h, (.4, -23.8, -.4), (27.6, -.6, 23.8), .6, MUST, ratio=.3)
def reads(far=False):  # 36 x 10 x 14: books and pads lying in a pile
    for k, (u, z, w, c, a) in enumerate(((9.6, 0, 14, '#a9573f', .05), (25.4, 0, 15, GRN, -.08), (17, 3, 14, CREAM_, .1), (22, 6, 13, MUST, -.12), (19, 9, 12, '#39506e', .06))):
        with at(tr(u, 5, z), rot('z', a)):
            box('smooth', -w/2, w/2, -4, 4, 0, 2.8, c, b_(far, .3), jit=.03)
            if not far: bx(-w/2+.3, w/2-.3, 4, 4.12, .5, 2.3, PAPER)

def hill(k, far=False):  # what stands round the workshop, 1190 high at the most, at a fifth of its size: two mountains and a wooded hill, their feet in the mist
    R.seed(50+k); H = 1190; B = (470, 520, 440)[k]; na, nr = (12, 5) if far else (30, 12); ph = [R.uniform(0, 6.3) for _ in range(5)]
    def z(a, t):  # t: 0 the top, 1 the foot
        rg = .5+.5*math.sin(a*3+ph[0])*math.cos(a*2+ph[1]); q = 1-t**1.6 if k == 1 else (1-t)**1.2
        return H*max(0, q-(.16*rg*math.sin(t*math.pi))+(.05*math.sin(a*7+ph[2]+t*9)*math.sin(t*math.pi) if k != 1 else 0))
    V = [(0, 0, H)]; C = [hexc('#eef3f6' if k == 2 else '#8f9aa0' if k == 0 else '#5f7f58')]
    for i in range(1, nr+1):
        t = i/nr
        for j in range(na):
            a = 2*math.pi*j/na; r = B*t*(1+.16*math.sin(a*3+ph[3])+.08*math.sin(a*5+ph[4])); h = z(a, t) if i < nr else -160; V.append((r*math.cos(a), r*math.sin(a), h)); e = h/H+.05*math.sin(a*9+i)
            C.append(hexc(('#eef3f6' if e > .8 and k == 2 else '#8b959b' if e > .62 else '#6f8468' if e > .5 else '#527250') if k != 1 else ('#5f7f58' if (i+j) % 3 else '#4d6e4a')))
    F = [(0, 1+j, 1+(j+1) % na) for j in range(na)]+[(1+(i-1)*na+j, 1+i*na+j, 1+i*na+(j+1) % na, 1+(i-1)*na+(j+1) % na) for i in range(1, nr) for j in range(na)]
    with at(sc(.2)):
        add('smooth', V, F, [(V[i][0]*.004, V[i][1]*.004) for f in F for i in f], np.array(C), 0)
        if k == 0: return
        for q in range((10 if k == 1 else 6) if far else (60 if k == 1 else 24)):  # firs
            a = R.uniform(0, 6.283); t = R.uniform(.03, .6) if k == 1 else R.uniform(.3, .6); r = B*t*(1+.16*math.sin(a*3+ph[3])+.08*math.sin(a*5+ph[4])); h = R.uniform(48, 90)*(1.5 if far else 1); w = h*.24
            lathe('smooth', [(w, 0), (w*.45, h*.42), (w*.7, h*.42), (.5, h)] if not far else [(w, 0), (.5, h)], 4 if far else 6, (r*math.cos(a), -r*math.sin(a), z(a, t)-14), ('#36573c', '#2f4d37', '#44694a')[q % 3], jit=.04)

WARM_ = dict(NAVY=GRN, NAVYL=GRND, ACC=MUST, SKY='#d7b98a', TOP=OAK, GREYD=BLACK)
def w(mod, f, **c): return lambda far=False: worn(mod, f, far, **{**{k: v for k, v in WARM_.items() if hasattr(mod, k)}, **c})
OFFICE = {'HONOURS': (w(W_, W_.honours, GREYD=OAKD, NAVY='#2f3a34', NAVYL=GRN), 1100, 600), 'MAILBOX': (w(W_, W_.mailbox, NAVY=MUST), 900, 220),
          'CENSER': (w(W_, W_.censer, NAVY=BLACK), 700, 300), 'HANGING_B': (w(W_, W_.hanging_b, NAVY='#c4704e'), 1100, 420), 'BOOKS': (w(S_, S_.books, GREYD='#a9573f'), 500, 120), 'CANDLES': (w(S_, S_.candles, NAVY='#c4704e'), 1400, 440),
          'PAPER_STACK': (w(S_, S_.paper_stack), 500, 160), 'LOOSE_A': (w(S_, S_.loose_a), 90, 30), 'LOOSE_B': (w(S_, S_.loose_b), 110, 30), 'SHELF_ARCHIVE': (w(S_, S_.archive, GREYD='#a9573f'), 2200, 500),
          'BRAZIER': (w(S_, S_.brazier, BRASS=OAKD), 900, 440), 'RECAFF': (coffee, 1600, 650), 'BENCH': (w(S_, S_.bench, NAVYL=MUST, ALU=BLACK), 400, 160), 'TABLE': (w(S_, S_.table, ALU=BLACK), 2600, 860)}
T_ = {'desk': (desk, 3300, 1100), 'lectern': (lambda far=False: desk(True, far), 2900, 900), 'console': (console, 900, 300), 'roomcog': (roomcog, 1100, 300), 'COGITATOR': (cogitator, 9000, 3000), 'LORD_DESK': (lord_desk, 2800, 900), 'THRONE': (armchair, 2600, 760),
      'WINDOW': (window, 1400, 300), 'GATE': (gate, 900, 400), 'LEAF': (leaf, 300, 150), 'PILASTER': (pilaster, 740, 160), 'HANGING': (bike, 2300, 1400), 'COG_MECH': (neon, 1200, 860), 'BANNER': (banner, 800, 400), 'SEAL': (stickies, 540, 300),
      'SHELF': (shelf, 4000, 1300), 'SHELF_B': (lambda far=False: shelf(True, far), 4000, 1300), 'CRATE': (beanbag, 1400, 420), 'SCROLL_PILE': (reads, 600, 140), **{f'TOWER_{k}': ((lambda k: lambda far=False: hill(k, far))(k), 2600, 640) for k in range(3)}, **OFFICE}
PIECES = T_
FARS = {n: (lambda f: lambda: f(far=True))(t[0]) for n, t in T_.items()}
