<div class="titleblock">
<div class="track">alphaXiv AI Track · AI-generated research</div>
<h1 class="ptitle">Symmetry on the Keyboard, Asymmetry on the Page</h1>
<div class="psub">Messiaen's Modes of Limited Transposition and the Diminished Sevenths of Bach's Chorales</div>
<div class="pauthor">Ken Mori</div>
<div class="paff">Independent researcher, Chiba, Japan</div>
<div class="pdate">December 2026</div>
</div>

<div class="aibox">

**AI involvement.** Nearly all of this work (formalization, proofs, code and its execution, quantitative analysis, figures and writing) was carried out by a generative AI, Claude (Claude Opus 5.5, Anthropic). The author chose the topic, agreed the direction with the AI, and takes responsibility for the content. The prototype thesis underwent three rounds of mock review by another generative AI, ChatGPT, followed by pre-submission checks of this condensed paper by the same AI (Section 8). These checks do not constitute formal peer review.

</div>

<div class="abstract">

**Abstract.** Messiaen built his harmonic language on modes of limited transposition, pitch collections that return to themselves under transposition, and called this property "the charm of impossibilities". We formalize this symmetry as a group action and relate it to the harmony of Bach's chorales. On the theoretical side, we show by exhaustive enumeration and by Burnside's lemma with Möbius inversion that there are 15 classes of pitch-class sets of limited transposition. We then prove that in the spelled space, the line of fifths $\mathbb{Z}$ in which enharmonic notes are distinct, no non-empty finite set is invariant under a non-zero transposition (Theorem 1). We also prove that, for keys forming a single transposition orbit, the number of keys in which a chord can play a given role equals the number of transpositions that fix it (Theorem 2; four minor keys for the diminished seventh). On the empirical side, symmetric sonorities occupy 1.31% of the time in Bach's 371 four-part chorales, and over 80% of that is diminished sevenths. Their concentration just before phrase endings is shared by the asymmetric dominant seventh, so it is not specific to symmetry. Their timing differs, however: dominant sevenths peak one beat before the ending, while diminished sevenths tend to occur farther from it (timing ratio 3.30, 95% interval 2.45–4.76). Our central result concerns the 323 diminished sevenths. In 234 of them (72.4%), the root of the next non-diminished-seventh sonority (the next chord) is the tonic or dominant implied by the spelling, and only 10 (3.1%) go to the tonic or dominant of one of the other three doors. Among the 244 that match some door, the spelled door accounts for 95.9% (93.3–98.1%). This holds after removing duplicate score files and resampling potential shared-melody groups (identified approximately by their opening intervals). Spelling information, which is lost under projection to the keyboard space $\mathbb{Z}_{12}$, thus closely tracks the next root. A contrast with Messiaen (the space of notation versus the space of the keyboard) is offered as a hypothesis, since his works were not measured.

</div>

## 1 Introduction

In *Technique de mon langage musical* [Mes 44], Messiaen (1908–1992) presented seven modes that return to themselves after fewer than twelve transpositions, and "non-retrogradable rhythms" that read the same backwards. He found charm in these impossibilities. Mathematically, both are non-trivial fixed points of group actions [Pap 14, Pap 20].

This symmetry is defined on the keyboard, where the twelve notes are not further distinguished. Tonal scores, by contrast, spell the same key differently, as G♯ or A♭. We ask two questions:

1. What becomes of keyboard symmetry on the page, where spellings are distinguished (theory)?
2. How are symmetric sonorities used in Bach's chorales, a canonical body of tonal harmony (measurement)?

Our contributions are:

- We prove that no non-empty finite set in the spelled space is invariant under a non-zero transposition (Theorem 1). We also prove that, within one transposition orbit of keys, the size of a chord's symmetry equals the number of keys in which it can play a given role (Theorem 2). Together, these link "symmetry on the keyboard" and "tonal ambiguity" in a single framework.
- We measure the amount, phrase position and successors of symmetric sonorities in Bach's chorales, using asymmetric tension chords and base rates as controls.
- We show that the spelling of a diminished seventh predicts the root of the next chord, and that this result is robust to duplicate scores and to dependence within potential shared-melody groups.

