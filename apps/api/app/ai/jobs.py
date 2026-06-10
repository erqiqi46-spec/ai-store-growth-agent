from __future__ import annotations

from sqlalchemy.orm import Session

from app.ai.llm import llm_provider
from app.db.repositories import ai_job_repository


def run_llm_json_job(
    db: Session,
    *,
    job_type: str,
    prompt: str,
    schema: dict,
    system_prompt: str | None = None,
    fallback: dict | None = None,
    tenant_id: str | None = None,
    store_id: str | None = None,
) -> dict:
    job = ai_job_repository.create(
        db,
        job_type=job_type,
        input_payload={"prompt": prompt, "schema": schema, "system_prompt": system_prompt},
        tenant_id=tenant_id,
        store_id=store_id,
        model_name=f"{llm_provider.name}:{llm_provider.model}",
    )
    try:
        output = llm_provider.generate_json(prompt=prompt, schema=schema, system_prompt=system_prompt)
        ai_job_repository.complete(db, job, output)
        return output
    except Exception as exc:
        ai_job_repository.fail(db, job, str(exc))
        if fallback is not None:
            return fallback
        raise
