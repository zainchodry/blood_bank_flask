from flask import Blueprint, redirect, url_for, render_template
from flask_login import login_required
from app.models import BloodDonation, BloodStock
from app.extenshions import db
from app.utils import role_required

staff_bp = Blueprint('staff', __name__, url_prefix='/staff')

@staff_bp.route('/donations')
@login_required
@role_required('staff', 'admin', 'doctor')
def donations():
    return render_template(
        'donations.html',
        donations=BloodDonation.query.filter_by(status='Pending').all()
    )

@staff_bp.route('/approve/<int:id>')
@login_required
@role_required('staff')
def approve_donation(id):
    d = BloodDonation.query.get_or_404(id)
    d.status = 'Approved'

    stock = BloodStock.query.filter_by(blood_group=d.blood_group).first()
    if stock:
        stock.units += d.units
    else:
        db.session.add(BloodStock(
            blood_group=d.blood_group,
            units=d.units
        ))

    db.session.commit()
    return redirect(url_for('staff.donations'))
