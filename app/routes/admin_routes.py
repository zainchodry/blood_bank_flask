from flask import Blueprint, render_template
from flask_login import login_required
from app.models import User, BloodRequest, BloodDonation, BloodStock

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template(
        'dashboard.html',
        users=User.query.all(),
        requests=BloodRequest.query.all(),
        donations=BloodDonation.query.all(),
        stock=BloodStock.query.all()
    )
