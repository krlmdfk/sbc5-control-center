# SBC5 3.3.10 development candidate

Based on 15–17 December field logs from 3.3.9 (10,000 records, not continuous sampling).

- Keep the existing 126/180-second Steady Bias V2 qualification. Add a parallel 90/180-second candidate diagnostic only, requiring current good quality and the existing temperature/trend criteria. Masking remains independent. No actuator authority.
- Preserve the original 50% single-window curve review. Add an advisory when three consecutive complete 30-minute windows each contain at least 25% qualifying warm saturation. Reset the streak on gaps, target/context changes and ownership reset. No curve writes.
- Earlier corroborated upward forecast lag correction at 2.0 C only with confidence >=85% and MAE <=1.0 C; otherwise retain 2.5 C. Existing corroboration, 1.5 C correction cap, independent baseline, confirmation, and PWM authority remain unchanged.

Log evidence: 0/3095 original V2 readiness records, 18 additional sampled records would meet the alternate time threshold with current eligibility (16 masked); 6/108 curve windows exceed 25%, including a streak of 4. Six logged upward-lag samples appear eligible for earlier response based on reported metrics; not a closed-loop replay. The maximum lag of 8.69 C occurred with low confidence (54%) and high MAE (3.009 C); it must not bypass the quality gate.

No migration, curve edits, or model reset in this development PR. The guarded publication workflow may prepare the unified 3.3.10 field-test prerelease only after CI, strict ZIP preflight and explicit off-device backup acknowledgment; real hardware testing is still required before stable publication. Compare similar load/ambient conditions, thermal error, PWM, acoustic behavior, recovery, gate decisions, and model continuity. Do not claim improved physical accuracy before measurement.

## AI Cooling follow-up
Field log: 76 medium records, 26 marked observation-added, zero with all qualification gates clear. Concurrent blockers: temperature 64, window 48, workload age 48, slope 23, range 13, PWM change 5. Existing dynamic validated pairs rose from 61 to 66. Do not relax direct thresholds based on this evidence.
Correct dynamic-pair invalidation on non-training evaluator ticks and unsafe endpoints. Add a separate 20-second-minimum dynamic observer using existing evaluator calls, with context/gap resets and independent counters; no new polling and no contribution to effective confidence, equilibrium prediction, direct qualification or actuator decisions. New transfer diagnostic dyn2 is observational. Legacy data retained. New observer counters start empty; compare against legacy at equivalent workloads before further changes.

## Field-test acceptance
- Confirm configuration and durable SBC5 state have an off-device backup before installation; retain the published 3.3.9 or 3.3.8 rollback path.
- Check post-upgrade model continuity, PWM limits, fan safety response, AI/TP ownership, and startup/restart recovery. Compare new dyn2 counters and legacy dynamic pairs, V2 candidate versus original readiness, and persistent-review streak under similar loads.
- Do not use the shadow or dynamic observer as actuator input; do not promote the release to stable without hardware validation.
