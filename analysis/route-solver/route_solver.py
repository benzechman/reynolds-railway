#!/usr/bin/env python3
"""Reynolds Railway route solver (downtown crossing).

Runs in a few seconds with plain Python 3, no installs:
    python3 route_solver.py

What it does
  1. Builds the downtown street network as nodes (intersections) and arcs (blocks).
  2. Gives every arc a cost  c = L * (3 - S) / 2,  where L is length in miles and
     S is the weighted 1-to-3 Tier 1 score of the block (six checks).
  3. Solves  min Z = sum(c * x)  from Marshall St & 8th St to Patterson Ave & 3rd St
     with Dijkstra's shortest-path algorithm (the method ArcGIS Network Analyst uses).
  4. Re-solves under scenarios that remove arcs (hard constraints).
  5. Monte Carlo: redraws the six check weights at random and counts how often
     each cross-town street wins.

Data: Segments tab of the "Reynolds Railway Traffic Analysis" workbook, read 2026-11-20.
Limits: only the five cross-town streets are in the network (no north-south links
between Marshall and Patterson), lane widths are not measured yet (scored 3 by
default), and only traffic checks are scored. Cost, ridership and historic terms
are not in the data yet.
"""
import heapq
import random

CHECKS = ["V/C today", "V/C with streetcar", "Lane width", "Signals per mile",
          "Parking lost", "Rail crossings"]

# Block scores on the six checks, from the Segments tab.
MARSHALL = [3, 3, 3, 1, 3, 3]
PATTERSON = [3, 3, 3, 1, 1, 3]
CROSS = {            # street: (length mi, scores, at-grade K-Line crossings)
    "MLK/8th": (0.472, [3, 3, 3, 1, 3, 3], 0),
    "7th":     (0.444, [3, 3, 3, 1, 3, 2], 1),
    "6th":     (0.418, [3, 3, 3, 1, 1, 2], 1),
    "5th":     (0.394, [3, 3, 3, 1, 1, 3], 0),
    "4th":     (0.394, [3, 3, 3, 1, 1, 2], 1),
}
ORDER = ["MLK/8th", "7th", "6th", "5th", "4th"]            # north to south
MARSHALL_LEN = [0.106, 0.131, 0.107, 0.104]                # 8th-7th, 7th-6th, 6th-5th, 5th-4th
PATTERSON_LEN = [0.123, 0.059, 0.107, 0.105, 0.049]        # MLK-7th ... 4th-3rd


def build_arcs():
    """Directed arcs: (from, to, name, length, scores, crossings, parking_lost)."""
    arcs = []
    for i in range(4):
        arcs.append((f"Marshall@{ORDER[i]}", f"Marshall@{ORDER[i+1]}",
                     f"Marshall St {ORDER[i]} to {ORDER[i+1]}", MARSHALL_LEN[i], MARSHALL, 0, False))
    for st in ORDER:
        L, sc, xing = CROSS[st]
        arcs.append((f"Marshall@{st}", f"Patterson@{st}", f"{st} St", L, sc, xing, sc[4] == 1))
    stops = ORDER + ["3rd"]
    for i in range(5):
        arcs.append((f"Patterson@{stops[i]}", f"Patterson@{stops[i+1]}",
                     f"Patterson Ave {stops[i]} to {stops[i+1]}", PATTERSON_LEN[i], PATTERSON, 0, True))
    return arcs


def score(scores, w):
    return sum(s * wi for s, wi in zip(scores, w)) / sum(w)


def solve(arcs, w, banned=lambda a: False):
    """Dijkstra from Marshall@MLK/8th to Patterson@3rd. Returns (Z, miles, [arc names])."""
    src, dst = "Marshall@MLK/8th", "Patterson@3rd"
    out = {}
    for a in arcs:
        if not banned(a):
            cost = a[3] * (3 - score(a[4], w)) / 2
            out.setdefault(a[0], []).append((a[1], cost, a))
    best, prev, heap = {src: 0.0}, {}, [(0.0, src)]
    while heap:
        d, n = heapq.heappop(heap)
        if n == dst:
            break
        if d > best.get(n, 1e9):
            continue
        for m, c, a in out.get(n, []):
            if d + c < best.get(m, 1e9):
                best[m], prev[m] = d + c, (n, a)
                heapq.heappush(heap, (d + c, m))
    if dst not in best:
        return None
    path, n = [], dst
    while n != src:
        n, a = prev[n]
        path.append(a)
    path.reverse()
    return best[dst], sum(a[3] for a in path), path


def cross_street(path):
    return next(a[2] for a in path if a[2].endswith(" St") and "Marshall" not in a[2])


def main():
    arcs = build_arcs()
    equal = [1] * 6
    print("OBJECTIVE  min Z = sum over blocks of  L * (3 - S) / 2 * x")
    print("CONSTRAINT one connected path, Marshall & 8th to Patterson & 3rd\n")

    print("All five cross-town streets, equal weights")
    print(f"  {'Street':<10}{'Miles':>7}{'Score':>8}{'Z':>9}")
    rows = []
    for st in ORDER:
        r = solve(arcs, equal, banned=lambda a, st=st: a[2].endswith(" St") and "Marshall" not in a[2] and a[2] != f"{st} St")
        z, mi, path = r
        s = sum(a[3] * score(a[4], equal) for a in path) / mi
        rows.append((z, st, mi, s))
    for z, st, mi, s in sorted(rows):
        print(f"  {st:<10}{mi:>7.2f}{s:>8.2f}{z:>9.3f}")

    scenarios = [
        ("Base case", lambda a: False),
        ("No at-grade rail crossing", lambda a: a[5] > 0),
        ("Keep parking on the cross street", lambda a: a[2].endswith(" St") and "Marshall" not in a[2] and a[6]),
        ("MLK closed to the streetcar", lambda a: a[2] == "MLK/8th St"),
    ]
    print("\nScenarios (hard constraints remove blocks, then re-solve)")
    for name, ban in scenarios:
        r = solve(arcs, equal, ban)
        if r is None:
            print(f"  {name:<34} no feasible route")
        else:
            print(f"  {name:<34} {cross_street(r[2]):<11} Z = {r[0]:.3f}, {r[1]:.2f} mi")

    runs, wins = 10000, {}
    random.seed(314)
    for _ in range(runs):
        w = [random.expovariate(1.0) for _ in range(6)]     # random weights, any mix
        st = cross_street(solve(arcs, w)[2])
        wins[st] = wins.get(st, 0) + 1
    print(f"\nMonte Carlo, {runs:,} random weight sets (share of runs each street wins)")
    for st, n in sorted(wins.items(), key=lambda kv: -kv[1]):
        print(f"  {st:<11}{100 * n / runs:>6.1f}%")
    print("\nRead: traffic alone prefers the street with no parking loss and no rail")
    print("crossing. 4th St was chosen for where it lands, which this data does not score.")


if __name__ == "__main__":
    main()