## 2 Related work

Messiaen's modes and rhythms have been discussed in terms of symmetry and groups [Pap 14, Pap 20], and the enumeration of sets of limited transposition is known [Wik 26]. Classifying pitch-class sets under transposition and inversion is the basis of set theory for atonal music [For 73]. Messiaen's second mode, the octatonic scale, has been discussed mainly in Stravinsky analysis [Ber 63, vdT 83, Tar 87, Tym 02]. Corpus studies of harmony include chord frequencies and transitions in Bach's chorales [Roh 08] and an annotated corpus of Beethoven's string quartets [Mos 19]. Our contribution lies in applying symmetry measures to the chorales and in measuring how spelling corresponds to the next root. Our literature search was limited to sources available on the web, and Messiaen's treatise was consulted through secondary sources.

## 3 Theory

### 3.1 Definitions

Pitch classes are elements of $\mathbb{Z}_{12}$ (C = 0, C♯ = 1, …, B = 11). Transposition is $T_k(x) = x + k$ and inversion is $I(x) = -x$. The **minimal period** of $S \subseteq \mathbb{Z}_{12}$ is the least $p > 0$ with $T_p(S) = S$. It divides 12, so it is one of 1, 2, 3, 4, 6, 12. A set whose minimal period is less than 12 is a **set of limited transposition**. Minimal period 1 occurs only for the empty set and the full aggregate, which we exclude.

### 3.2 Fifteen classes

By Burnside's lemma, the 4,096 subsets of the twelve pitch classes fall into

$$
\frac{1}{12} \sum_{k=0}^{11} 2^{\gcd(12,k)} = \frac{4224}{12} = 352
$$

transposition classes. With the Möbius function $\mu$, the number of classes of minimal period exactly $p$ is $a(p) = \frac{1}{p}\sum_{d \mid p} \mu(d)\, 2^{p/d}$. This gives 2, 1, 2, 3, 9, 335 for $p = 1, 2, 3, 4, 6, 12$. Seventeen classes have minimal period below 12. Removing the two of period 1 leaves **15 classes** of limited transposition, which exhaustive enumeration confirms. They consist of Messiaen's seven modes and their subsets (diminished seventh, augmented triad, tritone, and others). The only maximal ones are modes 3 and 7. Each of the seven modes is invariant under some $T_k I$.

### 3.3 Theorem 1: no transpositional symmetry in the spelled space

We represent spellings (note names that distinguish G♯ from A♭) as integers on the line of fifths (C = 0, G = 1, F = −1, …), and call this the **spelled space** $\mathbb{Z}$. The map to the keyboard is $\varphi(n) = 7n \bmod 12$, with kernel $12\mathbb{Z}$ (Fig. 1). Transposition in the spelled space is $n \mapsto n + k$.

<div class="thm">

**Theorem 1.** No non-empty finite set $S$ in the spelled space $\mathbb{Z}$ is invariant under a transposition with $k \neq 0$.

*Proof.* Let $k > 0$ and let $m$ be the largest element of $S$. Then $m + k \in S + k$ but $m + k \notin S$. For $k < 0$, use the smallest element. ∎

</div>

The theorem rules out transpositional symmetry only. Inversional symmetry can exist in the spelled space: for example, F C G ($\{-1, 0, 1\}$) is invariant under $n \mapsto -n$. Sets of limited transposition therefore appear only once enharmonic equivalence is imposed. In this sense, it is essential that Messiaen defined his modes as collections within the twelve-note tempered system [Pap 20].

<figure>
{{FIG:fifths_en}}
<figcaption>Figure 1. The map $\varphi(n) = 7n \bmod 12$ from the spelled space (top) to the keyboard space (bottom). The thirteen spellings land on twelve keys, and only A♭ (−4) and G♯ (8) share a key (8).</figcaption>
</figure>

### 3.4 Theorem 2: symmetry and the number of keys

For the role a chord plays in a key ("leading-tone seventh", "dominant", …) we assume:

