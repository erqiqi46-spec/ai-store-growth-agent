from app.modules.trend_radar.schemas import StoreTrendRadarResponse, TrendOut


class TrendRadarService:
    def for_store(self, store_id: str) -> StoreTrendRadarResponse:
        trends = [
            TrendOut(
                category="顾客故事",
                city="成都",
                industry="火锅",
                window_days=7,
                growth_rate=3.27,
                display_growth="+327%",
                sample_count=186,
                viral_rate=0.182,
                trend_score=91.4,
                confidence="高",
                recommendation="拍一条老顾客生日聚餐故事",
            ),
            TrendOut(
                category="员工故事",
                city="成都",
                industry="火锅",
                window_days=7,
                growth_rate=2.18,
                display_growth="+218%",
                sample_count=124,
                viral_rate=0.151,
                trend_score=88.2,
                confidence="高",
                recommendation="拍一条服务员视角的忙碌日常",
            ),
            TrendOut(
                category="菜品展示",
                city="成都",
                industry="火锅",
                window_days=7,
                growth_rate=-0.43,
                display_growth="-43%",
                sample_count=98,
                viral_rate=0.043,
                trend_score=42.8,
                confidence="中",
                recommendation="减少纯菜品展示，增加人物和故事",
            ),
        ]
        return StoreTrendRadarResponse(store_id=store_id, trends=trends)


trend_radar_service = TrendRadarService()
