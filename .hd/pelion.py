# Pelion's HD pieces: the school of Chiron. The parts: pelion_school.py (tables, the mechanism), pelion_walls.py, pelion_store.py,
# the people pelion_people.py, Chiron pelion_chiron.py. Build it from an Administratum checkout (docs/hd-worlds.md):
# blender -b --factory-startup --python tools/hd_art/worlds/build.py -- <this file> <the theme's folder>
import os
from pelion_kit import *
HERE = os.path.dirname(os.path.abspath(__import__("pelion_kit").__file__))
MODELS = {}
FAR = {}
for m in ('pelion_school', 'pelion_walls', 'pelion_store'):
    if os.path.exists(os.path.join(HERE, m+'.py')):
        for n, (f, near, away) in __import__(m).PIECES.items(): MODELS[n] = (f, (near, away)); FAR[n] = far(f)
from pelion_people import PEOPLE
from pelion_chiron import magos
MODELS.update(PEOPLE); MODELS['MAGOS'] = (magos, (11200, 1300))