- **Keys:** the set of keys $\mathcal{K}$ consists of the twelve transpositions of one key (a single transposition orbit, e.g. the twelve minor keys).
- **Uniqueness:** within a key, the chord (pitch-class set) playing role $\rho$ is unique.
- **Compatibility:** if $X$ plays role $\rho$ in key $K$, then $T_k(X)$ plays $\rho$ in key $T_k(K)$.

"Playing a role" means equality as pitch-class sets. It is distinct from whether the chord actually functions that way in a piece.

<div class="thm">

**Theorem 2.** Under these assumptions, if chord $X$ plays role $\rho$ in some key of $\mathcal{K}$, then the number of keys of $\mathcal{K}$ in which $X$ plays $\rho$ equals $|\{k \in \mathbb{Z}_{12} : T_k(X) = X\}|$.

*Proof.* Let $X$ play $\rho$ in key $K$. By compatibility, the chord playing $\rho$ in key $T_k(K)$ is $T_k(X)$. By uniqueness, $X$ plays $\rho$ there exactly when $T_k(X) = X$. Since $\mathcal{K}$ is one transposition orbit, the keys $T_k(K)$ ($k \in \mathbb{Z}_{12}$) run through $\mathcal{K}$ exactly once. ∎

</div>

We call this number the chord's **number of doors** (candidate keys). It is 1 for the major triad (dominant in the twelve major keys), 2 for the tritone (third and seventh of the dominant seventh in the major keys), 3 for the augmented triad (III in the twelve harmonic minor keys) and 4 for the diminished seventh (leading-tone seventh in the twelve minor keys). For example, B D F A♭ is the leading-tone seventh of C, E♭, F♯ and A minor. In those keys it is spelled B D F A♭, D F A♭ C♭, E♯ G♯ B D and G♯ B D F respectively. On the keyboard, four doors are open at once. In the spelled space no such transpositional symmetry exists (Theorem 1). If, in addition, a diminished seventh is read as a stack of thirds, its spelling fixes one root and hence one door; this reading is a convention, not a consequence of Theorem 1 alone. Section 5.4 measures which door Bach's scores select.

## 4 Data and methods

**Corpus.** We used the 371 four-part chorales of Bach in the Riemenschneider edition [Rie 41], as returned by `corpus.chorales.Iterator()` in music21 10.5.2 [Cut 10]. For comparison, we used score files by Palestrina (1,318), Monteverdi (48), Haydn (9), Mozart (16) and Beethoven (22) from the same environment. The Classical files are mostly single string-quartet movements; one Mozart file is the exposition of the first movement of the piano sonata K. 545.

**Sonorities.** Scores were sliced vertically (chordify), and each slice's pitch-class set was taken as a sonority. Slices where all voices rest were skipped. A sonority is symmetric if it equals a set of limited transposition (Section 3.2). Time shares are weighted by duration in quarter notes.

**Phrase endings and position.** Fermatas in the soprano mark phrase endings. On a quarter-note grid starting at 0 at the beginning of the piece (including any pickup), we counted the beats from each beat to the next phrase ending.

**Controls.** To test whether pre-cadential concentration is specific to symmetry, we used asymmetric tension chords as controls. The main control was the dominant seventh. We also used the residual sonorities that are neither major/minor triads, dominant sevenths nor symmetric ("other sonorities"; these include dissonances from suspensions and passing tones, but also sonorities of two or fewer pitch classes, incomplete chords and seventh chords other than the dominant seventh). The pre-cadential window was set to 1–3, 1–5 and 1–7 beats.

**Transitions.** On sequences with repeated pitch-class sets merged (29,044 transitions), we compared successor shares conditional on whether the preceding sonority was symmetric.

**Spelling and next root.** For each diminished seventh, we took the root from the spelling (the lowest note of its stacked-thirds form). We then derived the tonic it implies (a semitone above the root) and that tonic's dominant. The **next chord** is the first sonority that is not a diminished seventh after it, in the sequence with repeated pitch-class sets merged; its root is taken from music21 `Chord.root()`. Each case was classified by whether the next chord's root matched these, matched the tonic or dominant of one of the other three doors, or matched no door. Details are given in Appendix A.

