# Source–sink model: analysis code

English guide to the scripts. The original Italian notes are in `LEGGIMI.txt`. Comments, docstrings and screen output are in English; file, variable and function names are still in Italian (see the glossary at the end), so that the archived code matches the published results exactly.

## Requirements

- Python 3.10 or later
- numpy and scipy (everything)
- emcee (`mcmc.py`, `mcmc_cmb.py`, `mcmc_orologio.py`)
- camb (`cmb_full.py`, `mcmc_cmb.py`, `cmb_orologio.py`, `mcmc_orologio.py`)
- astropy and pandas (`ambiente.py`)
- CuPy with an NVIDIA GPU (`universo3d.py`; without it the script falls back to NumPy, which is fine only for small test runs)

Run all scripts from this folder.

## Data fits

| Command | What it does | Time |
|---|---|---|
| `python scarica_dati.py` | Downloads the public data once (Pantheon+, DESI DR2, Union3, DES, planck-lite-py, 2M++ map) | about 210 MB |
| `python fit3.py` | Main fit: supernovae + DESI + compressed Planck priors; writes `results3.json` | 30 s |
| `python profile.py` | Quick error bars on turnaround and collapse times | 1 min |
| `python mcmc.py cum_n3 2500` | Full sampling with the compressed Planck priors | 5 min |
| `python growth.py` | Structure growth, fσ8 and S8 | 10 s |
| `python controllo_crescita.py` | Source of the gravitational potential in the three versions of the model | 10 s |
| `python check_growth.py` | Accuracy of the effective-fluid approximation used for the CMB | 10 s |
| `python orologi.py` | Alternative event clocks and energy budget | 10 min |
| `python shells.py` | Distance-shell test for local expansion | 10 s |
| `python ambiente.py` | Environment test with the 2M++ density and velocity map | 1 min |
| `python versione_locale.py` | Local version of the model | short |
| `python cmb_full.py LCDM U` | Full CMB with CAMB, ΛCDM | 10–25 min |
| `python cmb_full.py cum_n3 U` | Full CMB, sink proportional to accumulated mass | 20–30 min |
| `python cmb_full.py prop_n3 U` | Same, sink proportional to created space | 20–30 min |
| `python cmb_full.py w0wa U` | Same, empirical w0wa curve | 20–30 min |
| `python mcmc_cmb.py cum_n3 3000 8` | Long sampling with 8 processes; can be stopped and resumed | about 14 h |
| `python traccia_w0wa.py [cum\|prop\|const]` | The forced line in the (w0, wa) plane predicted by the model | 1 min |

`profile.py`, `mcmc.py`, `growth.py`, `controllo_crescita.py` and `orologi.py` read `results3.json`, so run `fit3.py` first.

`fit.py` and `fit2.py` are the first exploratory fits (supernovae + DESI only). They are superseded by `fit3.py` and kept for reference.

If `scarica_dati.py` cannot download planck-lite-py, clone it into this folder: `git clone https://github.com/heatherprince/planck-lite-py`.

### Other supernova samples

Set the environment variable `SNSET` to `union3`, `desy5` or `dovekie`. Without it, Pantheon+ is used.

```
# Linux
SNSET=union3 python fit3.py ; SNSET=union3 python cmb_full.py LCDM U ; SNSET=union3 python cmb_full.py cum_n3 U
```

```powershell
# PowerShell
$env:SNSET='union3'; python fit3.py; python cmb_full.py LCDM U; python cmb_full.py cum_n3 U; Remove-Item Env:SNSET
```

Results go to `results3_<sample>.json` and `cmb2_<model>_U_<sample>.json`.

## GPU N-body simulations (emergent clock)

| Script | What it does |
|---|---|
| `universo3d.py` | Particle-mesh N-body simulation with gravity. Events (matter collapsing) create space and masses absorb it. The event clock is not imposed: the simulation produces it. |
| `adatta3d.py` | Fits the model with the simulation's clock to supernovae, DESI and Planck; writes `parametri3d.json`. |
| `corsa3d.sh` | Full chain: clock, fit, diffuse run, local runs (300, 100, 30, 10 Mpc), future. |
| `riassunto3d.py` | Final summary table. |
| `futuro2.sh` | Future with the original sink form (turnaround in about 29 billion years). |
| `collasso.sh` | Like `futuro2.sh` but continues past the turnaround to the collapse (`--collasso` option). About 1–2 h on a V100. |
| `scala_fine.sh` | Event clock at fine resolution (boxes of 500, 250, 125 Mpc) and fit. Designed for 4 GPUs; with fewer, use `NGPU=1 ./scala_fine.sh`. About 1 h per run. |

