export type Store = {
  id: string;
  name: string;
  industry: string;
  city: string;
  main_products: string[];
  target_audience?: string;
  business_goal?: string;
};

export type Trend = {
  category: string;
  display_growth: string;
  trend_score: number;
  recommendation: string;
};

export type ViralFormulaRecommendation = {
  formula_name: string;
  score: number;
  today_topic: string;
  opening: string;
  twist: string;
  ending: string;
  comment_guide: string;
  conversion_action: string;
  risk_notes: string[];
};