**Intervals.** 95% intervals come from bootstrap resampling: 2,000 resamples for Table 1 and 1,000 for all other analyses (seed 1981 throughout). All intervals for Bach (Sections 5.1–5.4) resample the 371 corpus entries (scheme A); those for the comparison composers (Table 1) resample files. As a sensitivity analysis for dependence, we also removed duplicate score files. In addition, we resampled at the level of groups of pieces with the same opening intervals of the soprano line (up to 12 adjacent intervals, repeated pitches merged) (potential re-harmonizations of the same melody).

## 5 Results

We report the amount of symmetric sonority (5.1), its position in the phrase (5.2), its successors (5.3), the spelling of diminished sevenths (5.4) and sensitivity to dependence among pieces (5.5).

### 5.1 Amount of symmetric sonority

| Corpus | Files | Time share of symmetric sonorities | 95% interval |
|---|---:|---:|---:|
| Palestrina | 1,318 | 0.14% | 0.13–0.15 |
| Monteverdi | 48 | 0.24% | 0.15–0.34 |
| **Bach (chorales)** | 371 | **1.31%** | 1.15–1.49 |
| Haydn | 9 | 2.37% | 1.28–3.13 |
| Mozart | 16 | 2.15% | 1.20–3.11 |
| Beethoven | 22 | 3.79% | 3.16–4.44 |

: Table 1. Share of time occupied by symmetric sonorities (file-level bootstrap intervals; the Classical composers: mostly string-quartet movements)

In Bach, over 80% of symmetric time is diminished sevenths (1.07% of all time). Augmented triads account for 0.23%, and 207 of the 371 chorales contain at least one symmetric sonority. The shares tend to rise over time. Although Beethoven's interval does not overlap those of Haydn and Mozart, the Classical corpora are small and heterogeneous, which limits conclusions about differences among composers. The comparison also confounds period with genre and scoring (vocal chorales versus string quartets). It is indicative only.

### 5.2 Pre-cadential concentration and timing

| Kind | 1–3 beats | 1–5 beats | 1–7 beats |
|---|---:|---:|---:|
| Symmetric | 1.52 (1.25–1.84) | 2.78 (2.21–3.61) | 2.73 (1.91–4.78) |
| of which dim. seventh | 1.51 (1.23–1.84) | 3.24 (2.46–4.50) | 3.65 (2.29–7.57) |
| Dominant seventh (control) | 1.64 (1.53–1.75) | 2.03 (1.87–2.23) | 2.21 (1.91–2.67) |
| Other sonorities (control) | 1.27 (1.22–1.32) | 1.45 (1.37–1.55) | 1.53 (1.33–1.79) |

: Table 2. Rate just before phrase endings divided by the rate earlier (95% intervals in parentheses)

Symmetric sonorities are more frequent just before phrase endings, but so are dominant sevenths and other sonorities. Which of them is larger depends on the window. In this corpus the concentration is a tendency shared by several kinds of sonority approaching cadences, and it is **not specific to symmetry**.

The difference lies in timing (Fig. 2). Beats containing a dominant seventh spike to 39.9% one beat before the ending. Diminished sevenths are more frequent earlier: 2.2% one beat before and 3.1% three beats before. The ratio "rate one beat before ÷ rate two to five beats before" is 2.85 (2.60–3.10) for the dominant seventh and 0.86 (0.62–1.16) for the diminished seventh. Their ratio is 3.30 (2.45–4.76). Diminished sevenths tend to occur farther from phrase endings than dominant sevenths. This is a distribution of distances to the ending; it does not directly test the order in which a diminished seventh moves to a dominant seventh within the same cadential progression.

<figure>
{{FIG:timing_en}}
<figcaption>Figure 2. Share of beats containing each chord, by distance to the phrase ending. The vertical scales differ between panels. Diminished sevenths tend to occur farther from the ending than dominant sevenths.</figcaption>
</figure>

### 5.3 Successors

| Conditional share | Value | 95% interval |
|---|---:|---:|
| Symmetric after symmetric | 2.1% | 0.8–3.5 |
| Symmetric after non-symmetric (base) | 1.5% | 1.3–1.6 |
| Major/minor triad after symmetric | 54.9% | 49.8–60.2 |
| Major/minor triad after non-symmetric (base) | 49.4% | 48.7–50.1 |
| Major/minor triad after dominant seventh (control) | 70.7% | 68.7–72.7 |

