# バッハとメシアンの対称性 — 分析プログラム  版 1.9

論文「Symmetry on the Keyboard, Asymmetry on the Page」(alphaXiv 投稿版 v1.11) と、その元の試作修士論文の計算一式です。

## 実行環境

- Python 3.13 (3.13.18 で確認)
- music21 10.5.2 (版を固定。楽譜データも music21 に同梱のものだけを使う)

    pip install -r requirements.txt

楽譜データは music21 を入れれば取得できます。このフォルダーには楽譜そのものは入っていません (再配布の条件はファイルごとに異なるため)。

## 手順

    python3 theory.py                          # 第 3 章: 移調の限られた集合の全数列挙 → theory.json
    for c in bach monteverdi haydn mozart beethoven palestrina; do
        python3 corpus_an.py $c data/$c.json   # 第 5 章: コーパスの分析 (パレストリーナは数分)
    done
    python3 stats.py                           # 割合・区間・内訳 → stats.json
    python3 bach_pos.py                        # 句の中での位置 → data/bach_pos.json
    python3 resolve.py                         # 次に来る響き → data/bach_resolve.json
    python3 doors.py                           # 減七の和音の綴りと進み先 (5.6) → data/doors.json
    python3 keydoor.py                         # 調の推定による検証 (6.6、不成立) → data/keydoor.json
    python3 review_an.py                       # 拍ごとの響きの種類と遷移 (査読対応) → data/review.json
    python3 review_stats.py                    # 対照・感度・基準率・扉の区間 (5.2、5.3、5.6) → review_stats.json
    python3 melody.py                          # ソプラノ旋律の指紋 (同じ旋律の別の和声付けの判定) → data/melody.json
    python3 dep_sens.py                        # 曲の重複・同じ旋律の依存性の感度分析と時機の区間 (5.2、5.7) → dep_stats.json
    python3 next_check.py                      # 「次の和音」の扱いの点検と、音高類だけで決めた根音での数え直し → data/next_check.json
    python3 charts.py                          # 図 → charts.json
    python3 fig_fifths.py                      # 図 3.3 (綴りの空間から鍵盤の空間への写像) を charts.json に追加

上から順に実行します。ブートストラップは stats.py (表 1) が 2,000 回、それ以外が 1,000 回で、乱数の種はいずれも 1981 に固定しています。371 の登録は、同じファイルを指すものも登録ごとに別に数えます (20 ファイルに余分の登録が 21 件。bwv36.4-2 は 3 回登録)。data/ と *.json には論文で使った結果をそのまま入れてあります。

## 論文 (alphaXiv 投稿版) との対応

| 論文 | 値 | 出力 |
|---|---|---|
| 3.2 | 15 類、352 類 | theory.json |
| 表 1 | 対称な響きの時間の割合と区間 | stats.json |
| 表 2、5.2 の拍の強さ | 句末への集中の比と区間 (区間名 _1-4 / _1-6 / _1-8 は 1〜3 / 1〜5 / 1〜7 拍前) | review_stats.json の sens |
| 図 2 | 句末までの距離ごとの割合 | review_stats.json の profile |
| 5.2 の時機の比、表 5、5.4 の区間 | 方式 A / B / C の値と区間 | dep_stats.json |
| 表 3 | 遷移の条件付きの割合 | review_stats.json の trans |
| 表 4 | 減七の和音 323 回の分類 | data/doors.json (1 行が 1 回。曲・小節・綴りの根音・次の根音・分類) |
| 5.4 の扱いの確認 | 曲末・飛ばした減七・綴りの変化、音高類による根音 | data/next_check.json |
| 5.5 | 重複と旋律の候補群 | data/melody.json (曲ごとの旋律の指紋) |

主な区間は 371 の登録を単位とする方式 A です (dep_sens.py、review_stats.py)。review_stats.json の doors は、減七の和音を含むファイル (176) を単位とした旧版の区間で、論文では使っていません。

## 変更履歴

- 1.9 (2026-12-12): melody.py の指紋のキーを、他の分析と同じ corpus.chorales.Iterator の識別子に直した。楽譜ファイルの実名をキーにしていたため 4 曲 (bwv18.5-l、bwv112.5、bwv69.6、bwv190.7) に指紋が付かず、単独の群になっていた。data/melody.json と dep_stats.json を作り直し、方式 C は 277 群から 274 群 (2 曲以上の群 52、128 曲) になった。方式 A・B の値は変わらない。リポジトリのリリース v1.2。
- 1.8 (2026-12-12): melody.py の説明文を実装どおり「冒頭の最大 12 個の隣接音程」に直した (処理と結果の変更はない)。リポジトリのリリース v1.1。
- 1.7 (2026-12-12): GitHub 公開版 (リポジトリのリリース v1.0)。data/ の比較用コーパスの楽譜の場所を、実行環境の絶対パスから music21/corpus/ で始まる相対表記に直した。プログラムと数値の変更はない。
- 1.6 (2026-12-12): README の記述を直した (ブートストラップの回数は stats.py が 2,000 回、他は 1,000 回。重複登録は登録ごとに数え、3 回登録のファイルがある)。プログラムと結果の変更はない。
- 1.5 (2026-12-12): 投稿前査読の指摘で、review_stats.py の対照「diss4」が属七の和音を含んでいた誤りを直し、「その他の響き」(三和音・属七・対称な響きのいずれでもない響き) に改めて区間を計算し直した (1〜3 / 1〜5 / 1〜7 拍前で 1.27 / 1.45 / 1.53)。README の版の表示を直し、requirements.txt、実行環境、論文との対応表を加えた。
- 1.4 (2026-12-12): alphaXiv 投稿版 v1.3 のため next_check.py を追加 (曲末・連続する減七・綴りの変化の件数、次の和音が三和音・属七のときの音高類による根音での数え直し)。
- 1.3 (2026-12-11): 再査読への対応として melody.py、dep_sens.py、fig_fifths.py を追加。リーメンシュナイダー版 371 曲に同じファイルを指す番号の重複が 21 件 (20 ファイル) あることを確認し、重複を除いた方式 (350 曲) と、同じ旋律を 1 群とする方式 (277 群) で区間を求め直した。
- 1.2 (2026-12-11): 模擬査読への対応として review_an.py と review_stats.py を追加 (属七の和音などの対照、区間の感度、拍の強さ、遷移の基準率、減七の扉の曲単位の区間)。review_stats.py の区間名 _1-4 / _1-6 / _1-8 は、それぞれ句の終わりの 1〜3 / 1〜5 / 1〜7 拍前を表す。
- 1.1 (2026-12-11): 減七の和音の綴りと進み先の分析 (doors.py) と、調の推定による検証 (keydoor.py) を追加。
- 1.0 (2026-12-11): 最初の版。
