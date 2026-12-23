# Workplace, Dev Loft: the HD pieces of a converted workshop where
# the developers are at ease. devloft_room.py: desks, racks, shelves, windows, the bike, the hills outside; devloft_people.py.
# The pieces that change only of colour are Head Office's (workplace_*.py), whose helpers it borrows. Build it as they are:
# blender -b --factory-startup --python tools/hd_art/worlds/build.py -- <this file> <the theme's folder>
import devloft_room
from devloft_people import PEOPLE

MODELS = {n: (f, (near, far)) for n, (f, near, far) in devloft_room.PIECES.items()}
FAR = dict(devloft_room.FARS)
MODELS.update(PEOPLE)