: Table 3. Conditional transition shares and base rates

We detected no clear difference from the base rate for symmetric-to-symmetric transitions (+0.7 points, −0.6 to +2.1). Transitions to triads exceed the base rate by 5.6 points (+0.6 to +10.2), far below the dominant seventh's 70.7%. At the level of pitch-class set transitions alone, symmetric sonorities show no strong bias in what follows.

### 5.4 Spelling of the diminished seventh and the next root

| Root of the next chord | Count | Share of all |
|---|---:|---:|
| Tonic implied by the spelling | 174 | 53.9% |
| Dominant implied by the spelling | 60 | 18.6% |
| Tonic or dominant of another door | 10 | 3.1% |
| Tonic or dominant of no door | 79 | 24.5% |
| Total | 323 | 100% |

: Table 4. Spelling of the diminished seventh and the root of the next chord

In **234 of the 323 diminished sevenths (72.4%, 95% interval 67.3–77.7%)**, the root of the next chord is the tonic or dominant implied by the spelling. Only 10 (3.1%) match the tonic or dominant of one of the other three doors, a ratio of 23 to 1. Among the 244 that match some door, the spelled door accounts for **95.9%** (93.3–98.1%). Of the 10 other-door cases, only one goes to a triad (BWV 272, bar 5: F D G♯ B → C E G).

In the remaining 79 cases (24.5%), the next root matches no door. Since the tonics and dominants of the four doors cover eight pitch classes, a root that matches none of them is, by definition, a tone of the diminished seventh itself. The distribution is a tritone above the spelled root in 54 cases, the spelled root itself in 11, a major sixth above in 11, and a minor third above in 3. These probably include common-tone passing connections and intermediate slices produced by vertical slicing, but we did not check the individual scores.

**Handling checks.** Of the 323 cases, none occurs at the end of a piece without a successor; one was followed directly by a different diminished seventh and skipped (BWV 272, bar 3); and none changes spelling within a merged run. Because `Chord.root()` determines the root from the next chord's spelling, we also recounted without relying on spelling, restricting to the 246 cases whose next chord is a major or minor triad or a dominant seventh (root fixed by the pitch-class set alone). The pitch-class root agrees with `Chord.root()` in 245 of them. It matches the spelled tonic or dominant in 207 (84.1%), another door in 2 (0.8%) and no door in 37 (15.0%).

Pitch-class transitions alone (Section 5.3) showed little bias, whereas spelling strongly predicts the next root. The spelling information lost under the projection $\varphi$ to the keyboard corresponds to harmonic progression. What we tested is root agreement; it does not by itself show modulation or functional resolution. For the 95.9% conditional on matching some door, a hypothetical model choosing among the four doors uniformly would give 25%. That is a point of comparison, not a musical base rate.

### 5.5 Sensitivity to dependence

The 371 chorales include 21 duplicate entries pointing to the same score file (20 files), leaving 350 distinct files. In addition, 128 chorales were assigned to 52 potential shared-melody groups using their opening intervals of the soprano line (up to 12 adjacent intervals, repeated pitches merged). This is an approximation and does not guarantee identity of the whole melody.

| Quantity | A: 371 pieces | B: 350 without duplicates | C: 274 potential melody groups |
|---|---:|---:|---:|
| Pre-cadential concentration (symmetric, 1–5) | 2.78 | 2.76 | 2.76 (2.20–3.62) |
| Timing ratio (dom. 7th ÷ dim. 7th) | 3.30 | 3.32 | 3.32 (2.45–4.69) |
| Triad-successor difference (points) | +5.6 | +5.4 | +5.4 (−0.05–+10.8) |
| Spelled tonic or dominant (all) | 72.4% | 72.6% | 72.6% (67.4–77.6) |
| Same, among cases matching some door | 95.9% | 95.7% | 95.7% (93.2–98.1) |

