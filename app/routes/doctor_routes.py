from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_required
from app.models import BloodRequest, BloodStock
from app.extenshions import db
from app.utils import role_required

doctor_bp = Blueprint('doctor', __name__, url_prefix='/doctor')

@doctor_bp.route('/requests')
@login_required
@role_required('doctor')
def view_requests():
    return render_template(
        'requests.html',
        requests=BloodRequest.query.filter_by(status='Pending').all()
    )

@doctor_bp.route('/approve/<int:id>', methods=['POST'])
@login_required
@role_required('doctor')
def approve_request(id):
    req = BloodRequest.query.get_or_404(id)

    stock = BloodStock.query.filter_by(blood_group=req.blood_group).first()
    if not stock or stock.units < req.units:
        req.status = 'Rejected'
        req.doctor_comment = 'Insufficient stock'
    else:
        stock.units -= req.units
        req.status = 'Approved'
        req.doctor_comment = request.form['comment']

    db.session.commit()
    return redirect(url_for('doctor.view_requests'))
