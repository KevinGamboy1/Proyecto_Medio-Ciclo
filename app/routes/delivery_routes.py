from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Delivery, Device, User
from datetime import datetime

bp = Blueprint('delivery', __name__, url_prefix='/deliveries')

@bp.route('/')
def index():
    """List all deliveries"""
    deliveries = Delivery.query.order_by(Delivery.delivery_date.desc()).all()
    return render_template('deliveries/index.html', deliveries=deliveries)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new delivery"""
    if request.method == 'POST':
        device_id = request.form.get('device_id')
        user_id = request.form.get('user_id')
        delivered_by = request.form.get('delivered_by')
        delivery_date = request.form.get('delivery_date')
        condition_notes = request.form.get('condition_notes')
        
        delivery = Delivery(
            device_id=device_id,
            user_id=user_id,
            delivered_by=delivered_by,
            delivery_date=datetime.strptime(delivery_date, '%Y-%m-%dT%H:%M') if delivery_date else datetime.utcnow(),
            condition_notes=condition_notes
        )
        
        # Update device status and assignment
        device = Device.query.get(device_id)
        device.user_id = user_id
        device.status = 'asignado'
        
        db.session.add(delivery)
        db.session.commit()
        
        flash('Entrega registrada exitosamente.', 'success')
        return redirect(url_for('delivery.index'))
    
    devices = Device.query.filter_by(status='disponible').all()
    users = User.query.all()
    return render_template('deliveries/create.html', devices=devices, users=users)
