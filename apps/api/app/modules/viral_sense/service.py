from app.modules.viral_sense.schemas import ViralFormulaRecommendation, ViralFormulaRecommendationResponse


class ViralSenseService:
    def recommendations(self, store_id: str) -> ViralFormulaRecommendationResponse:
        return ViralFormulaRecommendationResponse(
            recommendations=[
                ViralFormulaRecommendation(
                    formula_name="反常识价格解释公式",
                    score=91.2,
                    why_recommend="近30天成都火锅行业该公式爆款率高，价格和套餐咨询增加",
                    today_topic="为什么我们不做19.9低价火锅套餐",
                    opening="我真的不建议你只看19.9火锅套餐",
                    twist="真正影响体验的是菜量、锅底和服务",
                    ending="想看真实菜单，评论套餐",
                    comment_guide="评论“套餐”领取明细",
                    conversion_action="团购套餐/到店福利",
                    risk_notes=["不要攻击同行", "价格必须真实"],
                )
            ]
        )


viral_sense_service = ViralSenseService()
