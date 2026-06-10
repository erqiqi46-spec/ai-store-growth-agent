# Trend Radar Engine MVP

This is a runnable MVP implementation of the Trend Radar Engine for AI Store Growth Agent.

It implements:

- compliant ingestion primitives and deduplication
- deterministic baseline content classification
- viral scoring
- trend bucket calculation with smoothing and low-sample protection
- store-specific recommendation ranking
- structured AI insight output contracts
- PostgreSQL-oriented schema
- demo data and tests

## Run

```powershell
python work\trend_radar_engine\run_demo.py
python work\trend_radar_engine\tests.py
```

## Architecture

```text
Data Ingestion
-> Deduplication / Sanitization
-> Content Classification
-> Viral Scoring
-> Trend Calculation
-> Store Recommendation
-> AI Insight Explanation
```

## Production Extension Points

- Replace `RuleBasedContentClassifier` with multimodal model + LLM + human review queue.
- Replace demo data with official API, third-party provider, and user-authorized data connectors.
- Move trend aggregation into ClickHouse/Flink for high-volume workloads.
- Keep the `AIInsightService` output contract stable when replacing deterministic output with LLM calls.
