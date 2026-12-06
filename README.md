# Espresso Machines & Coffee Grinders Empirical Dataset

Clean, affiliate-free specification dataset covering **88 models** (**53 espresso machines** and **35 coffee grinders**) compiled and timestamp-verified against **709 independent YouTube video citations** on [**Espresso Delta**](https://espressodelta.com/).

## Live Tools & Interactive Directory

- **Full Interactive Spec Directory & Video Citations:** https://espressodelta.com/
- **60-Second Setup Matcher:** https://espressodelta.com/finder/
- **4-Way Live Comparison Workbench:** https://espressodelta.com/compare/
- **Super-Automatic Bean-to-Cup Hub:** https://espressodelta.com/super-automatics/
- **Size-Matched Puck Prep & Care Kits:** https://espressodelta.com/kits/
- **Verification Methodology:** https://espressodelta.com/methodology/

## Files Included

| File | Records | Format | Description |
| :--- | :---: | :---: | :--- |
| `data/espresso_machines.csv` | 53 | CSV | Boiler architecture, PID control, heat-up time, OPV pressure, steam readiness, and portafilter size |
| `data/coffee_grinders.csv` | 35 | CSV | Burr diameter, flat vs conical geometry, single-dose retention (with/without bellows), RPM range |
| `data/espresso_catalog.json` | 88 | JSON | Unified normalized catalog with summaries, workflow insights, pros/cons, and canonical URLs |
| `datapackage.json` | — | JSON | Frictionless Data Package schema descriptor for all CSV and JSON resources |
| `examples/quickstart_analysis.py` | — | Python | Zero-dependency summary script for machine, grinder, and citation counts |

## Companion Bench Telemetry Slice

For a curated 55-unit Apache Parquet bench-telemetry benchmark (`33` machines, `22` grinders) with factory OPV bar, PID distribution, and bellows retention measurements, see [espressodelta/prosumer-espresso-bench-telemetry](https://github.com/espressodelta/prosumer-espresso-bench-telemetry) ([Hugging Face](https://huggingface.co/datasets/bitemporal/prosumer-espresso-bench-telemetry) · Zenodo DOI [`10.5281/zenodo.24826479`](https://doi.org/10.5281/zenodo.24826479)).

## Quickstart (Python / pandas)

```python
import pandas as pd

machines = pd.read_csv("data/espresso_machines.csv")
grinders = pd.read_csv("data/coffee_grinders.csv")

fast_pid = machines[(machines["pid"] == True) & (machines["heat_up_time_min"] <= 6)]
print(fast_pid[["brand", "model", "price_usd", "boiler_type", "heat_up_time_min"]])

low_ret = grinders[grinders["retention_g"] <= 0.2]
print(low_ret[["brand", "model", "burr_size_mm", "burr_geometry", "retention_g"]])
```

## Schema & Data Dictionary

### `data/espresso_machines.csv`
- `sku_id`, `brand`, `model`, `price_usd`, `price_tier` (`budget`, `prosumer_entry`, `mid_range`, `flagship`)
- `boiler_type`: `single_boiler`, `dual_boiler`, `heat_exchanger`, `thermoblock`, `thermocoil`, `manual_lever`, `super_automatic`
- `pid` (`true`/`false`), `heat_up_time_min`, `steam_heat_up_time_sec`
- `portafilter_diameter_mm` (nullable for super-automatics / custom levers), `boiler_capacity_ml`
- `factory_opv_pressure_bar`, `opv_external_adjustment`, `preinfusion_support`
- `video_count`, `citation_count`, `canonical_url` (links directly to timestamped video proof)

### `data/coffee_grinders.csv`
- `sku_id`, `brand`, `model`, `price_usd`, `price_tier`
- `burr_size_mm`, `burr_geometry` (`flat`, `conical`, `hybrid`)
- `retention_g`, `retention_with_bellows_g`, `retention_without_bellows_g`
- `rpm_min`, `rpm_max`, `variable_rpm`, `single_dose`, `stepless`, `espresso_capable`
- `video_count`, `citation_count`, `canonical_url`

## Pipeline & Transcript Tooling

Timestamped YouTube review transcript extraction in our verification pipeline uses [Supadata](https://supadata.ai/?ref=espressodelta) *(developer referral link; all dataset CSV/JSON files remain 100% affiliate-free)*.

## License & Attribution

Released under [CC-BY-4.0](LICENSE). Please link back to [Espresso Delta](https://espressodelta.com/) when redistributing or training on derived analyses.
