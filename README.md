# PPG-Based Heart Rate Estimation Under Resting and Physical Activity Conditions

Northeastern University course project (BIOE5800). Contains the runnable code, the dataset, the
results and the project report.

## Layout
| Path | What |
|---|---|
| `main_ppg.m` | Main script: runs the pipeline, prints mean error and correlation, plots HR traces |
| `hr_estimate.m` | Band-pass, adaptive filtering with 5 noise references, HR validation |
| `adapive_filtering_and_HR_detection.m` | Adaptive filtering + FFT peak HR (spelling kept from original) |
| `lms_filtering.m`, `NLMS.m`, `rls_ppg.m` | LMS, NLMS and RLS filters |
| `data/` | TROIKA / IEEE SPC 2015 data (`train1-12`, `test1-10`, `true_*` ground truth) |
| `results/` | HR traces from our run: columns = ECG ground truth, filtered HR, raw-PPG HR |
| `report/` | Project report (.docx, PDF preview), figures and the scripts that built them |

## Run
```bash
./run_octave.sh
```
Needs GNU Octave with the `signal` package (MATLAB also works with the Signal Processing Toolbox).
Edit `algorithm` (`'rls'`, `'lms'`, `'Normalized_lms'`) and `num_datasets` (1-22) at the top of `main_ppg.m`.
Datasets 1-12 are training files, 13-22 are test files. Running 5 datasets takes about 4 minutes.

## Result (RLS, order 64, datasets 1-5)
Mean absolute error 2.91 BPM, mean correlation 0.973 (raw PPG: 14.97 BPM, 0.607).

## Changes from the original repository
- `hr_estimate.m`: `filter_order` now defaults to 64 (the test-set call did not pass it and failed);
  `endfor` replaced by `end` so the file also parses in MATLAB.
- Original README renamed `README_original_repo.md`. Original code by Rajab Murtaja
  (github.com/rajab-m/PPG_denoisong_adaptiveFiltering). Data: Zhang, Pi, Liu, TROIKA, IEEE TBME 2015.
