A one-shift test extending Hickerson and Kleber's criterion for translation invariant reductions
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build the article from this directory with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice with Latin Modern, the AMS
packages, geometry, hyperref, booktabs, array and xurl installed.
The bibliography is part of note.tex.

Theorem 1 and the arithmetic criterion in Section 3 are the two
equivalences of HickersonKleber.result, linked in the article.
Section 4 gives written proofs of the classification through size six
and of the minimum size for an asymmetric set of distinct integers.

Run the finite comparisons with Python 3.9 or later
    python3 check.py

The program uses integer arithmetic. Each split uses labelled occurrences,
so repetitions consume their full multiplicity. The first comparison stores
squares of signed polynomials as tuples in ascending coefficient order.
It compares the existence of a zero polynomial over all trees against both
the numerical tree test and the classification. For sizes 1 through 6
over {-2,-1,0,1,2} it finds 0, 5, 0, 15, 0 and 36 universal multisets.

A second comparison uses all sextuples with minimum 0 and maximum at
most 20. It computes the two possible root splits at height at most three
and checks the numerical test against the formula in Corollary 2. In
that formula the largest absolute offset from the centre is 2 d^2 u,
since d and u are positive integers and (u+d)/2 <= du. This determines
the centre and bounds the search for d. Of 53130 multisets, 231 are
paired and three more are universal. Further checks cover Hickerson and
Kleber (4.0), Shen and Wu Lemma 3.1, the repeated centre at u=d=2,
and the coefficient identity for Hickerson and Kleber (4.2).

The comparisons concern trees. The divisor recurrence is proved by
induction in Section 3. The program raises an error on any disagreement.
