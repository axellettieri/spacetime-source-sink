# Review 1 of the v1.7 pre-registration (8 December 2026)

Independent AI referee (Claude Opus 5.5, maximum reasoning effort), with no access to the working conversation; it saw
only the draft (revision 1) and the repository. It is not a review by a cosmologist.

The referee implemented the draft clock and ran it through the model's closure, then fitted a **background-only proxy**
(DESI DR2 BAO + Pantheon+ + Gaussian priors on θ* and ω_c, clock held at a reference point). Scripts and logs are in
this folder. These proxy results are disclosed in section 2 of the pre-registration because they are known before
freezing; they are not the v1.6 likelihood.

## Main numbers

- Proxy Δχ² vs ΛCDM: baseline −4.15; M_cool × 3: −4.63; M_cool / 3: −3.75; Press–Schechter: −4.85.
- Best-fit α ≈ 0.015 (v1.6: 0.114); for α ≳ 0.08 the closure fails.
- Fraction of the vacuum created at z > 10 / 6 / 3: 49% / 82% / 97% (v1.6 clock: 0.1% / 10% / 65%).
- Clock in Planck ΛCDM: F = 0.032 at z = 10, 0.267 at z = 3, 0.543 at z = 0 (v1.6 clock: 10⁻⁵, 0.112, 0.612).
- Self-consistency converges in 2–4 passes; about 11 s per pass.

## Findings (all addressed in revision 2)

Blocking:
1. The Sheth–Tormen fraction can decrease at late times (the sink dilutes the density contrast), turning the source into
   a second sink and contradicting "matter entering haloes" → monotonic envelope + variant (d).
2. Several clock details were open, each moving h and D_M/r_d by ~1% at fixed parameters (ρ̄ in R(M), the M_cool
   formula in a non-standard background, k_max, table start, CLASS's background growth factor lacking the exchange) →
   all fixed in section 4. After re-fitting α they move the proxy Δχ² by ≤ 0.1.
3. Disclosure incomplete: the earlier full-Planck halo-clock fit (Δχ² −8.4, F(3) window 7–11%), the Press–Schechter row
   of the scan, the mass units of the scan (M_sun, not M_sun/h), the differences of the scan's clock, the data-driven
   origin of the model structure, and this review's proxy results → section 2.
4. Reading rules did not cover all outcomes; σ conversion lacks a basis (ΛCDM not nested) → section 8 rewritten,
   σ labelled nominal.
5. The check "exact ΛCDM limit α = γ = 0" cannot run (closure fails) → replaced by regression checks.
6. "The v1.6 minima" ambiguous (e.g. `lcdm_giro3` lower than `lcdm_mincat` by 0.36 in χ²_eff) and unequal minimizer
   effort → lowest of named files and new runs, re-evaluation, ≥ 3 runs for every model.

Important: 7 starting points and minimizer protocol; 8 self-consistency rules; 9 N-body correction named and variant
(c), clock in a separate CLASS instance; 10 physics to disclose (vacuum created mostly at z > 6; μ convention;
approximations); 11 closing after-the-fact channels (chains, bug fixes, freezing with tag and Zenodo, validate before
freezing); 12 more checks with tolerances; 13 cost is days, not hours.

Minor: notation, prior ranges, definitions, software versions, who reviews, deposited predictions refer to the v1.6
clock, meaning of α.

Verdict of the referee: not freezable as written; freezable after fixes 1–6 (preferably also 7–9 and 11). The test is
still worth running, though the outcome is largely foreseeable.