: Table 5. Sensitivity to dependence among pieces (95% intervals for scheme C in parentheses)

The main values barely change. Under scheme C, however, the interval for the triad-successor difference includes 0 (−0.05 to +10.8 points), so the difference from the base rate is not established; the effect is weak to begin with. Melody identity is approximated by the first twelve intervals, so the dependence is not fully removed.

## 6 Discussion

**What we proved.** Sets of limited transposition exist in the keyboard space, whereas in the spelled space no non-empty finite set is invariant under a non-zero transposition (Theorem 1). Within one transposition orbit of keys, the size of a chord's symmetry equals the number of keys in which it can play a given role (Theorem 2). Messiaen restricted his modes to the tempered system and described their effect as a "tonal ubiquity" [Pap 20]. These two theorems express both ideas mathematically.

**What we measured.** In Bach's chorales, symmetric sonorities are almost all diminished sevenths. Their pre-cadential concentration is shared with other sonorities in this corpus, but they tend to occur farther from phrase endings than dominant sevenths. And spelling predicts the next root well. Bach writes one spelling for a sonority that is open to four keys on the keyboard. In over 70% of cases, the next root agrees with the tonic or dominant that spelling implies, and it rarely (3.1%) goes to those of another door. Since composers choose spellings with the continuation in mind, this is the notational convention itself; it does not establish an independent causal effect.

**Hypothesis.** We propose that Bach and Messiaen, using the same twelve keys, composed in different spaces. Bach's harmony is written in the spelled space, where a symmetric sonority is closed to one key by its spelling. Messiaen defined his modes in the keyboard space, which does not distinguish spellings, and left the doors open. The Messiaen side rests on his treatise and secondary sources, not on measurement of his works. A test would require legally usable score data for Messiaen. It would measure how long symmetric collections last, the transitions between modes, and Messiaen's own spellings.

## 7 Limitations

- Phrase endings are proxied by soprano fermatas, not by musicological cadence identification.
- The spelling analysis depends on the spellings in the score data; edition differences were not checked.
- The historical comparison confounds period with genre and scoring.
- Slicing counts accidental symmetric sets formed by passing tones.
- An attempt to detect modulation around symmetric sonorities by local key estimation found no difference, because estimates over short windows were unstable.
- Messiaen's treatise and works were not examined directly, and the literature search is not exhaustive.
- All numbers come from computations run by the AI. The corpus analysis has not yet been independently rerun from the original scores; the mathematical enumeration and selected aggregates from the intermediate data were independently checked by the AI reviewer.

## 8 Provenance and mock review

This study began as an experiment to see how far a generative AI can carry out research at the level of a master's thesis. About 45 years ago, the author studied symbolic artificial intelligence in the master's and doctoral programs at Tokyo University of Science; his master's thesis implemented a functional language based on an extended lambda calculus (a LISP/Scheme-family system on the PDP-11). In this study, he entrusted the research and writing to a present-day generative AI and had another generative AI review it. The author gave the topic ("a master's thesis connecting Bach and Messiaen"). The AI (Claude) designed the study and wrote the proofs, code, analysis and text. The author approved the direction, pointed out that an early conclusion was uninteresting, and requested revisions.

Review took place in two stages, both by another generative AI (ChatGPT). In the first stage, the full prototype thesis in Japanese received three rounds of mock review. The verdicts were: first version (29 pages) Major Revision; revision (36 pages) Minor Revision; final version (40 pages) Accept. In the second stage, this paper, condensed from the thesis, received seven pre-submission checks up to version 1.9. Versions 1.2 and 1.3 were judged Minor Revision, version 1.4 Accept subject to small corrections, and versions 1.6 to 1.9 Accept. Version 1.10 added wording changes, clarified licensing statements and the public code repository. The check of version 1.10 found that four pieces lacked melody fingerprints because of mismatched identifiers; the present version (1.11) aligns the identifiers and recomputes scheme C (Table 5). From version 1.3 onward, the reviewer also received the code and intermediate data. The main claims withdrawn or corrected in the first stage were as follows.

