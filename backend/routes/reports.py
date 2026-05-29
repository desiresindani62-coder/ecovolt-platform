from flask import Blueprint, render_template
from flask_login import current_user, login_required
from ..services.report_service import ReportService


reports_bp = Blueprint("reports", __name__, template_folder="../templates")


@reports_bp.route("/reports")
@login_required
def reports_overview():
    reports = ReportService.generate_dashboard_reports(current_user)
    return render_template("reports.html", reports=reports)
