# Review of the material for v1.9 (22 December 2026)

Checks made on what was done after v1.8: the calibration of the quick comparison, the protocol and the run with the
stellar clock (21 December 2026), the N-body attempt on nexus. The report, in Italian, is `revisione_fable.md`:
findings by severity, what was verified and how, what could not be verified, and every change made to the scripts.
The review was made by an AI model (Claude, Anthropic) and has not been verified independently.

| File | Content |
|---|---|
| `revisione_fable.md` | The report (Italian) |
| `ricalcolo_tabella.py`, `.txt` | The comparison table recomputed from the best-fit files and the priors in the yaml files, without the constants written in the launcher; consistency of the 33 result files |
| `controllo_incrociato.py`, `.md`, `.json` | Cross-sample check: the posterior of each model for each supernova sample at the best points found with the other samples (background only). Five stored minima are not the lowest values known; table with the lowest ones |
| `rumore_class.py`, `.txt` | The two numerical states of CLASS: stored minima that are not reproduced (result files), and spectra that jump when a parameter changes by one part in 1e15 (modified CLASS, no Planck data) |
| `efficienza_proposta.py`, `.txt` | Toy estimates of how far the chains of one night can go |
| `memoria_nbody.py`, `.txt` | Memory of `nbody_ivac.py` and `nbody_ivac_v2.py`, stage by stage, on the CPU at 1/64 of the size |
| `prova_forkserver.py` | `quick_calibrato.py` lost the calibration, silently, with the multiprocessing start method that is the default from Python 3.14 (fixed) |

Glossary: *ricalcolo* recomputation, *controllo incrociato* cross-check, *rumore* noise, *efficienza della proposta*
efficiency of the proposal, *memoria* memory, *prova* test.