They need the data already downloaded with `scarica_dati.py`.

Quick test (a few minutes): `N=128 L=400 P=200 ./corsa3d.sh`. Full run: `./corsa3d.sh` (512³ particles, about 9 GB of GPU memory).

## Full Planck with the emergent clock

```
python cmb_orologio.py fine_L250_s1.json 10 500
```

Full Planck + DESI + supernovae with the clock from a simulation file and a collapse threshold. Takes about 30–40 minutes on one core. Other samples work with `SNSET=union3 ...` as above.

### Uncertainty chain

`catena_orologio.sh` runs `mcmc_orologio.py` (3000 steps, 32 walkers) and then `analizza_orologio.py`.

- `NP` sets the number of parallel processes (16 on a Ryzen 1700). The chain resumes automatically if interrupted.
- The result goes to `analisi_orologio.txt`: parameter intervals, H0, matter fraction today, and the (w0, wa) point.
- It needs the same data, planck-lite-py and CAMB as `mcmc_cmb.py`. `fine_L250_s1.json` and the starting `.json` files are included.
- Other supernova samples (optional): `SNSET=union3 python mcmc_orologio.py fine_L250_s1.json 10 3000 16`

### Predictions for full DESI and Euclid

```
python previsioni.py catena_orologio_fine_L250_s1_10.npy fine_L250_s1.json 10 400 16
```

Draws 400 parameter sets from the chain and computes what the model predicts for the full DESI survey and for Euclid: BAO distances D_M/r_d, D_H/r_d, D_V/r_d at the DESI redshifts, the growth rate fσ8, σ8 and σ8·Ωm. It compares them with the best-fit ΛCDM model and with the DESI DR2 measurements. About 4 minutes with 2 processes. The output is `previsioni_<clock>_<threshold>.json` (section 4.10 of the article).

## Weak lensing with the official likelihoods (`lensing_ufficiale/`, v1.3)

KiDS-Legacy COSEBIs and DES Y6 ξ± as cobaya likelihoods (`shear_like.py`), on top of the modified CLASS of `cobaya/`
(which needs `hmcode_ivac.patch`, already included in `class_ivac.patch`).

1. `python prepara_dati.py <KiDS-Legacy data folder> <cosmosis-standard-library> <CosmoPipe> <DES Y6 NLA chain>` writes `dati/*.npz`.
2. `python verifica.py`, `python verifica_des.py`: χ² against the official chains.
3. `python prepara_yaml.py both lcdm w0wa ivac`, then the minimization rounds `setup_lente.sh`, `giro2.sh`, `giro3.sh`;
   systematic checks `giro_const.sh` (`IVAC_HMCODE_GROWTH=const`) and `giro_nbody.sh` (`IVAC_NBODY_CORR`, `IVAC_NBODY_KMAX`).

The χ² at the minima are in `lensing_ufficiale/risultati_minimi.md`.

## Paired N-body simulations for the non-linear spectrum (`nbody/`, v1.3)

`prepara_nbody.py` writes the background, linear and HMcode tables of each model at its best fit; `nbody_ivac.py`
(CuPy particle-mesh, 512³ particles, fits a 16 GB V100) runs ΛCDM and the source–sink model with the same initial
conditions; `analizza_nbody.py` measures R = [P_model/P_ΛCDM]_sim / [P_model/P_ΛCDM]_linear and the correction to HMcode.
`lancia_nbody.sh` runs the 8 simulations (about 2 h). Results: `nbody/risultati/`.

## Checks of the second review (`revisione_v18/`, v1.8)

`quick.py` and `quick_clock.py` repeat the quick comparison of `fit3.py` for four supernova samples, several forms of
the sink (including one diluted like matter) and twelve positions of the clock peak. From `code/`, after
`scarica_dati.py`:

```
python revisione_v18/quick.py data quick_results.json
python revisione_v18/quick_clock.py data clock_scan.json
```

About 2–3 minutes each on 4 cores. The tables are in `revisione_v18/controlli_revisione.md` (Italian); details in
`revisione_v18/README.md`.

