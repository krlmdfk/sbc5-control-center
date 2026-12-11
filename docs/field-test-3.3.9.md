# SBC5 3.3.9 — field-test candidate / kandydat do testów

EN: Fast-path warming now takes precedence over the optional acoustic ceiling when the fused temperature trend is at least +1 C/min, the existing target-relative fast path is active, and signal quality is good or transient. Existing critical hysteresis, absolute protection, slew limits, ownership and recovery remain unchanged. AI log deduplication uses the same key on comparison and assignment. Steady Bias V2 now reports the first readiness blocker; its shadow-only authority and existing thresholds remain unchanged.

PL: Potwierdzone nagrzewanie na szybkiej ścieżce ma priorytet nad opcjonalnym limitem akustycznym przy trendzie co najmniej +1°C/min oraz dobrej lub przejściowej jakości sygnału. Dotychczasowa histereza krytyczna, ochrona bezwzględna, ograniczenia szybkości PWM, własność sterowania i odzyskiwanie pozostają bez zmian. Ujednolicono klucz deduplikacji logów AI. Steady Bias V2 raportuje pierwszą przyczynę braku gotowości; pozostaje wyłącznie obserwacyjny.

## Validation / Walidacja

- Offline regression: warming and cooling trends; manual mode, reentry and emergency behavior; AI log state changes, keepalive and learning milestones; shadow readiness diagnostics.
- Hardware acceptance: compare equivalent workload and ambient conditions against 3.3.8; record target error, PWM, acoustic behavior, recovery, model continuity and update/rollback.
- No reset of learned AI or changes to saved user curves.
- No claim of hardware validation, lower MAE, expanded AI coverage or improved setpoint accuracy before measurement.
- Release only after the repository's explicit release checks; field-test requires verified off-device backups and acknowledgement.
