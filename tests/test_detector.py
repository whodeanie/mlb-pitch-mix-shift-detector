from mlb_pitch_mix_shift_detector import PitchWindow, detect_shifts


def test_detects_meaningful_pitch_usage_shift():
    baseline = PitchWindow("Paul Skenes", 500, {"four_seam": 0.48, "sweeper": 0.18, "changeup": 0.10})
    recent = PitchWindow("Paul Skenes", 120, {"four_seam": 0.35, "sweeper": 0.31, "changeup": 0.11})
    report = detect_shifts(baseline, recent)
    assert report.decision == "meaningful_shift"
    assert report.shifts[0].pitch_type == "four_seam"
    assert report.shifts[0].delta == -0.13


def test_ignores_small_usage_changes():
    baseline = PitchWindow("Pitcher", 500, {"four_seam": 0.48})
    recent = PitchWindow("Pitcher", 120, {"four_seam": 0.45})
    assert detect_shifts(baseline, recent).decision == "stable"


def test_small_recent_sample_is_insufficient():
    baseline = PitchWindow("Pitcher", 500, {"four_seam": 0.48})
    recent = PitchWindow("Pitcher", 20, {"four_seam": 0.20})
    assert detect_shifts(baseline, recent).decision == "insufficient_sample"
