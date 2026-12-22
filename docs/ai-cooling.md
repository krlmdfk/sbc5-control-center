---
layout: default
title: Raspberry Pi 5 AI Cooling & Adaptive PWM
---

# Raspberry Pi 5 AI Cooling & Adaptive PWM

SBC5 Control Center combines a classical temperature-aware fan controller with a bounded local AI Cooling assist layer.

## Adaptive PWM

The configured `custom1(T)` fan curve remains the control base. Adaptive PWM can apply bounded trim with deadband, anti-windup behavior, confirmation logic and slew limiting.

In Automatic → Balanced, the standard 1% curve adds up to 2 percentage points of PWM above the target. For a 49°C target the full increase applies from 49.5°C to 51°C and ends at 52°C. The saved curve, accepted AI grids and emergency cooling stay unchanged.

W trybie Automatycznym z profilem Zbalansowanym standardowa krzywa 1% zwiększa PWM powyżej celu o maksymalnie 2 p.p. Przy celu 49°C pełna korekta działa od 49,5°C do 51°C i zanika przy 52°C. Zapisana krzywa, zatwierdzone siatki AI i chłodzenie awaryjne pozostają bez zmian.

## AI Cooling

The local AI layer can learn from qualified thermal observations and workload buckets, expose confidence and prediction history, and assist cooling within a limited correction range.

### Medium load / Średnie obciążenie

**EN** In Automatic mode, `+settled[medium]` means a hot start was followed by at least three readings within ±2°C of the target over at least 20 seconds. The spread must stay within 1°C, the absolute trend within 0.6°C/min and the PWM range within 5 percentage points. Gaps over 15 seconds break continuity. Another 20 seconds of stability and the usual 30-second sampling schedule still apply. The forecast keeps the full history.

**PL** W trybie automatycznym `+settled[medium]` oznacza, że po początkowym wzroście temperatury co najmniej trzy pomiary z minimum 20 sekund mieściły się w zakresie ±2°C od celu. Rozrzut temperatury może wynosić do 1°C, tempo zmian do 0,6°C/min, a rozrzut PWM do 5 p.p. Przerwa powyżej 15 sekund przerywa serię. Do nauki potrzeba jeszcze 20 sekund stabilności i nadejścia kolejnego terminu próbkowania co 30 sekund. Prognoza nadal korzysta z całej historii okna.

[Back to SBC5 Control Center](index.md)


## AI Thermal Predictor v2

SBC5 includes a closed-loop-aware Thermal Predictor for +30/+60/+120 second CPU temperature forecasts. Predictor v2 combines trend extrapolation with target anchoring and bounded online bias correction. Its quality gate uses MAE, confidence and validated samples. Shadow Assist is telemetry-only and evaluates a bounded ±2 pp PWM recommendation without changing physical fan output.

The Predictor uses the existing AI runtime cadence; no additional fast polling loop is created.


## Bucket-aware qualified learning / Uczenie jakościowe zależne od bucketa

**EN.** A workload-bucket transition starts a fresh short-term qualification window while learned PWM estimates, counters and confidence history remain persistent. `idle/low` retain strict steady-state gates. `medium/high` permit wider thermal/PWM ripple but still reject fast temperature ramps, wide ranges and unstable workload. Adaptive PWM remains curve-anchored; normal upward slew is +3 pp/cycle, target+5°C permits up to +8 pp/cycle, and target+7°C permits up to +12 pp/cycle. Emergency 100% cooling and kernel handoff remain authoritative; downward slew remains conservative.

**PL.** Zmiana bucketa rozpoczyna świeże krótkie okno kwalifikacji, ale wyuczone estymaty PWM, liczniki i historia confidence pozostają trwałe. `idle/low` zachowują ścisłe kryteria stanu ustalonego. `medium/high` dopuszczają większe tętnienia temperatury/PWM, lecz nadal odrzucają szybkie trendy temperatury, zbyt szeroki zakres i niestabilne obciążenie. Adaptive PWM pozostaje zakotwiczony w krzywej; normalny wzrost to +3 pp/cykl, od target+5°C maks. +8 pp/cykl, a od target+7°C maks. +12 pp/cykl. Awaryjne 100% i przekazanie sterowania kernelowi pozostają nadrzędne; zmniejszanie PWM pozostaje zachowawcze.
