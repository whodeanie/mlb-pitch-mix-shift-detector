# MLB Pitch Mix Shift Detector PRD

## Product

A detection service that alerts analysts when a pitcher appears to be changing
his arsenal usage enough to deserve review.

## Problem

Pitch usage changes can signal a new strategy, injury adaptation, or matchup
plan, but tiny recent samples generate noisy false alarms.

## Goals

- Compare recent pitch usage with a stable baseline.
- Require a minimum recent sample before alerting.
- Rank shifts by absolute usage change.
- Expose thresholds and reasons with every decision.

## Architecture

```mermaid
flowchart LR
  A[Baseline pitch window] --> C[Usage comparator]
  B[Recent pitch window] --> C
  C --> D[Sample policy]
  D --> E[Ranked shift report]
```

## Success Criteria

- Small samples return `insufficient_sample`.
- Meaningful shifts are ranked and explainable.
- Stable usage does not create alerts.
