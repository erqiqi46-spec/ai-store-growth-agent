from app.ai.llm import llm_provider
from app.modules.store_diagnosis.schemas import StoreDiagnosisRequest, StoreDiagnosisOut


class StoreDiagnosisService:
    def diagnose(self, payload: StoreDiagnosisRequest) -> StoreDiagnosisOut:
        fallback = {
            "growth_score": 72,
            "positioning": "local store growth demo diagnosis",
            "content_opportunities": [
                "customer story videos",
                "owner trust-building videos",
                "transparent package explanation",
            ],
            "risks": ["avoid untrue discount promises"],
            "next_actions": ["generate a 7-day content plan", "shoot one package explanation video"],
        }
        result = llm_provider.generate_json(
            prompt=payload.model_dump_json(),
            schema={
                "growth_score": "int",
                "positioning": "string",
                "content_opportunities": ["string"],
                "risks": ["string"],
                "next_actions": ["string"],
            },
            system_prompt="You are a store growth diagnosis expert. Return only JSON.",
        )
        data = fallback | {key: value for key, value in result.items() if key in fallback}
        return StoreDiagnosisOut(store_id=payload.store_id, **data)


store_diagnosis_service = StoreDiagnosisService()
