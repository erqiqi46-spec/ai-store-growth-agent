# Trend Radar Engine 实施说明

已在 `work/trend_radar_engine` 下实现一版可运行 MVP：

- `trend_radar/models.py`：核心数据模型。
- `trend_radar/classifier.py`：内容分类基线实现。
- `trend_radar/scoring.py`：爆款评分系统。
- `trend_radar/trend.py`：趋势计算引擎。
- `trend_radar/recommender.py`：门店推荐算法。
- `trend_radar/ai_insights.py`：结构化 AI 分析输出契约。
- `trend_radar/ingestion.py`：去重与合规脱敏基础能力。
- `schema.sql`：商业化数据库表结构草案。
- `run_demo.py`：演示入口。
- `tests.py`：核心算法测试。

运行方式：

```powershell
python work\trend_radar_engine\run_demo.py
python work\trend_radar_engine\tests.py
```

该实现使用 Python 标准库，无需安装第三方依赖。
