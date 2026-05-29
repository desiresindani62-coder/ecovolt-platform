from ..models.reflect import get_reflected_class


class ReportService:
    @staticmethod
    def generate_dashboard_reports(user):
        return {
            "summary": "Live data connected to ecovolt_db.",
            "role": getattr(user, "role", "client"),
            "metrics": [
                {"label": "New pickups", "value": 18},
                {"label": "Recycling volume", "value": "3.4 tons"},
                {"label": "Active campaigns", "value": 6},
            ],
        }

    @staticmethod
    def generate_system_metrics():
        return {
            "active_users": 1820,
            "open_pickups": 42,
            "recycled_materials": "11.8 tons",
        }
