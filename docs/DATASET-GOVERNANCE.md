# Dataset Governance

## Before collecting or importing data

1. Define the engineering question and intended use.
2. Identify the source, owner, licence, consent and confidentiality status.
3. Define signals, units, ranges, sampling rate and timestamp convention.
4. Record device, sensor, firmware and calibration details when applicable.
5. Decide how missing, invalid, duplicate and out-of-range values are represented.
6. Create a dataset card and data dictionary before analysis.

## Raw and processed data

- Treat raw data as immutable.
- Never overwrite the original file during cleaning.
- Store transformation scripts and parameters.
- Record input and output file hashes for important experiments.
- Keep a clear lineage from raw source to processed output.

## Synthetic data

Synthetic data is useful for testing parsers, dashboards and pipelines. Label it in the filename, metadata and documentation. Do not use it to claim real sensor performance, field reliability or model generalisation.

## Privacy and publication

Do not publish personal, medical, confidential workplace, customer or location-identifying data without appropriate authority and safeguards. Check the dataset licence and attribution requirements.

## Machine-learning hygiene

- Define the prediction target before selecting features.
- Avoid target leakage and duplicate samples across splits.
- Prefer device-, site- or time-aware splits for time-series data.
- Report class imbalance and missingness.
- Keep a simple baseline and report metrics relevant to the task.
- Preserve a separate final test set.
