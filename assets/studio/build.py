"""Rebuild every picture on the profile:  python build.py [output folder]

Standard library only. To refresh the ski run, save a new contributions.json first:

  gh api graphql -f query='{ user(login:"mrXrobot26"){ contributionsCollection(
    from:"2026-01-01T00:00:00Z", to:"2026-12-31T23:59:59Z"){ contributionCalendar{ totalContributions
    weeks{ contributionDays{ date contributionCount } } } } } }' > contributions.json
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import forest
import hero
import indoors
import slope


def jobs(out):
    p = lambda f: os.path.join(out, f)
    return [
        (hero.build, (p('hero.svg'),), {}),
        (hero.build, (p('hero-small.svg'),), dict(view=(70, 0, 170, hero.H), chat=hero.SMALL)),
        (forest.build, (p('skills.svg'),), {}),
        (slope.build, (p('year.svg'),), {}),
        (indoors.sleep, (p('sleep.svg'),), {}),
        *[(indoors.gift, (p(f'{n.lower()}.svg'), n, *rest), {}) for n, *rest in indoors.GIFTS],
    ]


if __name__ == '__main__':
    target = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..'))
    os.chdir(HERE)
    with ProcessPoolExecutor(max_workers=4) as pool:
        for f in [pool.submit(fn, *a, **k) for fn, a, k in jobs(target)]:
            f.result()
