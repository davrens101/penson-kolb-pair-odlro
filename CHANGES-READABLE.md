# Readable revision summary (`penson-kolb-pair-odlro`)

## What moved where
- Added an opening unnumbered **Overview** section (`paper/main.tex`) summarizing the two certified regimes ($t = 0$ and $\pi$-flux $\kappa \neq 0$), the corrected Gaussian domination bound, the three obstructions at $0$-flux real hopping, and the scope/limitations in plain language.
- Added **Table 1** (`tab:results-glance`, *Results at a glance*) in the Overview section; the original floor and exact-diagonalization tables (`tab:t0-floors`, `tab:piflux-floors`, `tab:koma-counter`) are now Tables 2--4.
- Added **Figure 1** (`paper/figures/pkh_mechanism.pdf`) and **Figure 2** (`paper/figures/pkh_results.pdf`) in the Overview section.
- Replaced all eleven `\begin{proof}...\end{proof}` environments in Sections 2--7 with concise proof sketches and moved all eleven proofs verbatim into **Appendix A** (`\section{Complete proofs}\label{app:proofs}`) of `paper/main.tex`.
- Updated `.github/workflows/ci.yml` page-count assertion (`24` -> `28`), `README.md`, `BUILD.md`, and `MANIFEST.sha256` (covering all tracked files).

## New figures and data sources
- `paper/figures/pkh_mechanism.pdf` (+ `.png`): Panel A shows the local Fock-space split $\mathcal{F}_x = \mathcal{P}_x \oplus \mathcal{V}_x$ and the $\pi$-flux vs. $0$-flux Majorana reflection-positivity dichotomy; Panel B shows the five-stage single-shot certification pipeline. Source: `paper/main.tex` Sections 2--7; generator `paper/figures/make_figures.py`.
- `paper/figures/pkh_results.pdf` (+ `.png`): Panel A plots all 15 certified temperature ceilings $T_0/g$ across $U/g$ and $|\kappa|/g$ plus the $U \to \infty$ XY limit; Panel B plots the $N=4$ periodic ring exact-diagonalization Duhamel ratios comparing Koma's printed constant against corrected Theorem 4.1. Source: `paper/main.tex` Tables 2--4 (`tab:t0-floors`, `tab:piflux-floors`, `tab:koma-counter`) and `replay/replay.py`; generator `paper/figures/make_figures.py`.

## Build, page counts, and PDF hash
- Build command: `SOURCE_DATE_EPOCH=1795132800 tectonic -X compile --keep-logs main.tex` (in `paper/`; zero `Overfull`, zero `Undefined`, zero `LaTeX Warning`, zero `Package Warning` in `paper/main.log`).
- Page count before: 24 pages.
- Page count after: 28 pages.
- Final PDF (`paper/main.pdf`) SHA-256: `841b3c1a326b623400845190122b5ff9df5e4f864aac17afbfac11c2d3180af2` (385,515 bytes, 28 pages).

## Verbatim check
Command:
```sh
python -c "import subprocess, re, pathlib; old=subprocess.check_output(['git','show','origin/main:paper/main.tex'], text=True); new=pathlib.Path('paper/main.tex').read_text(); pat=re.compile(r'\\\\begin\\{(theorem|lemma|proposition|corollary|definition|remark|proof)\\}.*?\\\\end\\{\\1\\}', re.S); a=[re.sub(r'\\s+',' ',m.group(0)).strip() for m in pat.finditer(old)]; b=[re.sub(r'\\s+',' ',m.group(0)).strip() for m in pat.finditer(new)]; print('old:', len(a), 'new:', len(b), 'set-equal:', set(a)==set(b), 'multiset-equal:', sorted(a)==sorted(b))"
```
Output:
```text
old: 25 new: 25 set-equal: True multiset-equal: True
```
