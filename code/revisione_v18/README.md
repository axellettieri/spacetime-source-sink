# Checks of the second review (v1.8, 18 December 2026)

Scripts and tables behind the note on version 1.8 and section 4.0.4 of the article.

| File | Content |
|---|---|
| `quick.py` | Quick comparison adapted from `../fit3.py` (same data, same equations, same compressed Planck priors, stellar clock), run for four supernova samples (Pantheon+, Union3, DES-Dovekie, DESY5) and nine models: ΛCDM, w0wa, source only (`solo`), the sink of the article (`cum`, on the accumulated mass, not diluted), a sink proportional to the created space (`prop`), a constant sink (`const`), a sink diluted like matter (`cumdil`), and two variants in which created space takes no energy from matter (`cum_free`, `cumdil_free`). It also evaluates each model's Pantheon+ optimum on the other samples and integrates the future expansion. |
| `quick_clock.py` | The same comparison with the sink of the article and the peak of the event rate moved over twelve positions (redshift 0.3 to 12), for Pantheon+, Union3 and DES-Dovekie. |
| `controlli_revisione.md` | Tables of the results, in Italian (*pozzo* = sink, *sorgente* = source, *orologio* = clock). |

## How to run

From `code/`, after `python scarica_dati.py` (numpy and scipy are enough):

```
python revisione_v18/quick.py data quick_results.json
python revisione_v18/quick_clock.py data clock_scan.json
```

About 2–3 minutes each on 4 cores (both use 4 processes). The JSON outputs are not in the repository: the scripts
regenerate them.

## Where the tables come from

- Tables 1–3 read the minima of the final analysis in `../lensing_ufficiale/minimi/`. Table 1 is the corrected
  comparison of `../lensing_ufficiale/confronto_con_priori.py`, with one more row for the lowest minimum of each model.
  Table 2 lists the best-fit parameters stored in those files for each supernova sample. Table 3 computes the Gaussian
  prior terms from the best-fit nuisance parameters and the priors defined in `../lensing_ufficiale/prepara_yaml.py`.
- Tables 4, 5 and 7 come from `quick.py`, table 6 from `quick_clock.py`.

## Limits

The quick comparison has no weak lensing and no full CMB spectra (compressed Planck priors only), and uses the stellar
clock. Its numbers are indications and do not replace the final analysis (modified CLASS and cobaya). The checks
themselves were written and run with the assistance of an AI model (Claude, Anthropic), like the rest of the analysis,
and have not been verified independently.
