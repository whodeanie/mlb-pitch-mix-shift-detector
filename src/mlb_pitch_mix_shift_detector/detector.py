from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class PitchWindow:
    pitcher: str
    pitches: int
    usage: Dict[str, float]


@dataclass(frozen=True)
class PitchShift:
    pitch_type: str
    baseline_usage: float
    recent_usage: float
    delta: float


@dataclass(frozen=True)
class PitchShiftReport:
    pitcher: str
    decision: str
    shifts: List[PitchShift]
    reasons: List[str]


def detect_shifts(
    baseline: PitchWindow,
    recent: PitchWindow,
    min_recent_pitches: int = 50,
    delta_threshold: float = 0.08,
) -> PitchShiftReport:
    if baseline.pitcher != recent.pitcher:
        raise ValueError("Pitch windows must belong to the same pitcher")
    if recent.pitches < min_recent_pitches:
        return PitchShiftReport(
            pitcher=recent.pitcher,
            decision="insufficient_sample",
            shifts=[],
            reasons=["recent_pitch_sample_too_small"],
        )

    pitch_types = sorted(set(baseline.usage) | set(recent.usage))
    shifts = []
    for pitch_type in pitch_types:
        base = baseline.usage.get(pitch_type, 0.0)
        fresh = recent.usage.get(pitch_type, 0.0)
        delta = round(fresh - base, 3)
        if abs(delta) >= delta_threshold:
            shifts.append(PitchShift(pitch_type, base, fresh, delta))

    shifts.sort(key=lambda shift: (-abs(shift.delta), shift.pitch_type))
    decision = "meaningful_shift" if shifts else "stable"
    reasons = ["usage_delta_exceeds_threshold"] if shifts else ["no_usage_delta_exceeds_threshold"]
    return PitchShiftReport(recent.pitcher, decision, shifts, reasons)
