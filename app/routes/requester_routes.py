from flask import Blueprint, render_template, request, redirect
from flask_login import login_required, current_user
from app.models import BloodRequest
from app.extenshions import db
from app.utils import role_required

requester_bp = Blueprint('requester', __name__, url_prefix='/request')

@requester_bp.route('/new', methods=['GET', 'POST'])
@login_required
@role_required('requester')
def new_request():
    if request.method == 'POST':
        req = BloodRequest(
            requester_id=current_user.id,
            blood_group=request.form['group'],
            units=request.form['units'],
            reason=request.form['reason']
        )
        db.session.add(req)
        db.session.commit()
        return redirect('/request/status')

    return render_template('new.html')

@requester_bp.route('/status')
@login_required
def status():
    return render_template(
        'status.html',
        requests=BloodRequest.query.filter_by(requester_id=current_user.id).all()
    )