## Version 1.9 (19–25 December 2026)

### Calibration of the quick comparison (`revisione_v18/`)

The quick comparison (`fit3.py`, `quick.py`, `quick_clock.py`) applied the compressed Planck prior on the acoustic
scale 0.3% (10 standard deviations) away from what Planck measures: the value given by its own approximate formula for
the sound horizon was compared with the published l_A = 301.471 without checking that the formula reproduces it (for
ΛCDM at the Planck values it gives 302.39). `quick_calibrato.py` runs the same scripts with the target calibrated on
ΛCDM:

```
python revisione_v18/quick_calibrato.py revisione_v18/quick.py data quick_cal.json
python revisione_v18/quick_calibrato.py revisione_v18/quick_clock.py data clock_cal.json
```

Effect: the models that fit well gain 1.3 to 2.4 in χ² over ΛCDM, w0wa and the source–sink model alike, and the
comparisons among them (w0wa, forms of the sink, clock peaks between redshift 1.4 and 3) change by 0.25 at most. The
variants that fit badly (source only, very early or very late clock peaks) gain less or nothing. The final analysis
(full Planck likelihoods) does not use the compressed prior. Explanation and corrected tables:
`revisione_v18/calibrazione_19dic.md` (Italian; made by `tabelle_calibrazione.py`).

`quick_calibrato.py` and `lensing_ufficiale/controllo_rapido_stellare.py` force the `fork` start method of
Python's multiprocessing: with `forkserver`, the default from Python 3.14 on Linux, the worker processes re-imported
the uncalibrated target and the calibration was lost without any warning (`revisione_v19/prova_forkserver.py`).

### Final run with the stellar clock (`lensing_ufficiale/`, run 21–23 December 2026)

The final analysis repeated with the observed star-formation history as the event clock (no tuned parameter), and
proper minimizations of ΛCDM, w0wa and the model for every supernova sample. The protocol, fixed before the run, is
`lensing_ufficiale/protocollo_stellare.md`.

| File | Content |
|---|---|
| `cobaya/orologio_stellare.py`, `cobaya/clock_stellare.dat` | The stellar clock as a table for the modified CLASS, and the script that writes it |
| `lensing_ufficiale/prova_stellare.py` | Background check: the closure reproduces the stored best fit, the table is the registered one |
| `lensing_ufficiale/controllo_rapido_stellare.py` | Quick fit of a clock table to BAO, supernovae and compressed Planck, with the expansion from the modified CLASS (starting point and expectation) |
| `lensing_ufficiale/cerca_minimo.py` | Best-fit search for likelihoods with curved degeneracies and numerical roughness (see below) |
| `lensing_ufficiale/prova_ricerca.py` | Test of the search on a synthetic function |
| `lensing_ufficiale/lancia_stellare.py`, `lancia_stellare.sh` | The 33 searches in three stages, with checks before the start, status, resume and summary tables |

**Why a new minimizer.** In the runs of v1.5 with Union3, DES-Dovekie and DESY5 cobaya's BOBYQA did not move from
its starting point. It steps along the parameter axes by one conditional standard deviation; along the degeneracy
directions such a step changes χ² very little, probably less than the numerical roughness of the likelihood (a few
tenths). `cerca_minimo.py` moves along
axes taken from the posterior covariance of the earlier chains: it probes every axis at two standard deviations,
fits each axis that shows a slope with five points, applies the steps together, and then runs Py-BOBYQA on the axes
of the cosmological parameters only (the degeneracies α–γ and w0–wa are curved valleys that single-axis probes
cannot follow), with the nuisance parameters following by regression. The axes of the nuisance parameters move only
those parameters, so that their probes do not need a new run of CLASS. Two tests:

- a reduced version of the whole run (BAO, supernovae and priors in place of the CMB; 3 to 5 parameters, no
  numerical noise), in which the launcher ran all three stages with one supernova sample. On the case with the most
  curved valley (emergent clock, Union3), probes along the axes alone stopped 0.7 in −log posterior above the point
  that cobaya's BOBYQA reached from the same region, and reported convergence; the search with the BOBYQA step went
  0.03 below that point. The two starts of every model ended within 0.1 of each other (ΛCDM 0.00, w0wa 0.00, emergent
  clock 0.00, stellar clock 0.08);
