# Embedded Engineering Datasets

A carefully documented dataset workspace for embedded systems, IoT, industrial monitoring, signal processing, validation and Edge AI.

**Core principle:** Every dataset must have provenance, a schema, units, collection conditions, quality checks, limitations and a clear licence. Synthetic data must always be labelled synthetic.

## Start here

1. Read [dataset governance](docs/DATASET-GOVERNANCE.md).
2. Use the [dataset card template](templates/DATASET-CARD.md).
3. Check the [telemetry schema](schemas/sensor-telemetry.schema.json).
4. Run the [sample data validator](tools/validate_telemetry.py).
5. Explore the clearly labelled [synthetic sensor sample](data/synthetic/sensor-telemetry-sample.csv).

## Repository structure

- `data/raw/` — immutable original data; do not commit sensitive or restricted data.
- `data/processed/` — reproducible, documented transformations.
- `data/synthetic/` — generated examples clearly labelled synthetic.
- `schemas/` — machine-readable data contracts.
- `metadata/` — dataset manifests and data dictionaries.
- `tools/` — validation and generation utilities.
- `notebooks/` — exploratory analysis; keep outputs reproducible.
- `docs/` — governance, collection and quality procedures.
- `templates/` — dataset cards and experiment records.

## Planned dataset domains

| Domain | Example signals | Potential use |
|---|---|---|
| Industrial motor | vibration, temperature, current | condition monitoring |
| Power / energy | voltage, current, frequency, power | energy analytics |
| Environmental | temperature, humidity, pressure | sensor calibration and monitoring |
| Embedded telemetry | timestamps, device ID, status, counters | protocol and gateway testing |
| Edge AI | labelled features and events | anomaly detection and TinyML |

## Data integrity rules

- Never represent synthetic data as measured hardware data.
- Never fabricate sensor calibration, instrument readings or field conditions.
- Record units, sampling rate, timezone, missing-value conventions and label definitions.
- Keep raw data immutable; write transformations as code.
- Split train/validation/test by time, device or site where appropriate to prevent leakage.
- Review privacy, consent, licence and confidentiality before publishing.
- Do not commit personal data, workplace data or secrets.

## Related repositories

- [Master Roadmap](https://github.com/GaganKirthiPN/embedded-engineering-roadmap)
- [C/C++ Lab](https://github.com/GaganKirthiPN/c-cpp-programming-lab)
- [Firmware Lab](https://github.com/GaganKirthiPN/embedded-firmware-lab)
- [Resources](https://github.com/GaganKirthiPN/embedded-systems-resources)
- [Edge AI / TinyML](https://github.com/GaganKirthiPN/edge-ai-tin yml-lab)
- [Validation & Testing](https://github.com/GaganKirthiPN/embedded-validation-testing-lab)
- [Industry Projects](https://github.com/GaganKirthiPN/embedded-industry-projects)

The included CSV is a small synthetic teaching sample, not a real industrial measurement dataset.
