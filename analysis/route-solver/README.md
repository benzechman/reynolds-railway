# Route solver (downtown crossing)

[`route_solver.py`](route_solver.py) treats the downtown part of Corridor A as a shortest-path problem. It finds the lowest-cost streetcar path from Marshall St and 8th St to Patterson Ave and 3rd St, then tests how much that answer depends on the weights.

## How to run

```
cd analysis/route-solver
python3 route_solver.py
```

Python 3 standard library only (`heapq`, `random`). No installs, no input files, no arguments. It finishes in a few seconds and prints plain text. Nothing is written to disk.

## What it does

1. Builds a small directed street network: Marshall St (north to south), five cross-town streets (MLK/8th, 7th, 6th, 5th, 4th) and Patterson Ave (north to south, ending at 3rd).
2. Gives every block a cost `c = L * (3 - S) / 2`, where `L` is the block length in miles and `S` is the weighted 1 to 3 Tier 1 score of the block on six checks: V/C today, V/C with streetcar, lane width, signals per mile, parking lost, rail crossings.
3. Solves `min Z = sum(c * x)` with Dijkstra's shortest-path algorithm.
4. Solves again under scenarios that remove blocks (no at-grade rail crossing, keep parking on the cross street, MLK closed to the streetcar).
5. Runs a Monte Carlo test: 10,000 random weight sets (exponential draws, fixed seed 314) and counts how often each cross-town street wins.

## Inputs

All inputs are hard-coded at the top of the script:

- block lengths and six-check scores, copied from the Segments tab of the team's "Reynolds Railway Traffic Analysis" workbook (read 2026-11-20),
- the count of at-grade K-Line crossings per cross-town street.

To change the data, edit `MARSHALL`, `PATTERSON`, `CROSS`, `MARSHALL_LEN` and `PATTERSON_LEN`.

## Output

- a table of the five cross-town options under equal weights (miles, length-weighted score, Z),
- the winning street and Z for each scenario,
- the share of Monte Carlo runs each street wins,
- a one-line reading of the result.

## How to read the result

The solver and the team's working choice disagree, and that is expected. With equal weights the solver picks MLK/8th, and across the 10,000 weight draws 7th wins 44.6% of runs, MLK/8th 43.0%, 5th 12.5% and 4th 0%. The team is carrying 4th St forward for where it lands at the east end (close to the inactive rail line), which this data does not score. The script says so in its closing note. Treat the output as a traffic-only screen, not a route decision.

## Limits (from the script's own notes)

- Only the five cross-town streets are in the network. There are no north-south links between Marshall and Patterson.
- Lane widths are not measured yet, so that check is scored 3 by default.
- Only traffic checks are scored. Cost, ridership and historic terms are not in the data yet.
- The street scores are preliminary: they rest on estimated volumes from a planning-level workbook.