- a synthetic function with 12 or 45 parameters, numerical noise, narrow valleys and, in the "tilted" cases, a
  degeneracy rotated with respect to the old covariance (`python lensing_ufficiale/prova_ricerca.py`; `f` is the
  function without the noise, 0 at the minimum; the tolerance of the search is 0.25):

| Parameters | Minimum at (σ) | Degeneracy | Noise (sd) | f at the start | f after the search (evaluations) | f after BOBYQA as in cobaya (evaluations) |
|---|---|---|---|---|---|---|
| 12 | 1.5 | aligned | 0.16 | 2.42 | 0.028 (150) | 2.355 (51) |
| 45 | 1.5 | aligned | 0.16 | 1.62 | 0.130 (290) | 1.720 (183) |
| 45 | 3.0 | aligned | 0.17 | 9.13 | 0.074 (286) | 9.049 (183) |
| 45 | 1.5 | aligned | 0.34 | 1.90 | 0.305 (327) | 2.364 (183) |
| 45 | 0.0 | aligned | 0.17 | 0.00 | 0.396 (134) | 0.109 (186) |
| 45 | 5.0 | aligned | 0.16 | 20.32 | 0.232 (295) | 19.969 (183) |
| 12 | 1.5 | tilted | 0.16 | 1.90 | 0.041 (143) | 1.088 (54) |
| 45 | 1.5 | tilted | 0.17 | 1.69 | 0.095 (297) | 1.695 (184) |
| 45 | 3.0 | tilted | 0.16 | 12.78 | 0.171 (299) | 11.418 (187) |
| 45 | 3.0 | tilted | 0.34 | 13.63 | 0.206 (355) | 13.945 (183) |
| 45 | 0.0 | tilted | 0.16 | 0.00 | 0.050 (138) | 0.023 (183) |

The search ends within 0.03 to 0.4 of the true minimum of the noise-free function; the two worst cases are the one
with twice the noise and the one started exactly at the minimum, where the search moves to a nearby point at which
the noisy function is lower. Differences of a few tenths in −log posterior are therefore below what it can resolve.
BOBYQA with cobaya's settings ends near its starting point in every case: it never gains more than 1.4, also where
20 was available.

On the analysis machine (`~/calcoli_finali`, with the files of the earlier runs in place):

```
bash lente_ai_one/lancia_stellare.sh            # checks, then the 33 searches in background
bash lente_ai_one/lancia_stellare.sh stato      # progress
bash lente_ai_one/lancia_stellare.sh riassunto  # comparison tables (written at the end to risultati_stellare.md)
```

The run was made on a borrowed 56-thread server with `ivac.sh`, which installs everything in one folder (`~/ivac`)
and can be removed with it. Results: `lensing_ufficiale/risultati_stellare/risultati_stellare.md` (table of every
search and the comparison table), best-fit files in `risultati_stellare/catene/`. The best points are stored with 17
digits: CLASS returns the CMB spectra in two numerical states that a change of the last digits swaps, worth up to 0.8
in the high-ℓ Planck χ² (`revisione_v19/rumore_class.txt`).

| File | Content |
|---|---|
| `lensing_ufficiale/ivac.sh` | Self-contained runner for a borrowed machine: `installa`, `prova`, `lancia [stages]`, `stato`, `ferma`, `riassunto`, `rumore`, `catena…` |
| `lensing_ufficiale/prova_rumore.py` | Every best point evaluated as stored and at eight points moved by 1e-9 (`ivac.sh rumore`); output of the run of 22 December in `risultati_stellare/rumore/` |
| `lensing_ufficiale/catena_stellare.py`, `intervalli_catena.py` | Independent cobaya chains for the reference row (no MPI; resume, status, stop) and their R−1 and intervals |
| `lensing_ufficiale/risultati_catena/` | Chain results (`risultati_catena.md`), equal-weight sample of 400 points, compressed chains |
| `lensing_ufficiale/predizioni_stellare.py`, `scrivi_previsioni.py` | Predictions from the chain sample through the modified CLASS, and the document generator |
| `lensing_ufficiale/previsioni_stellare.md`, `predizioni_stellare.csv` | Predictions frozen on 24 December 2026 (not to be changed) |
| `nbody/nbody_ivac_v2.py`, `prova_nbody_v2.py` | N-body code without unified memory (about 10.4 GB per V100), same spectra as `nbody_ivac.py`, and its test |
| `nbody/nbody_stellare.sh`, `prepara_nbody_stellare.py` | N-body correction for the stellar clock on up to 4 GPUs (stops and restarts other GPU services), tables from the best fits |
| `lensing_ufficiale/risultati_stellare/nbody_st/` | Simulation logs, the new correction and its comparison with the old one (`confronto_correzioni.txt`) |

