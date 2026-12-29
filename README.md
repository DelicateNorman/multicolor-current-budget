# How many independently operated solar strings?

[Analysis, 23 pages](proof.pdf) · [text and sources](proof.md) · [work log](log.md)

Ideal reciprocal spectral windows, cold to hot temperature ratio 1/20, exact common current within each string. Pages 2–3 give the model and question. Results for review: two uniform loss bounds (arbitrary and consecutive wiring), an independent benchmark and strict separation at the crossover. The [supplement](correction.pdf) proves the leading limit suggested in review and asks for its finite-size correction. See [source](correction.md) and [revision record](revision.md).

## Reproduce

Tested with Python 3.12.3. [verify.py](verify.py) needs only python-flint and reads [samples.json](samples.json). Run the other checks with assertions enabled.

```sh
python -m pip install python-flint==0.9.0
python verify.py samples.json
python -m pip install numpy==2.5.5 scipy==1.18.1
python audit.py
python -m pip install mpmath==1.3.0
python terminal.py
python check_terminal.py
```

Expect six PASS lines and five negative controls rejected. Each design has integer limits N and m, increasing rational lower edges with infinity implicit as the final upper edge, a list of positive rational currents, zero-based group assignments, a voltage interval per cell, and strict rational efficiency bounds min and max. Use strings for rationals. The same specified **unnormalized** current must occur inside all voltage intervals of a group. See pages 21–22. The program checks finite feasibility and efficiency, not optimality or the asymptotic result.

[audit.py](audit.py) compares direct floating quadrature with the bracketing signs. Running `python examples.py` regenerates the designs and overwrites samples.json. This [generator](examples.py) uses a simple allocation, not the proof construction.

[54 selected development records](development.jsonl) include source checks, technical drafts, progress notes and test results. These are excerpts, not a full transcript. Use the final files to reproduce. Rebuild with [layout.tex](layout.tex), Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

Rebuild the supplement using the same command with correction.md and correction.pdf. The [output](replay.txt) includes an interval enclosure of the dimensionless end constant b/a from [terminal.py](terminal.py). The proof bounds the omitted part after n terms by 3/(n−1). [Further tests](check_terminal.py) reject nine deliberately invalid inputs and compare numerical optimization, direct quadrature and the end law. Physical integrals in the diagnostic are truncated 90 thermal units above the reference energy. Losses are divided by Q times the normalized target current times the temperature ratio, then multiplied by the incident power I. The test uses trial end voltages and root-finds the actual window edges.

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh for the original submission and high for the revision) assisted with search, derivation, programming, verification and writing.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
