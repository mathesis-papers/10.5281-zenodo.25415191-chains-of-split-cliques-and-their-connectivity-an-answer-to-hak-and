# Chains of split cliques and their connectivity

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice. The bibliography is in the LaTeX file. The byline is Haobo Ma and Wenlin Zhang. The licence is CC BY 4.0.

The Lean declaration `D5.S3.Combinatorics.Graph.Triameter.question1` proves the classification in Theorem 1 with layers given by the fibres of a surjection. Proposition 2 follows from the written interface-cut proof. [CliqueChains.lean, line 437](https://github.com/the-omega-institute/trureturing/blob/6b8f8ac7e348407cbe2434a5ff8cdc860deda03d/D5/S3/Combinatorics/Graph/Triameter/CliqueChains.lean#L437)

Run `python3 check_small.py` and `python3 check_cuts.py` with the Python 3 standard library. The first check compares the numerical equality with the layer construction on all connected labelled graphs of orders 1 through 6. The second compares matching sizes and vertex covers with cuts found by vertex deletion. It checks all nonempty interfaces between two three-vertex layers, all pairs of nonempty interfaces between two-vertex layers on a single chain or separate chains, and 36 examples attaining the integer bound with up to three peripheral cliques and connectivity up to three.