Stages of `lancia_stellare.py` added after the protocol (listed in its section 8): `rf`, third starts from the best
points of the cross-sample check (`revisione_v19/controllo_incrociato.py`); `nb`, the stellar clock with its own
N-body correction.

### Review of the v1.9 material (`revisione_v19/`)

Checks made by a second AI model on the calibration, the protocol, the stellar run and the N-body code; see
`revisione_v19/README.md` and the report `revisione_fable.md` (Italian).

## Graph experiments (`grafo/`)

Exploratory toy models on graphs without coordinates (see section 6 of the article).

| Script | Experiment |
|---|---|
| `percolazione.py`, `esperimento1.py` | Growth of a causal set with source and sink |
| `esperimento2.py` | Gas on a ring: expansion, halt and collapse |
| `esperimento3.py` | Triangle network: does created space stay local? |
| `esperimento4.py` | Matter and events with conserved energy: singularity to singularity |
| `esperimento5.py` | Decay, unstable singularity and critical mass: cycles |
| `esperimento6.py` | Maximum signal speed and isotropy; horizon from space creation |
| `esperimento7.py` | Moving clock: emergent time dilation |
| `esperimento8.py` | Length contraction of an object held together by signals (radar rule) |

Example for experiment 8:

- `python esperimento8.py 300000 200 1 0.12 0.2,0.4,0.6,0.8` takes about 5 minutes.
- For a larger object, `python esperimento8.py 1200000 150 1 0.12 0.4,0.6,0.8` takes about 15–20 minutes.

## Included result files

| File | Content |
|---|---|
| `cmb2_LCDM_U*.json` | ΛCDM reference fits with full Planck, for each supernova sample |
| `fine_L250_s1.json` | Event clock from the fine-resolution simulation (250 Mpc box) |
| `cmb_orologio_fine_L250_s1_10.json` | Full-Planck fit with that clock |
| `nucleo_lente.npz` | Lensing kernel used by `cmb_full.py` |
| `results/catena_orologio_fine_L250_s1_10.npy` | Uncertainty chain with the emergent clock (5040 steps, 32 walkers) |
| `results/analisi_orologio.txt`, `results/derivati_orologio_*.json` | Chain summary: parameter intervals, H0, matter fraction, (w0, wa) |
| `results/previsioni_fine_L250_s1_10.json`, `results/previsioni_output.txt` | Predictions for full DESI and Euclid (section 4.10) |

## Glossary of Italian names

| Italian | English | Italian | English |
|---|---|---|---|
| orologio | clock | soglia | threshold |
| sorgente | source | pozzo | sink |
| materia | matter | spazio | space |
| evento, eventi | event, events | collasso | collapse |
| collassata | collapsed | inversione | turnaround |
| catena | chain | passi | steps |
| camminatori | walkers | processi | processes |
| corsa | run | riassunto | summary |
| adatta, adattamento | fit (verb), fit (noun) | analizza | analyse |
| scarica_dati | download data | crescita | growth |
| controllo | check | ambiente | environment |
| futuro | future | scala fine | fine scale |
| universo | universe | traccia | trace |
| versione locale | local version | cono | (light) cone |
| gusci | shells | orologi | clocks |
| grafo | graph | esperimento | experiment |
| percolazione | percolation | rete | network |
| vertice, vicini | vertex, neighbours | lato, legame | edge, link |
| seme | random seed | stelle, stellare | stars, stellar |
| originale | original (sink form) | diluito | diluted |
| ritmo | rate | massa | mass |
| oggi | today | fine | end |
| revisione | review | campione | sample |
| alfa | alpha | ripresa | restart |
| cerca minimo | minimum search | ricerca | search |
| lancia | launch | stato | status |
| prova | test, check | protocollo | protocol |
| calibrazione, calibrato | calibration, calibrated | pubblicato | published |
| tabelle | tables | controllo rapido | quick check |
