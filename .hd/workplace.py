# Workplace, Head Office: the HD pieces of a corporate floor. The parts: workplace_office.py (desks, the manager's corner, the
# server row), workplace_walls.py, workplace_store.py, the people workplace_people.py. It borrows Breaking Bad's helpers
# (breakingbad_kit.py, breakingbad_body.py). Build it from an Administratum checkout (docs/hd-worlds.md):
# blender -b --factory-startup --python tools/hd_art/worlds/build.py -- <this file> <the theme's folder>
import workplace_office, workplace_walls, workplace_store
from workplace_people import PEOPLE

MODELS = {}
FAR = {}
for m in (workplace_office, workplace_walls, workplace_store):
    MODELS.update({n: (f, (near, far)) for n, (f, near, far) in m.PIECES.items()}); FAR.update(m.FARS)
MODELS.update(PEOPLE)
