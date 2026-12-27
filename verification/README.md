# Verification notes · v1.0

[Paper](../papers/two-equations/paper.pdf) · [Source](../papers/two-equations/paper.tex) · [File hashes](../PROVENANCE.json)

## Proof dependencies

- §1 fixes the normalization by the index of the column lattice. For the three-column equality example, the two-row minors have gcd one. The determinant after appending the all-ones test is three, equal to the test value.
- In §2, Lemmas 3 and 4 count indexed occurrences. The cyclic coordinate and the quotient by the total prefix displacement both matter. The comparison uses a common translation for the two prefix lists.
- §3 converts this count into the area estimate of Proposition 5. For Theorem 1 check the change to a column lattice basis, zero columns, and the sign changes for Graver elements.
- In §4, the passage from equations to inequalities accounts for the index of the column lattice of U in its saturation. The number of summands is bounded using the finite quotient. Dropping this step would leave a gap for nonsaturated presentations.

The proof is analytic. No computation, numerical optimization or private data are required. For a comparison with prior coordinate bounds, specialize the test to a unit vector before comparing normalizations.

## Building the PDF

Run these commands from the repository root in a TeX distribution with pdfLaTeX, Latin Modern, AMS packages, mathtools, microtype, geometry, xcolor and hyperref.

```sh
cd papers/two-equations
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
```

References are embedded. Check the last log for unresolved references. The release has 5 pages. Timestamps and TeX versions can change the PDF bytes. The SHA-256 entries under `published_files_sha256` identify the distributed files, excluding the manifest itself. Internal hashes identify source notes from the research archive. They are not build inputs.

## Review status

AI tools assisted with research, literature comparisons, writing and separate internal proof checks. The manuscript has not been externally peer reviewed or formally verified. The literature comparison does not establish priority. Corrections and references are welcome in Issues.
