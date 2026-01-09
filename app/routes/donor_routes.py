from flask import Blueprint, render_template, request, redirect
from flask_login import login_required, current_user
from app.models import BloodDonation
from app.extenshions import db
from app.utils import role_required

donor_bp = Blueprint('donor', __name__, url_prefix='/donor')

@donor_bp.route('/donate', methods=['GET', 'POST'])
@login_required
@role_required('donor')
def donate():
    if request.method == 'POST':
        donation = BloodDonation(
            donor_id=current_user.id,
            blood_group=request.form['group'],
            units=request.form['units']
        )
        db.session.add(donation)
        db.session.commit()
        return redirect('/donor/history')

    return render_template('donate.html')

@donor_bp.route('/history')
@login_required
def history():
    return render_template(
        'history.html',
        donations=BloodDonation.query.filter_by(donor_id=current_user.id).all()
    )
