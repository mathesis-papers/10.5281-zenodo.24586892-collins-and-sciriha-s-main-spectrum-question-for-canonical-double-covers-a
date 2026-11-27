# Collins and Sciriha's main-spectrum question for canonical double covers: A direct proof and a common relabelling

Build the self-contained LaTeX source with Tectonic 0.17.0 (`tectonic note.tex`), or run `pdflatex note.tex` twice. No BibTeX pass is required.

The [Lean source at a fixed revision](https://github.com/the-omega-institute/trureturing/blob/cb5520f13afeec01583f5fb76b97f0e1d0cd7e34/D5/S3/Combinatorics/SpectralGraph/CollinsScirihaMainSpectrum.lean) proves the base–cover equivalence for main eigenvalues (`main_cover_iff`) and invariance of these eigenvalues under isomorphism of the covers (`result`). The note gives written proofs of the projection and weight identities, simultaneous relabelling of the principal main eigenvectors, and recovery of weights from walk moments. `python3 verify.py` compares exact rooted and total walk counts for every labelled simple graph on 0–5 vertices and its cover, for lengths 0–10.

The note is licensed under CC BY 4.0.
