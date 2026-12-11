# 鍵盤の上の対称性、譜面の上の非対称性

論文「鍵盤の上の対称性、譜面の上の非対称性 — メシアンの移調の限られた旋法と、バッハのコラールにおける減七の和音」(森 健、alphaXiv AI Track、2026 年 12 月) の分析プログラム、中間データ、原稿です。

研究と執筆のほぼすべてを生成 AI (Anthropic 社の Claude) が行い、別の生成 AI (ChatGPT) が模擬査読を行いました。内容の責任は著者が負います。経緯は論文の第 8 節にあります。

## 中身

| フォルダー | 内容 |
|---|---|
| `analysis/` | 論文のすべての数値を出した Python のプログラム、結果 (`*.json`)、中間データ (`data/`)。実行の順と、論文の表と出力ファイルの対応表は `analysis/README.md` にあります。 |
| `paper/` | 英語版・日本語版の原稿 (Markdown)、図の作成、組版の手順 (`BUILD.md`)、完成した PDF (`paper/pdf/`)。 |

## 再現

    cd analysis
    pip install -r requirements.txt      # music21 == 10.5.2、Python 3.13
    python3 theory.py                    # 15 類 / 352 類
    # 以降は analysis/README.md の順に実行

楽譜は music21 10.5.2 に同梱のものを使い、ここには含めていません。乱数の種は 1981 に固定しています。`analysis/data/` は論文で使った出力そのものなので、楽譜からの分析をやり直さなくても表の値を確かめられます。

## ライセンス

- プログラム: すべての Python ファイル (`analysis/*.py` と `paper/*.py`): MIT ライセンス ([LICENSE](LICENSE))
- 論文の本文・図・PDF: `paper/paper_en.md`、`paper/paper_ja.md`、`paper/figs.json`、`paper/pdf/`: CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md))。`paper/` の中の Python ファイルと `paper/fonts/` は CC BY 4.0 の対象外。`paper/paper.css` と `paper/BUILD.md` は組版の道具として MIT ライセンス
- 派生データ (`analysis/*.json`、`analysis/data/`): CC BY 4.0。music21 のコーパスから求めた統計と識別子で、楽譜そのものは含まない
- `paper/fonts/texgyrepagella-regular.otf`: TeX Gyre Pagella。GUST Font License (`paper/fonts/GUST-FONT-LICENSE.txt`) により改変せずに同梱
