# SBC5 3.3.11 cooling diagnostics

The 3.3.10 logs showed repeated positive trim saturation and temperature rejections under medium load. Event counts alone cannot establish elapsed time at the limit or explain the increase in cooling demand.

## Reading the log

- `Cooling Sample` runs on the first regular telemetry cycle and at most once per 120 seconds thereafter. It reuses the fan, CPU and power readings. Manual refreshes stay quiet.
- `temp_mC` is CPU temperature in millidegrees Celsius. `rpm` and `pwm_pct` come from the fan controller. `cores_pct` lists CPU usage per core. Zero RPM means a measured stop. Missing fan readings use `na`.
- `pmic_w` sums measured PMIC rails. `core_w` covers VDD_CORE. `pmic_temp_c` measures the power management chip. `pmic_age_s` is the age of the ADC reading. Unavailable, future-dated or older-than-45-second readings show `na` for power and chip temperature.
- In `Adaptive Curve Observe`, divide `trim_at_limit` by `window` to get the share of time at the positive trim limit. `trim_limit_pp` gives the configured limit in percentage points. The existing `warm_saturated` counter applies additional quality, error and trend checks. Only that counter feeds the review flags.
- For medium and high loads, a `T` in `+qual` now includes a separate `+temp` tag. Inside this tag `W` means the window mean failed, `I` means the current reading failed and `WI` means both failed. The signed errors `w` and `i` are in °C relative to target. Decisions use full precision before display rounding.

## Field check

Compare complete 30-minute windows at similar load, target and ambient temperature. Compare RPM at similar PWM and rail power. Record any airflow or room temperature changes separately. Check continuity of learned counters across restart. Keep fan limits, safety overrides, learning thresholds and the curve unchanged during this comparison.
