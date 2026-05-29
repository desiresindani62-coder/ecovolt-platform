from flask import Blueprint, redirect, render_template, url_for
from flask_login import current_user, login_required
from ..auth.decorators import role_required


dashboard_bp = Blueprint("dashboard", __name__, template_folder="../templates")


@dashboard_bp.route("/dashboard")
@login_required
def dashboard_home():
    role = getattr(current_user, "role", "client")
    if role == "super_admin":
        return redirect(url_for("dashboard.super_admin_dashboard"))
    if role == "company_manager":
        return redirect(url_for("dashboard.company_manager_dashboard"))
    if role == "recycling_staff":
        return redirect(url_for("dashboard.recycling_staff_dashboard"))
    return redirect(url_for("dashboard.client_dashboard"))


@dashboard_bp.route("/dashboard/super-admin")
@login_required
@role_required("super_admin")
def super_admin_dashboard():
    return render_template("dashboard_super_admin.html")


@dashboard_bp.route("/dashboard/company-manager")
@login_required
@role_required("company_manager")
def company_manager_dashboard():
    return render_template("dashboard_company_manager.html")


@dashboard_bp.route("/dashboard/recycling-staff")
@login_required
@role_required("recycling_staff")
def recycling_staff_dashboard():
    return render_template("dashboard_recycling_staff.html")


@dashboard_bp.route("/dashboard/client")
@login_required
@role_required("client")
def client_dashboard():
    return render_template("dashboard_client.html")
