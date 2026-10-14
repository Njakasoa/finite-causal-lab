"""Version-0.2 bibliography corrections, applied to main_v0_2.tex and supplement_v0_2.tex.
Metadata of changed/added entries checked on 2026-10-14 via the arXiv API and Crossref (read-only)."""
import sys, pathlib
REPL = {
r"\bibitem{lu} L. Lu and S. Man, \emph{Connected Hypergraphs with Small Spectral Radius}, arXiv:1402.5402v3, Lemmas 3--4. \url{https://arxiv.org/pdf/1402.5402v3}.":
r"\bibitem{lu} L. Lu and S. Man, \emph{Connected Hypergraphs with Small Spectral Radius}, Linear Algebra Appl. 509 (2016), 206--227; consulted copy arXiv:1402.5402v3, Lemmas 3--4. \url{https://arxiv.org/pdf/1402.5402v3}.",
r"\bibitem{cao} S. Cao, S. He, Z. Li, and S. Wang, \emph{Extreme ratio between spectral and Frobenius norms of nonnegative tensors}, arXiv:2206.07879. \url{https://arxiv.org/pdf/2206.07879v1}.":
r"\bibitem{cao} S. Cao, S. He, Z. Li, and Z. Wang, \emph{Extreme ratio between spectral and Frobenius norms of nonnegative tensors}, SIAM J. Matrix Anal. Appl. 44 (2023), 919--944; consulted copy arXiv:2206.07879v1. \url{https://arxiv.org/pdf/2206.07879v1}.",
r"\bibitem{kubjas} K. Kubjas and Z. Rosen, \emph{Matrix Completion for the Independence Model}, arXiv:1407.3254v2, April 28, 2016, Theorems 2.2 and 4.1. \url{https://arxiv.org/pdf/1407.3254v2}.":
r"\bibitem{kubjas} K. Kubjas and Z. Rosen, \emph{Matrix Completion for the Independence Model}, J. Algebraic Stat. 8 (2017), no.~1; consulted copy arXiv:1407.3254v2, April 28, 2016, Theorems 2.2 and 4.1. \url{https://arxiv.org/pdf/1407.3254v2}.",
r"\bibitem{glasser} I. Glasser, R. Sweke, N. Pancotti, J. Eisert, and J. I. Cirac, \emph{Expressive power of tensor-network factorizations for probabilistic modeling, with applications from hidden Markov models to quantum machine learning}, arXiv:1907.03741v2, November 29, 2019, Section 3.1 and Supplement 1.1. \url{https://arxiv.org/pdf/1907.03741v2}.":
r"\bibitem{glasser} I. Glasser, R. Sweke, N. Pancotti, J. Eisert, and J. I. Cirac, \emph{Expressive power of tensor-network factorizations for probabilistic modeling, with applications from hidden Markov models to quantum machine learning}, Advances in Neural Information Processing Systems 32 (NeurIPS 2019); consulted copy arXiv:1907.03741v2, November 29, 2019, Section 3.1 and Supplement 1.1. \url{https://arxiv.org/pdf/1907.03741v2}.",
r"\bibitem{aaronson} B. Aaronson, R. Lo Franco, G. Compagno, and G. Adesso, \emph{Hierarchy and dynamics of trace distance correlations}, arXiv:1307.3953v2, September 14, 2013, Section 3.1, Equations (18)--(19). \url{https://arxiv.org/pdf/1307.3953v2}.":
r"\bibitem{aaronson} B. Aaronson, R. Lo Franco, G. Compagno, and G. Adesso, \emph{Hierarchy and dynamics of trace distance correlations}, New J. Phys. 15 (2013), 093022; consulted copy arXiv:1307.3953v2, September 14, 2013, Section 3.1, Equations (18)--(19). \url{https://arxiv.org/pdf/1307.3953v2}.",
r"\bibitem{zhang} J. Zhang, J. Li, and H. Guo, \emph{Uniform hypergraphs with the first two smallest spectral radii}, arXiv:1808.08590v1, August 26, 2018, Theorem 2 and definition of the adjacency tensor. \url{https://arxiv.org/pdf/1808.08590}.":
r"\bibitem{zhang} J. Zhang, J. Li, and H. Guo, \emph{Uniform hypergraphs with the first two smallest spectral radii}, Linear Algebra Appl. 594 (2020), 71--80; consulted copy arXiv:1808.08590v1, August 26, 2018, Theorem 2 and definition of the adjacency tensor. \url{https://arxiv.org/pdf/1808.08590v1}.",
}
NEW = r"""\bibitem{fgh} S. Friedland, S. Gaubert, and L. Han, \emph{Perron--Frobenius theorem for nonnegative multilinear forms and extensions}, Linear Algebra Appl. 438 (2013), 738--749; arXiv:0905.1626. \url{https://arxiv.org/pdf/0905.1626v3}.
\bibitem{bfk} C. Budroni, G. Fagundes, and M. Kleinmann, \emph{Memory cost of temporal correlations}, New J. Phys. 21 (2019), 093018; arXiv:1902.06517. \url{https://arxiv.org/pdf/1902.06517v2}.
\bibitem{kleinmann} M. Kleinmann, O. G\"uhne, J. R. Portillo, J.-\AA. Larsson, and A. Cabello, \emph{Memory cost of quantum contextuality}, New J. Phys. 13 (2011), 113011; arXiv:1007.3650. \url{https://arxiv.org/pdf/1007.3650v2}.
\bibitem{vieira} L. B. Vieira and C. Budroni, \emph{Temporal correlations in the simplest measurement sequences}, Quantum 6 (2022), 623; arXiv:2104.02467. \url{https://arxiv.org/pdf/2104.02467v2}.
\bibitem{hoffmann} J. Hoffmann, C. Spee, O. G\"uhne, and C. Budroni, \emph{Structure of temporal correlations of a qubit}, New J. Phys. 20 (2018), 102001. \url{https://doi.org/10.1088/1367-2630/aae87f}.
\bibitem{spee} C. Spee, C. Budroni, and O. G\"uhne, \emph{Simulating extremal temporal correlations}, New J. Phys. 22 (2020), 103037. \url{https://doi.org/10.1088/1367-2630/abb899}.
\bibitem{mao} Y. Mao, C. Spee, Z.-P. Xu, and O. G\"uhne, \emph{Structure of dimension-bounded temporal correlations}, Phys. Rev. A 105 (2022), L020201. \url{https://doi.org/10.1103/PhysRevA.105.L020201}.
\bibitem{brierley} S. Brierley, A. Kosowski, M. Markiewicz, T. Paterek, and A. Przysiezna, \emph{Non-classicality of temporal correlations}, Phys. Rev. Lett. 115 (2015), 120404; arXiv:1501.03505. \url{https://arxiv.org/pdf/1501.03505v3}.
"""
for f in sys.argv[1:]:
    p = pathlib.Path(f); s = p.read_text()
    for a, b in REPL.items():
        if s.count(a) != 1: sys.exit(f"{f}: match count {s.count(a)} for {a[:60]}")
        s = s.replace(a, b)
    if s.count(r"\end{thebibliography}") != 1: sys.exit("end of bibliography not unique")
    s = s.replace(r"\end{thebibliography}", NEW + r"\end{thebibliography}")
    p.write_text(s); print(f, "ok")
