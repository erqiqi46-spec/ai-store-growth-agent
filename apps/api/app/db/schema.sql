CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE tenants (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  plan TEXT NOT NULL DEFAULT 'free',
  status TEXT NOT NULL DEFAULT 'active',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE users (
  id TEXT PRIMARY KEY,
  tenant_id TEXT REFERENCES tenants(id),
  email TEXT UNIQUE,
  phone TEXT,
  password_hash TEXT,
  name TEXT,
  role TEXT NOT NULL DEFAULT 'owner',
  status TEXT NOT NULL DEFAULT 'active',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE stores (
  id TEXT PRIMARY KEY,
  tenant_id TEXT REFERENCES tenants(id),
  name TEXT NOT NULL,
  industry TEXT NOT NULL,
  city TEXT NOT NULL,
  district TEXT,
  address TEXT,
  business_area TEXT,
  avg_order_value NUMERIC(10,2),
  main_products JSONB DEFAULT '[]',
  target_audience TEXT,
  business_goal TEXT,
  ip_type TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE store_members (
  id BIGSERIAL PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  user_id TEXT REFERENCES users(id),
  role TEXT NOT NULL DEFAULT 'owner',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE platform_accounts (
  id BIGSERIAL PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  platform TEXT NOT NULL,
  account_name TEXT,
  account_url TEXT,
  access_token_encrypted TEXT,
  refresh_token_encrypted TEXT,
  status TEXT NOT NULL DEFAULT 'connected',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE content_plans (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  plan_name TEXT,
  date_start DATE,
  date_end DATE,
  goal TEXT,
  status TEXT DEFAULT 'draft',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE content_plan_items (
  id TEXT PRIMARY KEY,
  plan_id TEXT REFERENCES content_plans(id),
  store_id TEXT REFERENCES stores(id),
  scheduled_date DATE,
  topic TEXT,
  content_type TEXT,
  source_module TEXT,
  source_ref_id TEXT,
  target_audience TEXT,
  conversion_goal TEXT,
  status TEXT DEFAULT 'planned',
  priority TEXT DEFAULT 'medium',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE shooting_projects (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  plan_item_id TEXT REFERENCES content_plan_items(id),
  industry TEXT,
  video_goal TEXT,
  video_topic TEXT,
  target_audience TEXT,
  conversion_goal TEXT,
  total_duration_seconds INTEGER,
  shot_count INTEGER,
  required_preparation JSONB DEFAULT '[]',
  status TEXT DEFAULT 'draft',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE shooting_shots (
  id BIGSERIAL PRIMARY KEY,
  project_id TEXT REFERENCES shooting_projects(id),
  shot_order INTEGER NOT NULL,
  shot_name TEXT,
  shoot_location TEXT,
  duration_seconds INTEGER,
  how_to_shoot TEXT,
  what_to_say TEXT,
  subtitle_text TEXT,
  risk_note TEXT,
  required_people JSONB DEFAULT '[]',
  required_props JSONB DEFAULT '[]',
  status TEXT DEFAULT 'pending',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE scripts (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  shooting_project_id TEXT REFERENCES shooting_projects(id),
  script_type TEXT,
  title TEXT,
  hook TEXT,
  body TEXT,
  ending TEXT,
  caption TEXT,
  pinned_comment TEXT,
  hashtags JSONB DEFAULT '[]',
  status TEXT DEFAULT 'draft',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE media_assets (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  shooting_project_id TEXT REFERENCES shooting_projects(id),
  shot_id BIGINT REFERENCES shooting_shots(id),
  file_url TEXT,
  file_type TEXT,
  duration_seconds INTEGER,
  quality_score NUMERIC(6,2),
  quality_notes JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE edit_projects (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  shooting_project_id TEXT REFERENCES shooting_projects(id),
  script_id TEXT REFERENCES scripts(id),
  edit_plan JSONB DEFAULT '{}',
  subtitle_plan JSONB DEFAULT '{}',
  cover_plan JSONB DEFAULT '{}',
  output_video_url TEXT,
  status TEXT DEFAULT 'planned',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE publish_records (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  edit_project_id TEXT REFERENCES edit_projects(id),
  platform TEXT,
  title TEXT,
  caption TEXT,
  hashtags JSONB DEFAULT '[]',
  scheduled_at TIMESTAMPTZ,
  published_at TIMESTAMPTZ,
  platform_post_id TEXT,
  post_url TEXT,
  status TEXT DEFAULT 'draft',
  error_message TEXT,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE analytics_snapshots (
  id BIGSERIAL PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  publish_record_id TEXT REFERENCES publish_records(id),
  platform TEXT,
  snapshot_time TIMESTAMPTZ,
  view_count BIGINT DEFAULT 0,
  like_count BIGINT DEFAULT 0,
  comment_count BIGINT DEFAULT 0,
  share_count BIGINT DEFAULT 0,
  favorite_count BIGINT DEFAULT 0,
  completion_rate NUMERIC(6,4),
  profile_visits BIGINT DEFAULT 0,
  leads_count BIGINT DEFAULT 0,
  conversion_count BIGINT DEFAULT 0,
  raw_json JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE leads (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  publish_record_id TEXT REFERENCES publish_records(id),
  platform TEXT,
  source_type TEXT,
  customer_name TEXT,
  customer_contact TEXT,
  intent TEXT,
  status TEXT DEFAULT 'new',
  notes TEXT,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE conversions (
  id TEXT PRIMARY KEY,
  store_id TEXT REFERENCES stores(id),
  lead_id TEXT REFERENCES leads(id),
  conversion_type TEXT,
  amount NUMERIC(12,2),
  status TEXT DEFAULT 'completed',
  converted_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE ai_jobs (
  id TEXT PRIMARY KEY,
  tenant_id TEXT REFERENCES tenants(id),
  store_id TEXT REFERENCES stores(id),
  job_type TEXT NOT NULL,
  input JSONB DEFAULT '{}',
  output JSONB DEFAULT '{}',
  status TEXT DEFAULT 'pending',
  error_message TEXT,
  model_name TEXT,
  token_usage JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE ai_job_logs (
  id BIGSERIAL PRIMARY KEY,
  ai_job_id TEXT REFERENCES ai_jobs(id),
  level TEXT,
  message TEXT,
  metadata JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_stores_tenant ON stores(tenant_id);
CREATE INDEX idx_content_plan_items_store_date ON content_plan_items(store_id, scheduled_date);
CREATE INDEX idx_publish_records_store ON publish_records(store_id, created_at DESC);
CREATE INDEX idx_analytics_store_time ON analytics_snapshots(store_id, snapshot_time DESC);
