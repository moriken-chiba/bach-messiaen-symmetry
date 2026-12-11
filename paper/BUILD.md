# 論文 PDF の作り方 (alphaXiv 投稿版)

## 必要なもの

- Python 3.13、playwright 1.63 (`pip install playwright` のあと `playwright install chromium`)
- pandoc 3.1.3
- Node.js のパッケージ (このフォルダーで `npm install pagedjs@0.4.3 @fontsource/source-serif-4@5.3.2 @fontsource/inter@5.3.1 @fontsource/jetbrains-mono@5.3.1`)
- フォント: Noto Serif CJK JP、Noto Sans CJK JP (OS に入れる)。♯ ♭ の記号は fonts/ の TeX Gyre Pagella を使う。TeX Gyre Pagella は GUST Font License (LaTeX Project Public License 1.3c 以降による) で配布されており、改変せずに同梱している。許諾文 (GUST-FONT-LICENSE.txt)、MANIFEST、README を fonts/ に同梱した

## 手順

    python3 figs.py                                   # 図 → figs.json
    python3 build_paper.py paper_en.md paper_en.html en "Mori · Symmetry on the Keyboard, Asymmetry on the Page"
    python3 render.py paper_en.html paper_en.pdf
    python3 build_paper.py paper_ja.md paper_ja.html ja "森 健 · 鍵盤の上の対称性、譜面の上の非対称性"
    python3 render.py paper_ja.html paper_ja.pdf

node_modules を別の場所に置くときは環境変数 NODE_MODULES、Chrome を指定するときは CHROME で場所を渡します。