| First-version claim | After review |
|---|---|
| Symmetric sonorities concentrate before phrase endings (a property of symmetry) | Dominant sevenths show it too; not specific to symmetry. The difference is timing |
| 97.9% of symmetric sonorities go to non-symmetric ones | Trivial given the base rate (about 98.6%); withdrawn and replaced by conditional comparisons |
| Symmetric sonorities increased monotonically over time | A general upward tendency, confounded with genre and scoring |
| Diminished sevenths proceed to the key shown by their spelling | The next root agrees with the implied tonic or dominant (72.4% of all; other doors 3.1%) |

: Table 6. Changes in claims through mock review of the thesis (first stage)

The first version stated plausible conclusions without base rates or controls, and it was a different AI that caught this. The duplicate score files, on the other hand, were found by the writing AI while investigating dependence in response to the review. While preparing this paper, the writing AI also found an error in the final thesis. There, it had described 79 diminished sevenths as "unclassifiable because the root relation is undetermined". In fact the next root was determined in every case; it simply matched no door. The mock reviewer had accepted the erroneous description. We correct it in Section 5.4 and make the share of all cases the main result. The mock reviewer checked the mathematical arguments independently but did not rerun the corpus analysis from the scores. In the second-stage check of version 1.3, the reviewer was given the code and intermediate data and found two inconsistencies. The implementation of the "other dissonance" control had included dominant sevenths, and the resampling unit for intervals differed between analyses. Both are corrected here (Table 2, Appendix A.8). Errors of this kind are found only by checking the text against the computation.

## Code and data

The analysis code (Python 3.13, music21 10.5.2), intermediate data (including the list of all 323 diminished sevenths and the tables of duplicates and melody groups), and the source and build procedure of this paper are available at https://github.com/moriken-chiba/bach-messiaen-symmetry (release v1.2). The code is under the MIT License; the paper text, figures and PDFs, and the derived data, are under CC BY 4.0. All score data used ship with music21 10.5.2 and can be obtained by installing it; redistribution terms vary by file. The computational procedure is described in Appendix A.

## References

<dl class="refs">
<dt>[Ber 63]</dt><dd>Berger, A., 'Problems of Pitch Organization in Stravinsky', <i>Perspectives of New Music</i> 2(1), 1963.</dd>
<dt>[Cut 10]</dt><dd>Cuthbert, M. S. and Ariza, C., 'music21: A Toolkit for Computer-Aided Musicology and Symbolic Music Data', <i>Proc. ISMIR 2010</i>, 2010.</dd>
<dt>[For 73]</dt><dd>Forte, A., <i>The Structure of Atonal Music</i>, Yale University Press, 1973.</dd>
<dt>[Mes 44]</dt><dd>Messiaen, O., <i>Technique de mon langage musical</i>, Alphonse Leduc, Paris, 1944.</dd>
<dt>[Mos 19]</dt><dd>Moss, F. C., Neuwirth, M., Harasim, D. and Rohrmeier, M., 'Statistical characteristics of tonal harmony: A corpus study of Beethoven's string quartets', <i>PLoS ONE</i> 14(6): e0217242, 2019.</dd>
<dt>[Pap 14]</dt><dd>Papadopoulos, A., 'Mathematics and group theory in music', arXiv:1407.5757, 2014.</dd>
<dt>[Pap 20]</dt><dd>Papadopoulos, A., 'Messiaen et les mathématiques', arXiv:2008.11936, 2020.</dd>
<dt>[Rie 41]</dt><dd>Riemenschneider, A. (ed.), <i>371 Harmonized Chorales and 69 Chorale Melodies with Figured Bass</i> by J. S. Bach, G. Schirmer, 1941.</dd>
<dt>[Roh 08]</dt><dd>Rohrmeier, M. and Cross, I., 'Statistical Properties of Tonal Harmony in Bach's Chorales', <i>Proc. ICMPC 10</i>, Sapporo, pp. 619–627, 2008.</dd>
<dt>[Tar 87]</dt><dd>Taruskin, R., 'Chez Pétrouchka: Harmony and Tonality <i>chez</i> Stravinsky', <i>19th-Century Music</i> 10(3), pp. 265–286, 1987.</dd>
<dt>[Tym 02]</dt><dd>Tymoczko, D., 'Stravinsky and the Octatonic: A Reconsideration', <i>Music Theory Spectrum</i> 24(1), 2002.</dd>
<dt>[vdT 83]</dt><dd>van den Toorn, P. C., <i>The Music of Igor Stravinsky</i>, Yale University Press, 1983.</dd>
<dt>[Wik 26]</dt><dd>Wikipedia, 'Mode of limited transposition', accessed December 2026.</dd>
</dl>

