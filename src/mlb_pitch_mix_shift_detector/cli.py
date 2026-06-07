from .detector import PitchWindow, detect_shifts


def main() -> int:
    baseline = PitchWindow("Paul Skenes", 500, {"four_seam": 0.48, "sweeper": 0.18})
    recent = PitchWindow("Paul Skenes", 120, {"four_seam": 0.35, "sweeper": 0.31})
    print(detect_shifts(baseline, recent))
    return 0
