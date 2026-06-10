CREATE TABLE raw_content_items (
  id BIGSERIAL PRIMARY KEY,
  platform TEXT NOT NULL,
  platform_content_id TEXT NOT NULL,
  author_id TEXT NOT NULL,
  author_name TEXT,
  title TEXT,
  caption TEXT,
  hashtags JSONB DEFAULT '[]',
  cover_url TEXT,
  video_url TEXT,
  publish_time TIMESTAMPTZ NOT NULL,
  crawl_time TIMESTAMPTZ NOT NULL DEFAULT now(),
  city TEXT,
  geo_hint TEXT,
  industry_hint TEXT,
  poi_id TEXT,
  poi_name TEXT,
  group_buy_info JSONB,
  raw_json JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE(platform, platform_content_id)
);

CREATE TABLE content_metrics_snapshots (
  id BIGSERIAL PRIMARY KEY,
  content_id TEXT NOT NULL,
  snapshot_time TIMESTAMPTZ NOT NULL,
  view_count BIGINT NOT NULL DEFAULT 0,
  like_count BIGINT NOT NULL DEFAULT 0,
  comment_count BIGINT NOT NULL DEFAULT 0,
  share_count BIGINT NOT NULL DEFAULT 0,
  favorite_count BIGINT NOT NULL DEFAULT 0,
  completion_rate NUMERIC(6, 4),
  group_buy_clicks BIGINT NOT NULL DEFAULT 0,
  lead_signals BIGINT NOT NULL DEFAULT 0,
  UNIQUE(content_id, snapshot_time)
);

CREATE TABLE content_features (
  content_id TEXT PRIMARY KEY,
  asr_text TEXT,
  ocr_text TEXT,
  visual_tags JSONB DEFAULT '[]',
  scene_tags JSONB DEFAULT '[]',
  people_count INTEGER,
  product_tags JSONB DEFAULT '[]',
  emotion_tags JSONB DEFAULT '[]',
  comment_keywords JSONB DEFAULT '[]',
  embedding VECTOR,
  feature_version TEXT NOT NULL DEFAULT 'v1'
);

CREATE TABLE content_classifications (
  content_id TEXT PRIMARY KEY,
  industry TEXT NOT NULL,
  city TEXT NOT NULL,
  primary_category TEXT NOT NULL,
  secondary_category TEXT NOT NULL,
  content_intent TEXT NOT NULL,
  conversion_intent TEXT NOT NULL,
  confidence NUMERIC(5, 4) NOT NULL,
  model_version TEXT NOT NULL DEFAULT 'rules-v1',
  review_status TEXT NOT NULL DEFAULT 'auto'
);

