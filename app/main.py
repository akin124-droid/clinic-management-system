from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Doctor, Appointment

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    doctors = Doctor.query.filter_by(available=True).order_by(Doctor.full_name).all()
    return render_template("index.html", doctors=doctors)

@main_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "admin":
        appointments = Appointment.query.order_by(Appointment.appointment_at.desc()).all()
    else:
        appointments = Appointment.query.filter_by(patient_id=current_user.id).order_by(
            Appointment.appointment_at.desc()
        ).all()
    return render_template("dashboard.html", appointments=appointments)

@main_bp.route("/book", methods=["GET", "POST"])
@login_required
def book():
    doctors = Doctor.query.filter_by(available=True).order_by(Doctor.full_name).all()
    if request.method == "POST":
        try:
            doctor_id = int(request.form.get("doctor_id", ""))
            appointment_at = datetime.strptime(request.form.get("appointment_at", ""), "%Y-%m-%dT%H:%M")
        except (ValueError, TypeError):
            flash("Choose a doctor and a valid appointment date/time.", "danger")
            return render_template("book.html", doctors=doctors)
        reason = request.form.get("reason", "").strip()
        doctor = db.session.get(Doctor, doctor_id)
        if not doctor or not doctor.available:
            flash("That doctor is not currently available.", "danger")
        elif appointment_at <= datetime.now():
            flash("Appointment must be in the future.", "danger")
        elif not reason or len(reason) > 500:
            flash("Enter a reason (maximum 500 characters).", "danger")
        else:
            # Prevent two appointments for the same doctor at the exact same time.
            conflict = Appointment.query.filter_by(
                doctor_id=doctor_id, appointment_at=appointment_at
            ).filter(Appointment.status != "Cancelled").first()
            if conflict:
                flash("That time slot is already booked. Choose another time.", "danger")
            else:
                appointment = Appointment(
                    patient_id=current_user.id,
                    doctor_id=doctor_id,
                    appointment_at=appointment_at,
                    reason=reason,
                )
                db.session.add(appointment)
                db.session.commit()
                flash("Appointment request submitted.", "success")
                return redirect(url_for("main.dashboard"))
    return render_template("book.html", doctors=doctors)

@main_bp.route("/appointments/<int:appointment_id>/cancel", methods=["POST"])
@login_required
def cancel_appointment(appointment_id):
    appointment = db.session.get(Appointment, appointment_id)
    if not appointment:
        flash("Appointment not found.", "danger")
    elif current_user.role != "admin" and appointment.patient_id != current_user.id:
        flash("You are not allowed to change this appointment.", "danger")
    elif appointment.status == "Cancelled":
        flash("This appointment is already cancelled.", "info")
    else:
        appointment.status = "Cancelled"
        db.session.commit()
        flash("Appointment cancelled.", "success")
    return redirect(url_for("main.dashboard"))

@main_bp.route("/security")
def security():
    return render_template("security.html")
