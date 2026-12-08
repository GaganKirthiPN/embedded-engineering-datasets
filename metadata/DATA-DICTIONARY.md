# Data Dictionary — Sensor Telemetry Sample

| Column | Type | Unit / format | Description |
|---|---|---|---|
| timestamp_utc | ISO-8601 string | UTC | Time of sample |
| device_id | string | identifier | Synthetic device identifier |
| temperature_c | float | °C | Synthetic temperature value |
| vibration_rms_g | float | g RMS | Synthetic vibration feature |
| current_a | float | A | Synthetic current value |
| voltage_v | float | V | Synthetic voltage value |
| status | string | enum | `normal`, `warning` or `fault` |

All rows in `data/synthetic/sensor-telemetry-sample.csv` are generated teaching examples. They are not measurements from a physical device.
