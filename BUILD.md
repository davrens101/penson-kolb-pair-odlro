# Build notes for the released PDF

The released `paper/main.pdf` is the byte output of one build of `paper/main.tex` with the two DOI
macros filled in:

```sh
cd paper
SOURCE_DATE_EPOCH=1795132800 tectonic -X compile --keep-logs main.tex
```

Tectonic `0.17.0` (Windows x86_64 release, `xtask -X compile`), TeX Live bundle fetched by Tectonic.
The fixed epoch makes the build reproducible, producing SHA-256
`841b3c1a326b623400845190122b5ff9df5e4f864aac17afbfac11c2d3180af2`, 385515 bytes, MD5
`4dcecfbc8e58c7131dd6cbf1b549d984`, 28 pages.

Log statistics of the build (`paper/main.log`, 16984 bytes):

- exit code `0`, `Output written on main.xdv (28 pages, 644804 bytes)`
- `0` overfull boxes
- `4` underfull boxes: badness 10000 at `main.tex` line 91 (Figure 1 caption break), badness 1946
  at `main.tex` line 267, badness 2126 at `main.tex` line 312, and badness 10000 in `main.bbl` lines
  54 to 57
- `0` undefined references or citations, `0` LaTeX or package warnings, `0` missing glyphs
- empty bibliography log apart from the plain BibTeX banner

The built PDF carries four external links, extracted from its link annotations:
`https://doi.org/10.5281/zenodo.24428099`, `https://doi.org/10.5281/zenodo.24428101`,
`https://orcid.org/0000-0001-5839-5197`, and `mailto:davisrens@gmail.com`.

The source `paper/main.tex` (SHA-256
`929bcb46df2ca3c36424a44734a132c13fedbad7fc77e09426723aa05ebf527e`) is the readable revision of
the v1.0.0 source (`aaf3cc86581b91c2294345d57700576e40017257ae1d2b976b95ff894a794dd4`), adding the
Overview section, Table 1, Figures 1--2 (`paper/figures/`), and moving all 11 proofs verbatim to
Appendix A (`CHANGES-READABLE.md`). `paper/refs.bib` is unchanged, SHA-256
`0f5a4df474e1e0189821028a452446b83973aab9f4f1cf15fef938e82e179c30`.
