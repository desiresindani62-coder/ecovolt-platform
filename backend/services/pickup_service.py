from ..extensions import db
from ..models.reflect import get_reflected_class


class PickupService:
    @staticmethod
    def create_pickup_request(payload):
        PickupModel = get_reflected_class("evdb_pickup_requests")
        if PickupModel is None:
            return {
                "status": "mocked",
                "payload": payload,
                "message": "Pickup workflow placeholder created.",
            }

        pickup = PickupModel(**payload)
        from ..extensions import db

        db.session.add(pickup)
        db.session.commit()
        return pickup.__dict__

    @staticmethod
    def list_user_pickups(user):
        PickupModel = get_reflected_class("evdb_pickup_requests")
        if PickupModel is None:
            return []
        return db.session.query(PickupModel).filter_by(user_id=getattr(user, "id", None)).all()
