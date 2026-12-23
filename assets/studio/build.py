"""Redraw every picture on the profile:  python build.py [output folder]

Standard library only. The small lamps on the wall and the hats on the helpers are
for the holidays; python build.py --no-season draws everything without them.
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import flow
import hero
import seat
import wall


def draw(job, path, season):
    for m in (flow, hero, seat, wall):
        m.SEASON = season
    fn, args = {
        'office': (hero.build, (hero.WIDE,)), 'office-small': (hero.build, (hero.TALL,)),
        'ticket': (flow.build, ()), 'ticket-small': (flow.build, (176,)),
        'tools': (wall.build, ()), 'tools-small': (wall.build, (True,)),
        'seat': (seat.build, ()), 'seat-small': (seat.build, (True,)),
    }[job]
    return job, fn(os.path.join(path, job + '.svg'), *args)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    target = os.path.abspath(args[0] if args else os.path.join(HERE, '..'))
    jobs = ['office', 'office-small', 'ticket', 'ticket-small', 'tools', 'tools-small', 'seat', 'seat-small']
    with ProcessPoolExecutor(max_workers=4) as pool:
        for f in [pool.submit(draw, j, target, '--no-season' not in sys.argv) for j in jobs]:
            print(*f.result())
