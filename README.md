# Benchmarking Point and Probabilistic PV Power Forecasts across Multiple Stations and Horizons

Code and results for the paper *"Benchmarking Point and Probabilistic Photovoltaic Power Forecasts across Multiple Stations and Horizons"* (submitted to *Energies*).

The study compares point and probabilistic forecasting methods on the 10 stations of the public **PVOD** dataset, at horizons of 15 min, 1 h and 4 h. All methods use the same strictly chronological split, and the comparison is paired at station level.

- **Point forecasts:** persistence, smart persistence, LightGBM, GRU, a TCN–BiGRU–Attention network (E1) and its ablations (power-only and weather-only inputs).
- **Probabilistic forecasts:** NGBoost on the frozen E1 representation (E2), with global and solar-elevation-grouped calibration; LightGBM quantile regression; and conformalized quantile regression (global and solar-elevation-grouped).

## Data

PVOD is publicly available at <https://doi.org/10.11922/sciencedb.01094> (Yao et al., 2021). It is **not** included in this repository. Download `station00.csv` … `station09.csv` and place them in `PVOD_Project/data/raw/`.

## Repository layout

```
notebooks/
  00_PVOD_Audit_Strict_Calendar_v3.ipynb  # data audit, strict chronological split, per-station arrays (CPU only)
  12_PVOD_E1_E2_training.ipynb          # 15-min E1 / E2 training (10 stations x 5 seeds) and E2 calibration
  13_PVOD_Solar_Group_Calibration.ipynb # 15-min solar-elevation-grouped calibration of E2 (E2_solar_cal)
  18_PVOD_Baselines_Ablation_v2.ipynb   # 15-min baselines, ablations, LightGBM-QR/CQR, solar-grouped calibration, tests
  19_PVOD_MultiHorizon_1h_4h_v1.ipynb   # 1-h (h = 4) and 4-h (h = 16) forecasts for all methods
scripts/
  merge_multihorizon.py   # merges the two multi-horizon runs and recomputes tables and Wilcoxon/Holm tests
  make_figs.py            # Figs. 3-4: station-level 15-min point and probabilistic results
  make_horizon_fig.py     # Fig. 5: error versus horizon
  make_fig1_framework.py  # Fig. 1: benchmark framework
  make_fig2_input.py      # Fig. 2: input construction
results/
  15min/                  # output of notebook 18 (includes the E1/E2 results of notebook 12)
  multihorizon/run_A_gpu/ # notebook 19, deep models (GPU session)
  multihorizon/run_B_cpu/ # notebook 19, persistence + LightGBM models (CPU session)
  multihorizon/merged/    # tables used in the paper
figures/                  # figures as used in the paper (PDF + PNG)
```

## How to reproduce

The notebooks were run on Google Colab and expect the project folder at `/content/drive/MyDrive/PVOD_Project`. To run elsewhere, change `PROJECT_ROOT` in the configuration cell of each notebook.

1. **Notebook 00** (no GPU needed): reads the raw CSVs, removes duplicate timestamps and invalid values (no filling or interpolation), and keeps only windows with 96 contiguous past steps. It assigns samples to the five stages by target time and saves the unscaled inputs to `revisions/strict_calendar_v3_20261009/processed/stationXX.npz`, together with `protocol.json` (split boundaries, neighbour pools, features and source-file hashes). The protocol fingerprint used for all results in the paper is `59b7b938a501530510dbcf6b97b38812bbf37afa5e06ee6f18806cfe44bbff84`. The later notebooks check this fingerprint and the raw-file hashes before running.
2. **Notebook 12**: trains E1 and E2 (10 target stations × 5 seeds: 0, 42, 123, 2025, 3407) and fits the global E2 calibration. A GPU is recommended.
3. **Notebook 13**: solar-elevation-grouped scale calibration of the notebook-12 E2 forecasts (E2_solar_cal). It loads the saved notebook-12 models without refitting them, so it requires the same library versions as notebook 12.
4. **Notebook 18**: 15-min baselines and ablations. It locates the completed notebook-12 run automatically; set `TRAIN_ROOT_TEXT` if there is more than one candidate.
5. **Notebook 19**: 1-h and 4-h forecasts. The results in the paper come from two sessions with the same configuration and data fingerprints:
   - **Run A (GPU):** `RUN_SIMPLE=False`, `RUN_LGB=False`, `RUN_DEEP=['E1','GRU','TCN_PowerOnly','TCN_WeatherOnly']`
   - **Run B (CPU):** `RUN_SIMPLE=True`, `RUN_LGB=True`, `RUN_DEEP=[]`

   The run fingerprints differ only because the recorded PyTorch build string differs (`+cu130` vs `+cpu`). Window counts and test sample sizes are identical between the two runs.
6. **Merging, tables and figures.** Run these from the repository root:
   ```bash
   python scripts/merge_multihorizon.py
   python scripts/make_figs.py
   python scripts/make_horizon_fig.py
   python scripts/make_fig1_framework.py   # needs the Inter font and pdftocairo (poppler-utils)
   python scripts/make_fig2_input.py
   ```
   Each notebook writes a `run_config.json` with the full configuration, the data fingerprints and the library versions.

## Evaluation protocol (summary)

- **Split by target time (UTC):**
  - training before 1 Apr 2019
  - validation 1–14 Apr
  - NGBoost fitting 15–30 Apr
  - calibration 1–14 May
  - test from 15 May
- **Pools and calibration:** training pools contain the target station and its four nearest stations. Calibration and testing use the target station only.
- **Metrics:** nMAE and nRMSE (% of installed capacity); quantile-based CRPS (10 quantiles, τ = 0.05…0.95); PICP and normalized MPIW of the 90% interval.
- **Statistical tests:** Wilcoxon signed-rank tests on the 10 station means (seeds are averaged within each station), with Holm correction within pre-specified families.

## Environment

The runs used Python 3 on Google Colab. Notebooks 12 and 13 used torch 2.11.0; notebooks 18 and 19 used torch 2.14.1, scikit-learn 1.6.1, lightgbm 4.6.0, pvlib 0.16.1 and ngboost 0.6.1. The exact versions of each run are recorded in its `run_config.json`.

## Citation

If you use this code, please cite the paper (citation details will be added after publication) and the PVOD dataset:

> Yao, T.; Wang, J.; Wu, H.; et al. A photovoltaic power output dataset: Multi-source photovoltaic power output dataset with Python toolkit. *Solar Energy* 2021, 230, 122–130.

## License

MIT (see `LICENSE`).
