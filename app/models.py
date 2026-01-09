from app.extenshions import db
from flask_login import UserMixin
from datetime import datetime

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(255))
    role = db.Column(db.String(20))  
    is_active = db.Column(db.Boolean, default=True)

class DonorProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    blood_group = db.Column(db.String(5))
    age = db.Column(db.Integer)
    last_donation = db.Column(db.Date)

class BloodStock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    blood_group = db.Column(db.String(5), unique=True)
    units = db.Column(db.Integer, default=0)

class BloodDonation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    blood_group = db.Column(db.String(5))
    units = db.Column(db.Integer)
    status = db.Column(db.String(20), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class BloodRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    requester_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    blood_group = db.Column(db.String(5))
    units = db.Column(db.Integer)
    reason = db.Column(db.Text)
    status = db.Column(db.String(20), default='Pending')
    doctor_comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
