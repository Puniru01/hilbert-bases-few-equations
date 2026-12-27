# Reproducing the computation for three equations

[Paper, §§2–3](../paper.pdf) · [Proofs](../proofs/README.md) · [File hashes](../../../PROVENANCE.json)

Run the commands in this directory with Python 3.10 or newer. The Python code uses the standard library. Use a recent Clang or GCC with 64-bit unsigned long long and 32-bit int for the full search. Use a fresh output name each time.

## Check the deposited results

```sh
python -B check_capacity_logs.py
```

The checker compares the subgroup list with Hermite normal form enumeration. It checks the stored groups, row choices, coverage and statistics. The capacity logs cover 185 representatives. The earlier plane search overlaps on 177 and shares code with the capacity search. The earlier Python logs provide comparisons on 126. The trial file repeats a single representative. These comparisons do not certify the pruning proof or rerun the C program.

## Run the full search

```sh
clang -O3 -std=c11 rank3_capacity.c -o capacity
python -B rank3_planes.py --run ./capacity --d 3 4 5 6 7 8 9 10 --out replay.jsonl
python -B check_capacity_logs.py replay.jsonl
```

On Windows use `capacity.exe` as the compiler output and as the argument to `--run`. Give all eight values of d explicitly. The default stops at nine. To divide the work, select one d at a time and optionally specify a zero-based half-open interval with `--first` and `--stop`. Pass all disjoint output files together to the checker in the last command. Any failure or incomplete run must be investigated before using the result.

The search uses d for the largest minor on the retained support. The proof excludes d below three. The expected totals for d from 3 through 10 are 265,861,737 nodes, 68,104,426 terminals with label 0 and 25,382 with label 1. The greatest depth is 54. There are no unresolved terminals. See §3.3 for the breakdown and label definitions.

At release the capacity program was rebuilt and all 185 representatives were replayed from the distributed inputs. Every result vector matched, including the node counts. A separate earlier check on an extracted archive covered only 26 representatives at d = 3, 4, 5.

## Files

- `rank3_capacity.c` and `rank3_planes.py` implement the main search and its driver. The earlier source comment referring to research note 61 corresponds to the algorithm documented in §§2–3.
- `capacity_*.jsonl` are the primary results and one trial. Each record contains d, an orbit index, a subgroup, the coordinate rows and the result vector.
- `rank3_planes.c` and `planes_*.jsonl` record the earlier variant.
- `rank3verify.py` supplies the HNF enumeration. The three `.log` files supply earlier Python results. Keep these files beside the driver.
- `check_capacity_logs.py` reads all three sets. A successful full replay ends with a match against the archived capacity results.
