from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Reception, Device, User
from datetime import datetime

bp = Blueprint('reception', __name__, url_prefix='/receptions')

@bp.route('/')
def index():
    """List all receptions"""
    receptions = Reception.query.order_by(Reception.reception_date.desc()).all()
    return render_template('receptions/index.html', receptions=receptions)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new reception"""
    if request.method == 'POST':
        device_id = request.form.get('device_id')
        user_id = request.form.get('user_id')
        received_by = request.form.get('received_by')
        reception_date = request.form.get('reception_date')
        condition_notes = request.form.get('condition_notes')
        damage_reported = request.form.get('damage_reported') == '1'
        damage_description = request.form.get('damage_description')
        
        reception = Reception(
            device_id=device_id,
            user_id=user_id,
            received_by=received_by,
            reception_date=datetime.strptime(reception_date, '%Y-%m-%dT%H:%M') if reception_date else datetime.utcnow(),
            condition_notes=condition_notes,
            damage_reported=damage_reported,
            damage_description=damage_description if damage_reported else None
        )
        
        # Update device status
        device = Device.query.get(device_id)
        device.user_id = None
        device.status = 'disponible'
        
        db.session.add(reception)
        db.session.commit()
        
        flash('Recepción registrada exitosamente.', 'success')
        return redirect(url_for('reception.index'))
    
    devices = Device.query.filter_by(status='asignado').all()
    users = User.query.all()
    return render_template('receptions/create.html', devices=devices, users=users)