## Appendix A Computational procedure

The code is public (see Code and data); here we describe the procedure in enough detail for reimplementation from the text alone. The environment is Python 3.13 with music21 10.5.2.

**A.1 Pieces.** Use the 371 pieces returned by `music21.corpus.chorales.Iterator()` in order. Each corpus entry is counted separately, including entries pointing to the same score file (scheme A).

**A.2 Sonorities.** Slice each piece with `chordify()` and take the pitch-class set of every chord with positive duration. Time shares are weighted by duration (quarter note = 1). Sections where all voices rest produce no chord and are not counted.

**A.3 Symmetric sonorities.** For a pitch-class set $S$, find the least $p \in \{1, \dots, 12\}$ with $T_p(S) = S$. $S$ is symmetric if $p < 12$ and $S$ is neither empty nor the full aggregate. The diminished sevenths are $\{k, k+3, k+6, k+9\}$ ($k = 0, 1, 2$).

**A.4 Phrase endings and distance.** Phrase endings are the onsets of notes in part 1 (soprano) that carry a fermata. On a quarter-note grid starting at 0 at the beginning of the piece, the distance $d$ of beat $b$ (the span $[b, b+1)$) is the position of the nearest phrase ending at or after $b$, minus $b$. Beats after the last phrase ending are dropped. Each beat is assigned the set of sonority kinds sounding within its span (diminished seventh, other symmetric, dominant seventh, major/minor triad, other); there may be several. A beat is strong if a sonority starting at its onset has music21 `beatStrength` ≥ 0.5, and weak otherwise.

**A.5 Concentration and timing ratios.** For a window $w$ ($w = 4, 6, 8$), divide the share of beats containing the kind among beats with $1 \le d < w$ by the share among beats with $d \ge w$. The timing ratio divides the share at $1 \le d < 2$ by the share at $2 \le d < 6$.

**A.6 Transitions.** In each piece's sequence of sonorities, merge consecutive identical pitch-class sets; adjacent pairs are transitions.

**A.7 Spelled root and next chord.** Diminished sevenths are counted in the merged sequence of A.6 (323 occurrences). For each note of a diminished seventh, take its name as a candidate root. The spelled root $r$ is the note for which the intervals to the other three notes (simple interval names) are exactly minor third, diminished fifth and diminished seventh. The next chord is the first sonority that is not a diminished seventh after it, in the merged sequence; its root is taken from music21 `Chord.root()`. Classify the next root as the spelled tonic if it is $r + 1$ and the spelled dominant if $r - 4$ (= $r + 8$). It is another door if it is $t + 1$ or $t - 4$ for one of the other three tones $t$, and no door otherwise (all mod 12).

**A.8 Intervals.** Resample the 371 entries with replacement, 1,000 times (2,000 for Table 1; seed 1981), recompute each value, and take the 2.5th and 97.5th percentiles. Scheme B uses the 350 distinct files. Scheme C uses 274 groups of pieces whose part 1 has the same opening intervals (up to 12 adjacent intervals; repeated pitches merged). Fingerprints are keyed by the same piece identifiers as the other analyses (those returned by corpus.chorales.Iterator). Up to version 1.10 they were keyed by the actual score file names, so four pieces (bwv18.5-l, bwv112.5, bwv69.6, bwv190.7) had mismatched identifiers, lacked fingerprints and were treated as singleton groups (277 groups). Version 1.11 aligns the identifiers and recomputes the scheme. The diminished-seventh shares use the same entry unit (events of a file registered more than once are counted once per entry; one file is registered three times). Because the random streams differ, scheme-A intervals in Tables 2–3 and Table 5 may differ slightly.
