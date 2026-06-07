# MLB Pitch Mix Shift Detector

An explainable detector for meaningful changes in an MLB pitcher's arsenal
usage. It compares a stable baseline with a recent window, enforces a minimum
sample, and reports only shifts that clear an explicit threshold.

```bash
PYTHONPATH=src python3 -m mlb_pitch_mix_shift_detector
python3 -m pytest
```

See [docs/PRD.md](docs/PRD.md).
