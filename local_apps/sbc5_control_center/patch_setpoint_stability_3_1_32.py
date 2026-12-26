#!/usr/bin/env python3
"""Build-time Setpoint Stability patch for SBC5 Control Center 3.1.32.

Applied after the 3.1.29 thermal-control and 3.1.31 Adaptive Trim patches.
It softens near-target trim release, adds a bounded 2-cycle actuator reversal
guard, and improves runtime diagnostics without changing AI Cooling or Thermal
Predictor authority limits.
"""
from __future__ import annotations

import argparse
from pathlib import Path


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one match, found {count}")
    return text.replace(old, new, 1)


def patch(text: str) -> str:
    # Controller only. No changes to the saved grid, kernel trips or PWM array.
    text = replace_once(
        text,
        '          state=$(( s1 + (num + den / 2) / den ))\n',
        '''          # 3.3.14: learned grids move the setpoint away from point 8.
          # Add the temperature-relative ramp before rounding the interpolation.
          local warm_target=0 offset=0 lift=0
          if [[ "$max_state" == 100 && "${COOLING_CONTROL_MODE:-}" == automatic &&
                "${COOLING_AUTO_STYLE:-}" == balanced && "${CUSTOM_CURVE_INDEX:-}" == 1 &&
                "${CUSTOM_RESPONSE_MODE:-}" == precise && "${CUSTOM_TARGET_PWM_PCT:-}" == 43 ]]; then
            if (( ${CUSTOM_AI_GRID_TARGET_MILLI:-0} > 0 )); then
              warm_target="$CUSTOM_AI_GRID_TARGET_MILLI"
            elif [[ ! -s "${AI_GRID_PROFILE_FILE:-}" ]]; then
              warm_target="${CUSTOM_T[8]}"
            fi
            offset=$((temp_milli - warm_target))
            if (( warm_target > 0 && offset > 0 && offset < 3000 )); then
              # Units are thousandths of a percentage point.
              lift=2000
              if (( offset < 500 )); then lift=$((4 * offset)); fi
              if (( offset > 2000 )); then lift=$((2 * (3000 - offset))); fi
            fi
          fi
          state=$(( s1 + (num * 1000 + (lift + 500) * den) / (den * 1000) ))
''',
        "temperature-relative Balanced warm curve",
    )
    text = replace_once(
        text,
        '  local low_count=0 up_count=0 up_hold=0 deadband_count=0 controller_state=-1 base_state=-1 action="hold" writable=false last_logged="" adaptive_write_log_tick=0 adaptive_log_important=false safety_delta=10000 fast_delta=6000\n',
        '  local low_count=0 up_count=0 up_hold=0 deadband_count=0 controller_state=-1 base_state=-1 action="hold" writable=false last_logged="" adaptive_write_log_tick=0 adaptive_log_important=false safety_delta=10000 fast_delta=6000\n'
        '  local last_actuator_direction="none" reversal_hold=0 reversal_guard_cycles=2 reversal_guard_step=1 requested_before_actuator=0 reversal_limit=0\n',
        "actuator reversal guard variables",
    )

    text = replace_once(
        text,
        '    if [ "$controller_state" -lt 0 ] 2>/dev/null; then\n      local kernel_profile_match=true\n',
        '    if [ "$controller_state" -lt 0 ] 2>/dev/null; then\n      local kernel_profile_match=true\n      last_actuator_direction="none"; reversal_hold=0\n',
        "reversal guard reset on ownership entry",
    )

    old_recovery = '''      if [ "$adaptive_trim" -gt 0 ] 2>/dev/null && [ "$error" -le 800 ] 2>/dev/null && [ "$error" -ge -800 ] 2>/dev/null && { [ "$thermal_direction" = "neutral" ] || [ "$thermal_trend_fused_milli" -le -300 ] 2>/dev/null; }; then
        adaptive_trim=$((adaptive_trim - 2)); [ "$adaptive_trim" -lt 0 ] 2>/dev/null && adaptive_trim=0
        action="deadband_trim_recovery_fast"; deadband_count=0
      elif [ "$error" -le $((-trim_sign_threshold)) ] 2>/dev/null && [ "$adaptive_trim" -gt 0 ] 2>/dev/null; then
'''
    new_recovery = '''      # 3.1.32 Setpoint Stability: the 2 pp fast trim release is reserved for
      # the true near-target zone. While still 0.3..0.8 C above target, release
      # at most 1 pp and only when the fused trend already confirms cooling.
      if [ "$adaptive_trim" -gt 0 ] 2>/dev/null && [ "$error" -le 300 ] 2>/dev/null && [ "$error" -ge -800 ] 2>/dev/null && { [ "$thermal_direction" = "neutral" ] || [ "$thermal_trend_fused_milli" -le -300 ] 2>/dev/null; }; then
        adaptive_trim=$((adaptive_trim - 2)); [ "$adaptive_trim" -lt 0 ] 2>/dev/null && adaptive_trim=0
        action="deadband_trim_recovery_fast"; deadband_count=0
      elif [ "$adaptive_trim" -gt 0 ] 2>/dev/null && [ "$error" -gt 300 ] 2>/dev/null && [ "$error" -le 800 ] 2>/dev/null && [ "$thermal_trend_fused_milli" -le -300 ] 2>/dev/null; then
        adaptive_trim=$((adaptive_trim - 1)); [ "$adaptive_trim" -lt 0 ] 2>/dev/null && adaptive_trim=0
        action="deadband_trim_recovery_soft"; deadband_count=0
      elif [ "$adaptive_trim" -gt 0 ] 2>/dev/null && [ "$error" -gt 300 ] 2>/dev/null && [ "$temp_milli" -gt $((target_milli + 300)) ] 2>/dev/null && [ "$thermal_trend_fused_milli" -gt -200 ] 2>/dev/null && [ "$thermal_signal_quality" = "good" ]; then
        # Preserve useful steady-state offset while both raw and conditioned
        # readings are above target, unless a meaningful cooling trend appears.
        # No additional integral gain or change to the configured deadband.
        action="deadband_trim_hold_warm"; deadband_count=0
      elif [ "$error" -le $((-trim_sign_threshold)) ] 2>/dev/null && [ "$adaptive_trim" -gt 0 ] 2>/dev/null; then
'''
    text = replace_once(text, old_recovery, new_recovery, "setpoint trim recovery")

    # 3.3.4: slow, volatile warm-side trim floor; never add a second
    # integrator to Adaptive Trim or expand its configured envelope.
    text = replace_once(
        text,
        '  local last_actuator_direction="none" reversal_hold=0 reversal_guard_cycles=2 reversal_guard_step=1 requested_before_actuator=0 reversal_limit=0\n',
        '  local last_actuator_direction="none" reversal_hold=0 reversal_guard_cycles=2 reversal_guard_step=1 requested_before_actuator=0 reversal_limit=0\n'
        '  local steady_bias=0 steady_since=-1 steady_last_step=-1 steady_last_tick=-1 steady_now=0 effective_trim=0 steady_reason=init steady_elapsed=0 steady_log_tick=-1\n'
        '  local balanced_since=-1 balanced_latched=0 balanced_lift=0\n'
        '  local shadow_history="" shadow_last=-1 shadow_target=-1 shadow_prev_ok=0 shadow_prev_sat=0 shadow_sat=0 shadow_sat_seconds=0 shadow_sat_flag=0 shadow_ok=0 shadow_window=0 shadow_good=0 shadow_ready=false shadow_masked=false shadow_kept="" shadow_segment="" shadow_start=0 shadow_end=0 shadow_flag=0 shadow_cutoff=0 shadow_dt=0 curve_obs_last=-1 curve_obs_target=-1 curve_obs_prev=0 curve_obs_elapsed=0 curve_obs_sat=0 curve_obs_dt=0 curve_obs_ok=0 curve_obs_review=false curve_obs_streak=0 curve_limit_prev=0 curve_limit_elapsed=0 shadow_candidate_ready=false\n',
        "steady bias lifecycle variables",
    )
    text = replace_once(
        text,
        '      last_actuator_direction="none"; reversal_hold=0\n',
        '      last_actuator_direction="none"; reversal_hold=0\n'
        '      steady_bias=0; steady_since=-1; steady_last_step=-1; steady_last_tick=-1\n'
        '      balanced_since=-1; balanced_latched=0; balanced_lift=0\n'
        '      shadow_history=""; shadow_last=-1; shadow_target=-1; shadow_prev_ok=0; shadow_prev_sat=0\n'
        '      curve_obs_last=-1; curve_obs_target=-1; curve_obs_prev=0; curve_obs_elapsed=0; curve_obs_sat=0; curve_obs_review=false; curve_obs_streak=0; curve_limit_elapsed=0; curve_limit_prev=0\n',
        "steady bias ownership reset",
    )
    text = replace_once(
        text,
        '    if [ "$action" = "safety_max" ]; then\n      target_state="$max_state"\n    else\n      target_state=$((curve_state + adaptive_trim))\n',
        '''    # 3.3.4 Steady-State Bias Compensation (monotonic elapsed seconds).
    # Learn a small floor only with sustained, measured warm-side error.
    # No learned AI data is modified; the normal trim remains authoritative.
    steady_now="$SECONDS"
    steady_reason=waiting
    if [ "$steady_last_tick" -lt 0 ] || [ "$steady_now" -lt "$steady_last_tick" ] ||
       [ $((steady_now - steady_last_tick)) -gt $((2 * ADAPTIVE_PWM_INTERVAL_SECONDS + 5)) ]; then
      steady_bias=0; steady_since=-1; steady_last_step=-1
    fi
    steady_last_tick="$steady_now"
    effective_trim="$adaptive_trim"
    if [ "$COOLING_CONTROL_MODE" != "automatic" ] || [ "$reentry_cycle" = "true" ] ||
       [ "$action" = "safety_max" ] || [ "$thermal_signal_quality" != "good" ] ||
       [ "$error" -le 0 ] || [ "$temp_milli" -le "$target_milli" ]; then
      steady_bias=0; steady_since=-1; steady_last_step=-1
      if [ "$COOLING_CONTROL_MODE" != "automatic" ]; then steady_reason=mode
      elif [ "$reentry_cycle" = "true" ]; then steady_reason=reentry
      elif [ "$action" = "safety_max" ]; then steady_reason=safety
      elif [ "$thermal_signal_quality" != "good" ]; then steady_reason=quality
      else steady_reason=at_or_below_target; fi
    elif [ "$error" -ge 800 ] && [ "$error" -lt 2000 ] &&
         [ "$temp_milli" -ge $((target_milli + 800)) ] &&
         [ "$thermal_trend_fused_milli" -ge -200 ] &&
         [ "$thermal_trend_fused_milli" -le 200 ]; then
      steady_reason=qualifying
      if [ "$steady_since" -lt 0 ]; then
        steady_since="$steady_now"; steady_last_step="$steady_now"
      elif [ $((steady_now - steady_since)) -ge 120 ] &&
           [ $((steady_now - steady_last_step)) -ge 60 ]; then
        [ "$steady_bias" -lt 4 ] && steady_bias=$((steady_bias + 1))
        steady_last_step="$steady_now"
      fi
      if [ "$steady_bias" -ge 4 ]; then steady_reason=ceiling
      elif [ "$steady_bias" -gt 0 ]; then steady_reason=qualified; fi
    else
      if [ "$error" -ge 2000 ]; then steady_reason=large_error
      elif [ "$error" -lt 800 ] || [ "$temp_milli" -lt $((target_milli + 800)) ]; then steady_reason=small_error
      else steady_reason=trend; fi
      steady_since=-1
      if [ "$steady_last_step" -lt 0 ]; then steady_last_step="$steady_now"; fi
      if [ $((steady_now - steady_last_step)) -ge 30 ]; then
        [ "$steady_bias" -gt 0 ] && steady_bias=$((steady_bias - 1))
        steady_last_step="$steady_now"
      fi
    fi
    # Apply only on the warm side with no significant cooling trend.
    # A floor, not an additive offset: max(normal trim, learned floor).
    if [ "$error" -gt 300 ] && [ "$error" -lt 2000 ] &&
       [ "$temp_milli" -gt $((target_milli + 300)) ] &&
       [ "$thermal_trend_fused_milli" -ge -200 ] &&
       [ "$thermal_trend_fused_milli" -le 200 ] &&
       [ "$steady_bias" -gt "$effective_trim" ] && [ "$steady_bias" -gt 0 ]; then
      effective_trim="$steady_bias"
      [ "$effective_trim" -gt "$adaptive_trim_limit" ] && effective_trim="$adaptive_trim_limit"
      action="${action}_steady_bias_${effective_trim}"
    fi
    # 3.3.6: shadow-only, time-weighted 180 s rolling qualification.
    # This block never writes desired, effective_trim, adaptive_trim or AI state.
    # Account for the previous sample over its elapsed interval, without
    # crediting gaps or mixing targets. Poor-quality samples count as failures.
    shadow_window=0; shadow_good=0; shadow_ok=0; shadow_sat=0; shadow_sat_seconds=0
    shadow_ready=false; shadow_masked=false; shadow_candidate_ready=false
    if [ "$COOLING_CONTROL_MODE" != "automatic" ] || [ "$reentry_cycle" = "true" ] ||
       [ "$action" = "safety_max" ]; then
      shadow_history=""; shadow_last=-1; shadow_target=-1; shadow_prev_ok=0; shadow_prev_sat=0
    else
      if [ "$shadow_last" -lt 0 ] || [ "$steady_now" -lt "$shadow_last" ] ||
         [ $((steady_now - shadow_last)) -gt $((2 * ADAPTIVE_PWM_INTERVAL_SECONDS + 5)) ] ||
         [ "$shadow_target" -ne "$target_milli" ]; then
        shadow_history=""; shadow_last=-1; shadow_prev_ok=0; shadow_prev_sat=0
      fi
      if [ "$shadow_last" -ge 0 ] && [ "$steady_now" -gt "$shadow_last" ]; then
        shadow_history="$shadow_history $shadow_last:$steady_now:$shadow_prev_ok:$shadow_prev_sat"
      fi
      shadow_cutoff=$((steady_now - 180))
      shadow_kept=""
      for shadow_segment in $shadow_history; do
        IFS=: read -r shadow_start shadow_end shadow_flag shadow_sat_flag <<< "$shadow_segment"
        if [ "$shadow_end" -gt "$shadow_cutoff" ]; then
          [ "$shadow_start" -lt "$shadow_cutoff" ] && shadow_start="$shadow_cutoff"
          shadow_dt=$((shadow_end - shadow_start))
          shadow_window=$((shadow_window + shadow_dt))
          shadow_good=$((shadow_good + shadow_dt * shadow_flag))
          shadow_sat_seconds=$((shadow_sat_seconds + shadow_dt * shadow_sat_flag))
          shadow_kept="$shadow_kept $shadow_start:$shadow_end:$shadow_flag:$shadow_sat_flag"
        fi
      done
      shadow_history="$shadow_kept"
      if [ "$thermal_signal_quality" = "good" ] &&
         [ "$error" -ge 800 ] && [ "$error" -lt 2000 ] &&
         [ "$temp_milli" -ge $((target_milli + 800)) ] &&
         [ "$thermal_trend_fused_milli" -ge -400 ] &&
         [ "$thermal_trend_fused_milli" -le 400 ]; then
        shadow_ok=1
      fi
      if [ "$shadow_window" -ge 180 ] && [ "$shadow_good" -ge 126 ] &&
         [ "$shadow_ok" -eq 1 ]; then
        shadow_ready=true
      fi
      # 3.3.10: parallel shadow threshold; never changes the existing readiness or trim.
      if [ "$shadow_window" -ge 180 ] && [ "$shadow_good" -ge 90 ] &&
         [ "$shadow_ok" -eq 1 ]; then
        shadow_candidate_ready=true
      fi
      if [ "$adaptive_trim_limit" -le 0 ] ||
         [ "$effective_trim" -ge 4 ] ||
         [ "$effective_trim" -ge "$adaptive_trim_limit" ]; then
        shadow_masked=true
      fi
      # Saturation telemetry: distinguish a masked floor from a trim already
      # at its configured positive limit while a measured warm error persists.
      if [ "$adaptive_trim_limit" -gt 0 ] &&
         [ "$adaptive_trim" -ge "$adaptive_trim_limit" ] &&
         [ "$thermal_signal_quality" = "good" ] &&
         [ "$error" -ge 800 ] &&
         [ "$temp_milli" -ge $((target_milli + 800)) ]; then
        shadow_sat=1
      fi
      shadow_last="$steady_now"; shadow_target="$target_milli"; shadow_prev_ok="$shadow_ok"; shadow_prev_sat="$shadow_sat"
    fi
    # 3.3.7: advisory-only curve review, fixed non-overlapping >=30 min windows.
    # No mutation of curve, trim, action, desired PWM, or persisted AI state.
    # Only good-quality, near-target warm saturation contributes evidence.
    curve_obs_ok=0
    if [ "$COOLING_CONTROL_MODE" != "automatic" ] || [ "$reentry_cycle" = "true" ] ||
       [ "$action" = "safety_max" ]; then
      curve_obs_last=-1; curve_obs_target=-1; curve_obs_prev=0
      curve_obs_elapsed=0; curve_obs_sat=0; curve_obs_review=false; curve_obs_streak=0; curve_limit_elapsed=0; curve_limit_prev=0
    else
      if [ "$curve_obs_last" -lt 0 ] || [ "$steady_now" -lt "$curve_obs_last" ] ||
         [ $((steady_now - curve_obs_last)) -gt $((2 * ADAPTIVE_PWM_INTERVAL_SECONDS + 5)) ] ||
         [ "$curve_obs_target" -ne "$target_milli" ]; then
        curve_obs_last=-1; curve_obs_prev=0; curve_obs_elapsed=0; curve_obs_sat=0
        curve_obs_review=false; curve_obs_streak=0; curve_limit_elapsed=0; curve_limit_prev=0
      fi
      if [ "$curve_obs_last" -ge 0 ]; then
        curve_obs_dt=$((steady_now - curve_obs_last))
        curve_obs_elapsed=$((curve_obs_elapsed + curve_obs_dt))
        curve_obs_sat=$((curve_obs_sat + curve_obs_dt * curve_obs_prev))
        # Count actual positive trim saturation independently of review eligibility.
        curve_limit_elapsed=$((curve_limit_elapsed + curve_obs_dt * curve_limit_prev))
      fi
      if [ "$shadow_sat" -eq 1 ] && [ "$error" -lt 2000 ] &&
         [ "$temp_milli" -lt $((target_milli + 2000)) ] &&
         [ "$thermal_trend_fused_milli" -ge -400 ] &&
         [ "$thermal_trend_fused_milli" -le 400 ]; then
        curve_obs_ok=1
      fi
      if [ "$curve_obs_elapsed" -ge 1800 ]; then
        curve_obs_review=false
        if [ $((2 * curve_obs_sat)) -ge "$curve_obs_elapsed" ]; then
          curve_obs_review=true
        fi
        # 3.3.10: persistent advisory from three consecutive >=25% windows.
        # Preserve the original single-window 50% review and never write the curve.
        if [ $((4 * curve_obs_sat)) -ge "$curve_obs_elapsed" ]; then
          [ "$curve_obs_streak" -lt 3 ] && curve_obs_streak=$((curve_obs_streak + 1))
        else
          curve_obs_streak=0
        fi
        curve_obs_persistent=false
        [ "$curve_obs_streak" -ge 3 ] && curve_obs_persistent=true
        log "Adaptive Curve Observe: mode=observe_only window=${curve_obs_elapsed}s warm_saturated=${curve_obs_sat}s review=${curve_obs_review} target=${target_milli}mC; no_curve_write=true. persistent_review=${curve_obs_persistent} persistent_windows=${curve_obs_streak}/3. trim_at_limit=${curve_limit_elapsed}s trim_limit_pp=${adaptive_trim_limit}."
        curve_obs_elapsed=0; curve_obs_sat=0; curve_limit_elapsed=0
      fi
      curve_limit_prev=0
      if [ "$adaptive_trim_limit" -gt 0 ] && [ "$adaptive_trim" -ge "$adaptive_trim_limit" ]; then
        curve_limit_prev=1
      fi
      curve_obs_last="$steady_now"; curve_obs_target="$target_milli"; curve_obs_prev="$curve_obs_ok"
    fi
    # 3.3.9: explain shadow readiness without changing the existing gates.
    # Masking is orthogonal to readiness; report the gate that failed first.
    shadow_blocker=ready
    if [ "$COOLING_CONTROL_MODE" != "automatic" ] || [ "$reentry_cycle" = "true" ] ||
       [ "$action" = "safety_max" ]; then
      shadow_blocker=context
    elif [ "$shadow_window" -lt 180 ]; then shadow_blocker=window
    elif [ "$thermal_signal_quality" != "good" ]; then shadow_blocker=quality
    elif [ "$error" -lt 800 ] || [ "$error" -ge 2000 ] ||
         [ "$temp_milli" -lt $((target_milli + 800)) ]; then shadow_blocker=temperature
    elif [ "$thermal_trend_fused_milli" -lt -400 ] ||
         [ "$thermal_trend_fused_milli" -gt 400 ]; then shadow_blocker=trend
    elif [ "$shadow_good" -lt 126 ]; then shadow_blocker=history
    fi
    # 3.3.15: one volatile point of baseline support. Read the measured
    # saturation history, not the advisory review flags. Do not write the
    # curve, modify the trim integrator or move the final actuator limits.
    balanced_lift=0
    if [[ "$COOLING_CONTROL_MODE" != automatic || "${COOLING_AUTO_STYLE:-}" != balanced ||
          "${CUSTOM_CURVE_INDEX:-}" != 1 || "${CUSTOM_RESPONSE_MODE:-}" != precise ||
          "${CUSTOM_TARGET_PWM_PCT:-}" != 43 || "${max_state:-}" != 100 ||
          "$reentry_cycle" == true || "$action" == safety_max ]] ||
       (( shadow_window == 0 || adaptive_trim_limit <= 0 )); then
      balanced_since=-1; balanced_latched=0
    else
      if (( balanced_since < 0 )); then balanced_since=$steady_now; fi
      if (( shadow_window >= 180 && steady_now - balanced_since >= 180 &&
            shadow_sat_seconds >= 90 && shadow_sat == 1 )); then
        balanced_latched=1
      elif (( shadow_sat_seconds < 45 || adaptive_trim <= 0 || error <= 0 )); then
        balanced_latched=0
      fi
      if [[ "$thermal_signal_quality" == good && "${thermal_trend_fused_milli:-}" =~ ^-?[0-9]+$ ]] &&
         (( balanced_latched && adaptive_trim >= adaptive_trim_limit - 2 &&
            error >= 800 && error < 3000 && temp_milli >= target_milli + 800 &&
            temp_milli < target_milli + 3000 && thermal_trend_fused_milli >= -400 &&
            thermal_trend_fused_milli <= 1000 )); then
        balanced_lift=1
      fi
    fi
    # 3.3.5: observe qualification even if PWM is unchanged or normal trim masks the floor.
    steady_elapsed=0
    [ "$steady_since" -ge 0 ] && steady_elapsed=$((steady_now - steady_since))
    if [ "$steady_log_tick" -lt 0 ] || [ "$steady_now" -lt "$steady_log_tick" ] ||
       [ $((steady_now - steady_log_tick)) -ge 60 ]; then
      log "Steady Bias: floor=${steady_bias}pp base=${adaptive_trim}pp effective=${effective_trim}pp qualified=${steady_elapsed}s reason=${steady_reason}; error=${error}mC trend=${thermal_trend_fused_milli}mC/min quality=${thermal_signal_quality}; v2_window=${shadow_window}s v2_good=${shadow_good}s v2_ready=${shadow_ready} v2_masked=${shadow_masked} v2_sat=${shadow_sat} v2_sat_seconds=${shadow_sat_seconds}s curve_window=${curve_obs_elapsed}s curve_warm_sat=${curve_obs_sat}s curve_review=${curve_obs_review} v2_blocker=${shadow_blocker}. v2_candidate_ready=${shadow_candidate_ready} v2_candidate_min=90s balanced_lift=${balanced_lift}pp."
      steady_log_tick="$steady_now"
    fi
    if [ "$action" = "safety_max" ]; then
      target_state="$max_state"
    else
      target_state=$((curve_state + effective_trim))
      target_state=$((target_state + balanced_lift))
''',
        "bounded steady-state bias floor",
    )

    marker = '''    # v2.6.9 final actuator guard. AI Assist may nudge the classic target, but
'''
    text = replace_once(
        text,
        marker,
        '    requested_before_actuator="$desired"\n\n' + marker,
        "pre-actuator request capture",
    )

    old_guard_tail = '''      if [ "$desired" -gt $((controller_state + step_up)) ] 2>/dev/null; then
        desired=$((controller_state + step_up)); action="${action}_slew_up"
      elif [ "$desired" -lt $((controller_state - step_down)) ] 2>/dev/null; then
        desired=$((controller_state - step_down)); action="${action}_slew_down"
      fi
      [ "$desired" -lt "$min_run_floor" ] 2>/dev/null && desired="$min_run_floor"
      [ "$desired" -gt "$max_state" ] 2>/dev/null && desired="$max_state"
'''
    new_guard_tail = '''      if [ "$desired" -gt $((controller_state + step_up)) ] 2>/dev/null; then
        desired=$((controller_state + step_up)); action="${action}_slew_up"
      elif [ "$desired" -lt $((controller_state - step_down)) ] 2>/dev/null; then
        desired=$((controller_state - step_down)); action="${action}_slew_down"
      fi

      # 3.3.15: soften ordinary small drops near target only. The original
      # release rate wins during cooldown, safety recovery or a tighter cap.
      if [[ "$COOLING_CONTROL_MODE" == automatic && "${COOLING_AUTO_STYLE:-}" == balanced &&
            "$reentry_cycle" != true && "${thermal_signal_quality:-}" == good &&
            "${critical_acoustic_recover:-false}" != true &&
            "${thermal_trend_fused_milli:-}" =~ ^-?[0-9]+$ ]] &&
         (( max_state == 100 && current == controller_state &&
            controller_state <= final_high && controller_state <= acoustic_ceiling &&
            before_slew >= controller_state - 4 && desired < controller_state - 2 &&
            error >= -250 && error < 2000 && temp_milli >= target_milli - 250 &&
            temp_milli < target_milli + 2000 && thermal_trend_fused_milli >= -1000 &&
            thermal_trend_fused_milli <= 1000 )); then
        desired=$((controller_state - 2)); action="${action}_balanced_release"
      fi

      # 3.1.32 Actuator Reversal Guard: for two controller cycles after a
      # physical PWM movement, an opposite-direction request near the target is
      # limited to 1 pp. A genuine >=2 C error bypasses the guard, and safety_max
      # never enters this block at all.
      if [ "$reversal_hold" -gt 0 ] 2>/dev/null; then
        if [ "$last_actuator_direction" = "up" ] && [ "$desired" -lt "$controller_state" ] 2>/dev/null && [ "$error" -gt -2000 ] 2>/dev/null; then
          # 3.3.14: debounce only a one-point drop on the first tick
          # after a rise. Never delay a rise, cap, re-entry or a larger drop.
          if [[ "$COOLING_CONTROL_MODE" == automatic && "${COOLING_AUTO_STYLE:-}" == balanced &&
                "$reentry_cycle" != true && "${thermal_signal_quality:-}" == good &&
                "${critical_acoustic_recover:-false}" != true &&
                "${thermal_trend_fused_milli:-}" =~ ^-?[0-9]+$ ]] &&
             (( reversal_hold == reversal_guard_cycles && current == controller_state &&
                before_slew == controller_state - 1 && controller_state <= final_high &&
                controller_state <= acoustic_ceiling && error >= -750 && error < 2000 &&
                temp_milli >= target_milli - 750 && temp_milli < target_milli + 2000 &&
                thermal_trend_fused_milli >= -400 && thermal_trend_fused_milli <= 400 )); then
            desired="$controller_state"; action="${action}_hold_one_drop"
          fi
          reversal_limit=$((controller_state - reversal_guard_step))
          if [ "$desired" -lt "$reversal_limit" ] 2>/dev/null; then desired="$reversal_limit"; action="${action}_reversal_guard"; fi
        elif [ "$last_actuator_direction" = "down" ] && [ "$desired" -gt "$controller_state" ] 2>/dev/null && [ "$error" -lt 2000 ] 2>/dev/null; then
          reversal_limit=$((controller_state + reversal_guard_step))
          if [ "$desired" -gt "$reversal_limit" ] 2>/dev/null; then desired="$reversal_limit"; action="${action}_reversal_guard"; fi
        fi
        reversal_hold=$((reversal_hold - 1))
      fi
      [ "$desired" -lt "$min_run_floor" ] 2>/dev/null && desired="$min_run_floor"
      [ "$desired" -gt "$max_state" ] 2>/dev/null && desired="$max_state"
'''
    text = replace_once(text, old_guard_tail, new_guard_tail, "bounded actuator reversal guard")

    old_success = '''        if [ "$actual_after" -eq "$desired" ] 2>/dev/null; then
          controller_state="$desired"
          adaptive_write_log_tick=$((adaptive_write_log_tick + 1))
'''
    new_success = '''        if [ "$actual_after" -eq "$desired" ] 2>/dev/null; then
          if [ "$desired" -gt "$current" ] 2>/dev/null; then
            last_actuator_direction="up"; reversal_hold="$reversal_guard_cycles"
          elif [ "$desired" -lt "$current" ] 2>/dev/null; then
            last_actuator_direction="down"; reversal_hold="$reversal_guard_cycles"
          fi
          controller_state="$desired"
          adaptive_write_log_tick=$((adaptive_write_log_tick + 1))
'''
    text = replace_once(text, old_success, new_success, "reversal history update")

    old_log = '              log "Adaptive PWM: T_raw=$(millideg_to_c_1dp "$temp_milli")°C T_control=$(millideg_to_c_1dp "$temp_control_milli")°C target=${CURVE1_TARGET_C}°C trend30=${thermal_trend_30}C/min trend120=${thermal_trend_120}C/min trendF=${thermal_trend_fused}C/min direction=${thermal_direction}; curve=${curve_state}% trim=${adaptive_trim}pp controller ${current}->${desired}/${max_state} (${action}); owner=adaptive."\n'
    new_log = '              log "Adaptive PWM: T_raw=$(millideg_to_c_1dp "$temp_milli")°C T_control=$(millideg_to_c_1dp "$temp_control_milli")°C target=${CURVE1_TARGET_C}°C trend30=${thermal_trend_30}C/min trend120=${thermal_trend_120}C/min trendF=${thermal_trend_fused}C/min direction=${thermal_direction}; curve=${curve_state}% trim=${adaptive_trim}pp physical=${current}->${actual_after}/${max_state} request=${requested_before_actuator}% applied=${desired}% reversal=${last_actuator_direction}/${reversal_hold} (${action}); owner=adaptive."\n'
    text = replace_once(text, old_log, new_log, "physical PWM diagnostics")

    old_tp_log = '            log "Thermal Predictor: mode=${tp_mode}; F30=${tp_f30}C F60=${tp_f60}C F120=${tp_f120}C; confidence=${tp_conf}%; MAE_avg=${tp_mae}C; weighted=${tp_weighted}C error=${tp_error}C; weights=${tp_weights}; gain=${tp_gain}; accepted/rejected=${tp_accepted}/${tp_rejected}; AI_corr=${ai_correction}pp; TP_req=${tp_req}pp; TP_applied=${tp_applied}pp; gate=${tp_gate_mode:-observe}/${tp_gate_reason:-unknown}; decision=${tp_decision_reason:-near_target}; guard=${ai_reason}."\n'
    new_tp_log = '''            local tp_log_reason="${tp_decision_reason:-near_target}"
            case "$tp_log_reason" in
              hot_forecast_unconfirmed) tp_log_reason="hot_forecast_confirmation_rejected" ;;
              cool_forecast_unconfirmed) tp_log_reason="cool_forecast_confirmation_rejected" ;;
            esac
            log "Thermal Predictor: mode=${tp_mode}; F30=${tp_f30}C F60=${tp_f60}C F120=${tp_f120}C; confidence=${tp_conf}%; MAE_avg=${tp_mae}C; weighted=${tp_weighted}C raw_weighted=${tp_weighted_raw}C filter_lag=${tp_filter_lag}C error=${tp_error}C; weights=${tp_weights}; gain=${tp_gain}; accepted/rejected=${tp_accepted}/${tp_rejected}; AI_corr=${ai_correction}pp; TP_req=${tp_req}pp; TP_applied=${tp_applied}pp; gate=${tp_gate_mode:-observe}/${tp_gate_reason:-unknown}; decision=${tp_log_reason}; guard=${ai_reason}."
'''
    # 3.3.5: extend the reader, keeping all 41 original columns intact.
    text = replace_once(
        text, 'tp_weighted_raw="" tp_filter_lag=""',
        'tp_weighted_raw="" tp_filter_lag="" tp_lag_attack="" tp_lag_confirmed="" tp_ema_baseline=""',
        "forecast attack local diagnostics",
    )
    text = replace_once(
        text, 'tp_decision_reason tp_weighted_raw tp_filter_lag <<< "$ai_result"',
        'tp_decision_reason tp_weighted_raw tp_filter_lag tp_lag_attack tp_lag_confirmed tp_ema_baseline <<< "$ai_result"',
        "append-only forecast attack TSV reader",
    )
    new_tp_log = new_tp_log.replace(
        'guard=${ai_reason}."',
        'guard=${ai_reason}; lag_attack=${tp_lag_attack:-unknown}C lag_confirmed=${tp_lag_confirmed:-unknown} ema_baseline=${tp_ema_baseline:-unknown}C."',
        1,
    )
    text = replace_once(text, old_tp_log, new_tp_log, "thermal predictor diagnostic reason")

    text = replace_once(
        text,
        'anti_windup=trend-aware + near-target fast recovery; down_confirm=',
        'anti_windup=trend-aware + graded near-target recovery; reversal_guard=2 cycles/1pp near target; down_confirm=',
        "startup setpoint stability diagnostics",
    )
    return text


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    args = parser.parse_args()
    path = Path(args.path)
    original = path.read_text(encoding="utf-8")
    path.write_text(patch(original), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
