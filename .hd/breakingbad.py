# Breaking Bad's HD pieces: the superlab under the laundry. The parts: breakingbad_lab.py (workstations, the reactor line),
# breakingbad_walls.py, breakingbad_store.py, the people breakingbad_people.py. Build it from an Administratum checkout
# (docs/hd-worlds.md): blender -b --factory-startup --python tools/hd_art/worlds/build.py -- <this file> <the theme's folder>
import os
from breakingbad_kit import *
import breakingbad_lab, breakingbad_walls, breakingbad_store

MODELS = {}
FAR = {}
for m in (breakingbad_lab, breakingbad_walls, breakingbad_store):
    MODELS.update({n: (f, (near, far)) for n, (f, near, far) in m.PIECES.items()}); FAR.update(m.FARS)
if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(breakingbad_lab.__file__)), 'breakingbad_people.py')):
    from breakingbad_people import PEOPLE
    MODELS.update(PEOPLE)
