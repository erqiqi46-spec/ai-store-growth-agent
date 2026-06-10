from sqlalchemy.orm import Session

from app.core.exceptions import not_found
from app.db.repositories import shooting_project_repository, shooting_project_to_schema
from app.modules.ai_director.schemas import ShootingProjectGenerateRequest, ShootingProjectOut, ShootingShotOut


class AIDirectorService:
    def generate(self, db: Session, store_id: str, payload: ShootingProjectGenerateRequest) -> ShootingProjectOut:
        shots = self._template_shots(payload)
        required_preparation = [
            "one boiling hotpot",
            "one plate of sliced beef",
            "one full table set",
            "the owner",
        ]
        project = shooting_project_repository.create_with_shots(
            db,
            store_id=store_id,
            plan_item_id=payload.plan_item_id,
            industry=payload.industry,
            video_goal=payload.goal,
            video_topic="Why our hotpot set is not the cheapest, but loyal customers keep coming back",
            target_audience="young diners within 3km looking for group meals",
            conversion_goal="comment package to receive menu details",
            required_preparation=required_preparation,
            shots=shots,
        )
        return shooting_project_to_schema(db, project)

    def get(self, db: Session, project_id: str) -> ShootingProjectOut:
        project = shooting_project_repository.get(db, project_id)
        if not project:
            raise not_found("Shooting project not found")
        return shooting_project_to_schema(db, project)

    def update_shot_status(self, db: Session, shot_id: int, status: str) -> ShootingShotOut:
        shot = shooting_project_repository.update_shot_status(db, shot_id, status)
        if not shot:
            raise not_found("Shooting shot not found")
        return ShootingShotOut(
            id=shot.id,
            shot_order=shot.shot_order,
            shot_name=shot.shot_name or "",
            shoot_location=shot.shoot_location or "",
            duration_seconds=shot.duration_seconds or 0,
            how_to_shoot=shot.how_to_shoot or "",
            what_to_say=shot.what_to_say or "",
            subtitle_text=shot.subtitle_text or "",
            risk_note=shot.risk_note or "",
            status=shot.status or "pending",
        )

    def _template_shots(self, payload: ShootingProjectGenerateRequest) -> list[ShootingShotOut]:
        return [
            ShootingShotOut(
                shot_order=1,
                shot_name="Shoot storefront",
                shoot_location="store entrance",
                duration_seconds=3,
                how_to_shoot="Hold the phone vertically. Stand still and make the store name clear.",
                what_to_say="No talking.",
                subtitle_text="A hotpot store loyal customers keep visiting",
            ),
            ShootingShotOut(
                shot_order=2,
                shot_name="Shoot boiling broth",
                shoot_location="beside the hotpot table",
                duration_seconds=5,
                how_to_shoot="Move the phone closer, do not touch the pot, slowly move left to right.",
                what_to_say="Owner says: Our broth is cooked fresh every day.",
                subtitle_text="Fresh-cooked broth every day",
            ),
            ShootingShotOut(
                shot_order=3,
                shot_name="Shoot sliced beef",
                shoot_location="middle of the dining table",
                duration_seconds=4,
                how_to_shoot="Put the beef in the middle of the table and move the phone closer.",
                what_to_say="Owner says: Customers can see the portion clearly.",
                subtitle_text="Visible portion, no guessing",
            ),
            ShootingShotOut(
                shot_order=4,
                shot_name="Owner talks",
                shoot_location="beside the hotpot table",
                duration_seconds=8,
                how_to_shoot="Point the phone at the owner's upper body. Speak louder and look at the phone.",
                what_to_say="It may not be the cheapest, but I want every table to feel it is worth it.",
                subtitle_text="Not the cheapest, but worth eating",
            ),
            ShootingShotOut(
                shot_order=5,
                shot_name="Shoot full table set",
                shoot_location="above the dining table",
                duration_seconds=5,
                how_to_shoot="Stand a little higher and include the whole table.",
                what_to_say="Comment package if you want the real menu details.",
                subtitle_text="Comment package to get the menu",
            ),
        ]


ai_director_service = AIDirectorService()
