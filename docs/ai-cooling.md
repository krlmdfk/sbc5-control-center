---
layout: default
title: Raspberry Pi 5 AI Cooling & Adaptive PWM
---

# Raspberry Pi 5 AI Cooling & Adaptive PWM

SBC5 Control Center combines a classical temperature-aware fan controller with a bounded local AI Cooling assist layer.

## Adaptive PWM

The configured `custom1(T)` fan curve remains the control base. Adaptive PWM can apply bounded trim with deadband, anti-windup behavior, confirmation logic and slew limiting.

In Automatic → Balanced, the 1% controller adds up to 2 percentage points of PWM on both the standard curve and a valid AI grid. With a 49°C target it adds the full 2 points at 49.5–51°C and returns to the original curve at 52°C. Near the target, a one-point drop immediately after a rise waits one cycle if temperatures are steady. Increases and emergency cooling keep their priority. The stored grid stays unchanged.

Near the target, Balanced can reduce a 3–4 point PWM drop to 2 points per cycle. On the precise 1% curve with a 43% anchor, `balanced_lift=1pp` adds one temporary point when the fan has reached the positive trim limit on the warm side for at least 90 of the last 180 seconds. The extra point drops out as the temperature falls. The saved curve and safety limits stay unchanged.

W trybie automatycznym profil Zbalansowany zwiększa PWM o maksymalnie 2 p.p. na standardowej krzywej i na aktywnej siatce AI z rozdzielczością 1%. Przy celu 49°C pełna korekta działa od 49,5°C do 51°C i zanika przy 52°C. Gdy temperatura blisko celu jest stabilna, sterownik odczekuje jeden cykl przed obniżeniem PWM o 1 p.p. tuż po wzroście. Zwiększenie obrotów i chłodzenie awaryjne zachowują priorytet. Zapisana siatka pozostaje bez zmian.

W pobliżu celu profil Zbalansowany może ograniczyć spadek PWM z 3–4 do 2 p.p. na cykl. Na precyzyjnej krzywej 1% z punktem odniesienia 43% wpis `balanced_lift=1pp` oznacza tymczasowe zwiększenie PWM o 1 p.p. Sterownik może je włączyć, gdy przez co najmniej 90 z ostatnich 180 sekund temperatura przekraczała cel, a korekta osiągała górny limit. Dodatkowa korekta ustępuje przy schładzaniu. Zapisana krzywa i limity bezpieczeństwa pozostają bez zmian.

## AI Cooling

The local AI layer can learn from qualified thermal observations and workload buckets, expose confidence and prediction history, and assist cooling within a limited correction range.

From 3.3.16, the controller computes the final AI result in memory and writes the model once per cycle. If the forecast fails, it saves the base result. An unavailable Home Assistant status mirror does not interrupt the private model update. The learning criteria, temperature target and PWM limits are unchanged.

Od wersji 3.3.16 sterownik oblicza końcowy wynik AI w pamięci i zapisuje model raz na cykl. Przy błędzie prognozy zapisuje wynik bazowy. Niedostępność kopii stanu dla Home Assistanta nie przerywa zapisu modelu w aplikacji. Kryteria uczenia, temperatura docelowa i limity PWM pozostają bez zmian.

### Medium load / Średnie obciążenie

**EN** `+plateau[medium]` In Automatic mode, AI can learn from four or more readings across 30 seconds of stable medium load. The first qualifying sample carries a weight of 0.45. A gap over 15 seconds breaks the series. Temperature must stay within 2°C of the target with a spread of at most 0.75°C. PWM can vary by up to 3 percentage points and CPU load by up to 6. The training schedule stays unchanged.

**PL** `+plateau[medium]` W trybie automatycznym AI może uczyć się już po 30 sekundach stabilnego średniego obciążenia z co najmniej czterech odczytów. Pierwsza tak zakwalifikowana próbka ma wagę 0,45. Przerwa powyżej 15 sekund przerywa serię. Temperatura musi utrzymać się w granicach ±2°C od celu przy rozrzucie do 0,75°C. Rozrzut PWM może wynieść do 3 p.p., a obciążenia CPU do 6 p.p. Harmonogram uczenia pozostaje bez zmian.

**EN** In Automatic mode, `+settled[medium]` means a hot start was followed by at least three readings within ±2°C of the target over at least 20 seconds. The spread must stay within 1°C, the absolute trend within 0.6°C/min and the PWM range within 5 percentage points. Gaps over 15 seconds break continuity. Another 20 seconds of stability and the usual 30-second sampling schedule still apply. The forecast keeps the full history.

**PL** W trybie automatycznym `+settled[medium]` oznacza, że po początkowym wzroście temperatury co najmniej trzy pomiary z minimum 20 sekund mieściły się w zakresie ±2°C od celu. Rozrzut temperatury może wynosić do 1°C, tempo zmian do 0,6°C/min, a rozrzut PWM do 5 p.p. Przerwa powyżej 15 sekund przerywa serię. Do nauki potrzeba jeszcze 20 sekund stabilności i nadejścia kolejnego terminu próbkowania co 30 sekund. Prognoza nadal korzysta z całej historii okna.

### `+burst[medium]` / `+burst[high]`

**EN** In Automatic mode, at least three readings over 20 seconds can capture a short change in CPU load. This updates the transient model at most once per 30 seconds. Only steady observations count toward the direct training threshold.

**PL** W trybie automatycznym co najmniej trzy odczyty z 20 sekund mogą potwierdzić krótką zmianę obciążenia CPU. Model reakcji na zmiany aktualizuje się najwyżej raz na 30 sekund. Do progu nauki bezpośredniej liczą się wyłącznie stabilne obserwacje.

[Back to SBC5 Control Center](index.md)


## AI Thermal Predictor v2

SBC5 includes a closed-loop-aware Thermal Predictor for +30/+60/+120 second CPU temperature forecasts. Predictor v2 combines trend extrapolation with target anchoring and bounded online bias correction. Its quality gate uses MAE, confidence and validated samples. Shadow Assist is telemetry-only and evaluates a bounded ±2 pp PWM recommendation without changing physical fan output.

The Predictor uses the existing AI runtime cadence; no additional fast polling loop is created.


## Bucket-aware qualified learning / Uczenie jakościowe zależne od bucketa

**EN.** A workload-bucket transition starts a fresh short-term qualification window while learned PWM estimates, counters and confidence history remain persistent. `idle/low` retain strict steady-state gates. `medium/high` permit wider thermal/PWM ripple but still reject fast temperature ramps, wide ranges and unstable workload. Adaptive PWM remains curve-anchored; normal upward slew is +3 pp/cycle, target+5°C permits up to +8 pp/cycle, and target+7°C permits up to +12 pp/cycle. Emergency 100% cooling and kernel handoff remain authoritative; downward slew remains conservative.

**PL.** Zmiana bucketa rozpoczyna świeże krótkie okno kwalifikacji, ale wyuczone estymaty PWM, liczniki i historia confidence pozostają trwałe. `idle/low` zachowują ścisłe kryteria stanu ustalonego. `medium/high` dopuszczają większe tętnienia temperatury/PWM, lecz nadal odrzucają szybkie trendy temperatury, zbyt szeroki zakres i niestabilne obciążenie. Adaptive PWM pozostaje zakotwiczony w krzywej; normalny wzrost to +3 pp/cykl, od target+5°C maks. +8 pp/cykl, a od target+7°C maks. +12 pp/cykl. Awaryjne 100% i przekazanie sterowania kernelowi pozostają nadrzędne; zmniejszanie PWM pozostaje zachowawcze.