CREATE TABLE viral_scores (
  content_id TEXT PRIMARY KEY,
  viral_score NUMERIC(6, 2) NOT NULL,
  view_score NUMERIC(6, 2) NOT NULL,
  velocity_score NUMERIC(6, 2) NOT NULL,
  engagement_score NUMERIC(6, 2) NOT NULL,
  completion_score NUMERIC(6, 2) NOT NULL,
  comment_quality_score NUMERIC(6, 2) NOT NULL,
  replication_score NUMERIC(6, 2) NOT NULL,
  score_version TEXT NOT NULL DEFAULT 'v1',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE trend_buckets (
  id BIGSERIAL PRIMARY KEY,
  platform TEXT NOT NULL,
  industry TEXT NOT NULL,
  city TEXT NOT NULL,
  category TEXT NOT NULL,
  secondary_category TEXT NOT NULL,
  window_size INTEGER NOT NULL,
  window_start TIMESTAMPTZ NOT NULL,
  window_end TIMESTAMPTZ NOT NULL,
  sample_count INTEGER NOT NULL,
  previous_sample_count INTEGER NOT NULL,
  trend_metric NUMERIC(8, 2) NOT NULL,
  previous_metric NUMERIC(8, 2) NOT NULL,
  growth_rate NUMERIC(10, 4),
  viral_rate NUMERIC(6, 4) NOT NULL,
  engagement_rate NUMERIC(6, 4) NOT NULL,
  trend_score NUMERIC(6, 2) NOT NULL,
  confidence TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE store_profiles (
  store_id TEXT PRIMARY KEY,
  industry TEXT NOT NULL,
  city TEXT NOT NULL,
  district TEXT,
  business_area TEXT,
  avg_order_value NUMERIC(10, 2),
  main_products JSONB DEFAULT '[]',
  target_audience TEXT,
  ip_type TEXT,
  business_goal TEXT,
  platform_accounts JSONB DEFAULT '{}'
);

CREATE TABLE store_recommendations (
  id BIGSERIAL PRIMARY KEY,
  store_id TEXT NOT NULL,
  trend_bucket_id BIGINT,
  recommendation_title TEXT NOT NULL,
  recommendation_reason TEXT NOT NULL,
  shooting_suggestion TEXT NOT NULL,
  target_audience TEXT NOT NULL,
  conversion_action TEXT NOT NULL,
  priority TEXT NOT NULL,
  recommendation_score NUMERIC(6, 2) NOT NULL,
  status TEXT NOT NULL DEFAULT 'new',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE feedback_events (
  id BIGSERIAL PRIMARY KEY,
  store_id TEXT NOT NULL,
  recommendation_id BIGINT,
  event_type TEXT NOT NULL,
  event_time TIMESTAMPTZ NOT NULL DEFAULT now(),
  content_id TEXT,
  published_url TEXT,
  manual_metrics JSONB,
  lead_count INTEGER DEFAULT 0,
  conversion_count INTEGER DEFAULT 0,
  user_rating INTEGER
);

CREATE INDEX idx_raw_content_city_industry ON raw_content_items(city, industry_hint, publish_time);
CREATE INDEX idx_metrics_content_time ON content_metrics_snapshots(content_id, snapshot_time);
CREATE INDEX idx_classification_bucket ON content_classifications(industry, city, primary_category, secondary_category);
CREATE INDEX idx_trend_lookup ON trend_buckets(industry, city, category, window_end DESC);
CREATE INDEX idx_store_recommendations_store ON store_recommendations(store_id, created_at DESC);

CREATE TABLE viral_contents (
  id BIGSERIAL PRIMARY KEY,
  platform VARCHAR(32) NOT NULL,
  platform_content_id VARCHAR(128) NOT NULL,
  author_id VARCHAR(128),
  author_name VARCHAR(255),
  title TEXT,
  caption TEXT,
  hashtags JSONB DEFAULT '[]',
  cover_url TEXT,
  video_url TEXT,
  publish_time TIMESTAMPTZ,
  city VARCHAR(64),
  industry VARCHAR(64),
  poi_name VARCHAR(255),
  duration_seconds INTEGER,
  view_count BIGINT DEFAULT 0,
  like_count BIGINT DEFAULT 0,
  comment_count BIGINT DEFAULT 0,
  share_count BIGINT DEFAULT 0,
  favorite_count BIGINT DEFAULT 0,
  completion_rate NUMERIC(6, 4),
  viral_score NUMERIC(6, 2),
  created_at TIMESTAMPTZ DEFAULT now(),
  UNIQUE(platform, platform_content_id)
);

CREATE TABLE content_transcripts (
  id BIGSERIAL PRIMARY KEY,
  content_id BIGINT REFERENCES viral_contents(id),
  asr_text TEXT,
  ocr_text TEXT,
  opening_text TEXT,
  middle_text TEXT,
  ending_text TEXT,
  language VARCHAR(32) DEFAULT 'zh',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE content_visual_features (
  id BIGSERIAL PRIMARY KEY,
  content_id BIGINT REFERENCES viral_contents(id),
  keyframes JSONB DEFAULT '[]',
  visual_tags JSONB DEFAULT '[]',
  scene_tags JSONB DEFAULT '[]',
  people_count INTEGER,
  product_tags JSONB DEFAULT '[]',
  emotion_tags JSONB DEFAULT '[]',
  cover_text TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE content_comments (
  id BIGSERIAL PRIMARY KEY,
  content_id BIGINT REFERENCES viral_contents(id),
  comment_keywords JSONB DEFAULT '[]',
  high_value_comments JSONB DEFAULT '[]',
  commercial_comment_rate NUMERIC(6, 4),
  question_rate NUMERIC(6, 4),
  sentiment_distribution JSONB DEFAULT '{}',
  conversion_keywords JSONB DEFAULT '[]',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE pattern_extractions (
  id BIGSERIAL PRIMARY KEY,
  content_id BIGINT REFERENCES viral_contents(id),
  topic_pattern VARCHAR(128),
  emotion_pattern VARCHAR(128),
  opening_pattern VARCHAR(128),
  twist_pattern VARCHAR(128),
  ending_pattern VARCHAR(128),
  comment_guide_pattern VARCHAR(128),
  conversion_pattern VARCHAR(128),
  topic_core TEXT,
  hook_text TEXT,
  twist_text TEXT,
  ending_text TEXT,
  comment_guide_text TEXT,
  conversion_action TEXT,
  confidence NUMERIC(6, 4),
  model_version VARCHAR(64),
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE viral_formulas (
  id BIGSERIAL PRIMARY KEY,
  formula_name VARCHAR(255) NOT NULL,
  formula_code VARCHAR(128) UNIQUE NOT NULL,
  industry VARCHAR(64),
  platform VARCHAR(32),
  topic_pattern VARCHAR(128),
  emotion_pattern VARCHAR(128),
  opening_pattern VARCHAR(128),
  twist_pattern VARCHAR(128),
  ending_pattern VARCHAR(128),
  comment_guide_pattern VARCHAR(128),
  conversion_pattern VARCHAR(128),
  formula_description TEXT,
  formula_template JSONB DEFAULT '{}',
  suitable_industries JSONB DEFAULT '[]',
  suitable_goals JSONB DEFAULT '[]',
  risk_notes JSONB DEFAULT '[]',
  sample_content_ids JSONB DEFAULT '[]',
  formula_score NUMERIC(6, 2),
  fatigue_score NUMERIC(6, 2),
  status VARCHAR(32) DEFAULT 'active',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE formula_performance (
  id BIGSERIAL PRIMARY KEY,
  formula_code VARCHAR(128) NOT NULL,
  platform VARCHAR(32),
  industry VARCHAR(64),
  city VARCHAR(64),
  window_start TIMESTAMPTZ,
  window_end TIMESTAMPTZ,
  sample_count INTEGER,
  avg_view_count NUMERIC(14, 2),
  median_view_count NUMERIC(14, 2),
  avg_engagement_rate NUMERIC(8, 4),
  viral_success_rate NUMERIC(8, 4),
  avg_conversion_signal NUMERIC(8, 4),
  formula_score NUMERIC(6, 2),
  fatigue_score NUMERIC(6, 2),
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE store_formula_recommendations (
  id BIGSERIAL PRIMARY KEY,
  store_id VARCHAR(128) NOT NULL,
  formula_code VARCHAR(128) NOT NULL,
  recommendation_score NUMERIC(6, 2),
  recommended_topic TEXT,
  recommended_opening TEXT,
  recommended_twist TEXT,
  recommended_ending TEXT,
  comment_guide TEXT,
  conversion_action TEXT,
  reason TEXT,
  risk_notes JSONB DEFAULT '[]',
  status VARCHAR(32) DEFAULT 'new',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE formula_feedback (
  id BIGSERIAL PRIMARY KEY,
  store_id VARCHAR(128) NOT NULL,
  recommendation_id BIGINT REFERENCES store_formula_recommendations(id),
  formula_code VARCHAR(128) NOT NULL,
  event_type VARCHAR(64),
  published_url TEXT,
  view_count BIGINT DEFAULT 0,
  like_count BIGINT DEFAULT 0,
  comment_count BIGINT DEFAULT 0,
  lead_count INTEGER DEFAULT 0,
  conversion_count INTEGER DEFAULT 0,
  user_rating INTEGER,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_viral_contents_lookup ON viral_contents(platform, industry, city, publish_time);
CREATE INDEX idx_pattern_extractions_patterns ON pattern_extractions(topic_pattern, opening_pattern, conversion_pattern);
CREATE INDEX idx_viral_formulas_lookup ON viral_formulas(industry, platform, formula_score DESC);
CREATE INDEX idx_formula_performance_lookup ON formula_performance(industry, city, window_end DESC);
CREATE INDEX idx_store_formula_recommendations_store ON store_formula_recommendations(store_id, created_at DESC);
