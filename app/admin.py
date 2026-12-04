from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app import db
from app.models import Doctor, Appointment

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):
        if current_user.role != "admin":
            abort(403)
        return view(*args, **kwargs)
    return wrapped

@admin_bp.route("/")
@admin_required
def dashboard():
    doctors = Doctor.query.order_by(Doctor.full_name).all()
    appointments = Appointment.query.order_by(Appointment.appointment_at.desc()).all()
    return render_template("admin.html", doctors=doctors, appointments=appointments)

@admin_bp.route("/doctors/add", methods=["POST"])
@admin_required
def add_doctor():
    name = request.form.get("full_name", "").strip()
    specialty = request.form.get("specialty", "").strip()
    if not name or len(name) > 120 or not specialty or len(specialty) > 100:
        flash("Enter a valid doctor name and specialty.", "danger")
    else:
        db.session.add(Doctor(full_name=name, specialty=specialty))
        db.session.commit()
        flash("Doctor added.", "success")
    return redirect(url_for("admin.dashboard"))

@admin_bp.route("/appointments/<int:appointment_id>/status", methods=["POST"])
@admin_required
def update_status(appointment_id):
    appointment = db.session.get(Appointment, appointment_id)
    status = request.form.get("status")
    if not appointment or status not in {"Pending", "Approved", "Cancelled", "Completed"}:
        flash("Invalid appointment or status.", "danger")
    else:
        appointment.status = status
        db.session.commit()
        flash("Appointment status updated.", "success")
    return redirect(url_for("admin.dashboard"))
