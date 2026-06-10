# AI网感引擎实施说明

已在 `work/trend_radar_engine` 中基于 Trend Radar Engine 扩展出 AI Viral Sense Engine MVP。

## 已实现模块

- `trend_radar/viral_models.py`：爆款内容、转写、视觉特征、评论分析、模式提取、公式、推荐、反馈数据模型。
- `trend_radar/pattern_taxonomy.py`：七大模式标签体系。
- `trend_radar/pattern_extractor.py`：规则基线模式提取器。
- `trend_radar/formula_generator.py`：爆款公式生成器。
- `trend_radar/formula_scoring.py`：公式评分、疲劳度、表现计算。
- `trend_radar/formula_recommender.py`：门店公式推荐器。
- `trend_radar/viral_sense_demo.py`：端到端演示。
- `viral_sense_tests.py`：核心测试。
- `schema.sql`：已追加公式库相关数据库表。

## 运行方式

```powershell
python work\trend_radar_engine\run_viral_sense_demo.py
python work\trend_radar_engine\viral_sense_tests.py
python work\trend_radar_engine\run_demo.py
python work\trend_radar_engine\tests.py
```

## MVP链路

```text
爆款样本输入
-> 七大模式提取
-> 公式聚合
-> 公式评分
-> 门店适配排序
-> 输出今日可拍公式
```

## 生产化建议

- 将 `PatternExtractor` 的规则基线替换为 ASR + OCR + 关键帧 + 多模态 LLM。
- 将内存 demo 数据替换为官方 API、授权数据和第三方合规数据。
- 将公式表现写入 PostgreSQL/ClickHouse，支持按平台、行业、城市、时间窗口查询。
- 将 `FormulaRecommender` 包装为 API：`GET /api/stores/{store_id}/viral-formula-recommendations`。
