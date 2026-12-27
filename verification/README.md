# Verification notes · v1.1

## Three equations and the small and large determinant regimes

[Paper](../papers/three-equations/paper.pdf) · [Source](../papers/three-equations/paper.tex) · [Proof supplement](../papers/three-equations/proofs/README.md) · [SHA-256](../PROVENANCE.json)

- Sections 2–3 reduce the finite part to d from 3 through 10. Check the rank-two equality step against S02, the integral lift against B08, and the multiplicity and subset-sum tests before reviewing the recursion.
- [Replay instructions](../papers/three-equations/checks/README.md) distinguish the archive check from a complete rerun. All 185 fresh capacity results matched. The overlap checks share parts of the implementation.
- Section 4 uses S17, especially (7), and S15 twice. The error terms must be controlled relative to both deficits. The proof gives no numerical threshold.

The PDF and supplement together give the argument. Earlier intermediate statements use their own hypotheses. The supplement guide identifies which estimates are used. Internal checks cover selected proof steps and do not certify every lemma.

Build from the repository root with the same packages listed below.

~~~sh
cd papers/three-equations
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
~~~

Expect 8 pages. The release check compares rendered pages after rebuilding from the staged sources. PDF timestamps can differ.

---

## Earlier paper · two equations

[Paper](../papers/two-equations/paper.pdf) · [Source](../papers/two-equations/paper.tex) · [File hashes](../PROVENANCE.json)

### Proof dependencies

- §1 fixes the normalization by the index of the column lattice. For the three-column equality example, the two-row minors have gcd one. The determinant after appending the all-ones test is three, equal to the test value.
- In §2, Lemmas 3 and 4 count indexed occurrences. The cyclic coordinate and the quotient by the total prefix displacement both matter. The comparison uses a common translation for the two prefix lists.
- §3 converts this count into the area estimate of Proposition 5. For Theorem 1 check the change to a column lattice basis, zero columns, and the sign changes for Graver elements.
- In §4, the passage from equations to inequalities accounts for the index of the column lattice of U in its saturation. The number of summands is bounded using the finite quotient. Dropping this step would leave a gap for nonsaturated presentations.

The proof is analytic. No computation, numerical optimization or private data are required. For a comparison with prior coordinate bounds, specialize the test to a unit vector before comparing normalizations.

### Building the PDF

Run these commands from the repository root in a TeX distribution with pdfLaTeX, Latin Modern, AMS packages, mathtools, microtype, geometry, xcolor and hyperref.

```sh
cd papers/two-equations
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
```

References are embedded. Check the last log for unresolved references. The release has 5 pages. Timestamps and TeX versions can change the PDF bytes. The SHA-256 entries under `published_files_sha256` identify the distributed files, excluding the manifest itself. Internal hashes identify source notes from the research archive. They are not build inputs.

### Review status

AI tools assisted with research, literature comparisons, writing and separate internal proof checks. The manuscript has not been externally peer reviewed or formally verified. The literature comparison does not establish priority. Corrections and references are welcome in Issues.
