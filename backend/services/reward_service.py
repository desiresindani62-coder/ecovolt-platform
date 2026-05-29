from ..extensions import db
from ..models.reflect import get_reflected_class


class RewardService:
    @staticmethod
    def fetch_rewards():
        RewardModel = get_reflected_class("evdb_rewards")
        if RewardModel is None:
            return [
                {"name": "Green Points", "amount": 1200, "tier": "Silver"},
                {"name": "Eco Voucher", "amount": 200, "tier": "Bronze"},
            ]

        return [r.__dict__ for r in db.session.query(RewardModel).order_by(RewardModel.created_at.desc()).limit(10).all()]
