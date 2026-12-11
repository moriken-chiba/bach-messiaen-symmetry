# Symmetry on the Keyboard, Asymmetry on the Page

Code, intermediate data and paper source for

> Ken Mori, *Symmetry on the Keyboard, Asymmetry on the Page: Messiaen's Modes of Limited Transposition and the Diminished Sevenths of Bach's Chorales*, alphaXiv AI Track, December 2026.

The study was carried out and written almost entirely by a generative AI (Claude, Anthropic), reviewed by another generative AI (ChatGPT), and is published under the author's responsibility. See Section 8 of the paper for the full provenance.

日本語の説明は [README.ja.md](README.ja.md) にあります。

## Contents

| Folder | What it holds |
|---|---|
| `analysis/` | Python programs, results (`*.json`) and intermediate data (`data/`) behind every number in the paper. See `analysis/README.md` for the run order and the table mapping each table of the paper to its output file. |
| `paper/` | Markdown sources of the English and Japanese versions, figure generator, build scripts (`BUILD.md`), and the final PDFs in `paper/pdf/`. |

## Reproducing the analysis

    cd analysis
    pip install -r requirements.txt      # music21 == 10.5.2, Python 3.13
    python3 theory.py                    # 15 classes / 352 classes
    # then follow analysis/README.md in order

The score data are those shipped with music21 10.5.2 and are not included here. Bootstrap seeds are fixed (1981). The files in `analysis/data/` are the exact outputs used in the paper, so tables can be checked without re-running the corpus analysis.

## Licenses

- Code: all Python files (`analysis/*.py` and `paper/*.py`): MIT License — see [LICENSE](LICENSE).
- Paper text, figures and PDFs: `paper/paper_en.md`, `paper/paper_ja.md`, `paper/figs.json`, `paper/pdf/`: CC BY 4.0 — see [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md). The Python files and `paper/fonts/` in `paper/` are not covered by CC BY 4.0; `paper/paper.css` and `paper/BUILD.md` are under the MIT License as part of the build tooling.
- Derived data (`analysis/*.json`, `analysis/data/`): CC BY 4.0. They contain statistics and identifiers derived from the music21 corpus, not the scores themselves.
- `paper/fonts/texgyrepagella-regular.otf`: TeX Gyre Pagella, GUST Font License (`paper/fonts/GUST-FONT-LICENSE.txt`), redistributed unmodified.

## Citation

See [CITATION.cff](CITATION.cff).
