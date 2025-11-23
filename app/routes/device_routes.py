from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Device, DeviceType, User, Delivery, Reception, Maintenance
from datetime import datetime

bp = Blueprint('device', __name__, url_prefix='/devices')

@bp.route('/')
def index():
    """List all devices"""
    devices = Device.query.all()
    return render_template('devices/index.html', devices=devices)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new device"""
    if request.method == 'POST':
        serial_number = request.form.get('serial_number')
        brand = request.form.get('brand')
        model = request.form.get('model')
        device_type_id = request.form.get('device_type_id')
        purchase_date = request.form.get('purchase_date')
        warranty_expiration = request.form.get('warranty_expiration')
        notes = request.form.get('notes')
        
        # Check if serial number already exists
        existing = Device.query.filter_by(serial_number=serial_number).first()
        if existing:
            flash('Ya existe un dispositivo con ese número de serie.', 'error')
            return redirect(url_for('device.create'))
        
        device = Device(
            serial_number=serial_number,
            brand=brand,
            model=model,
            device_type_id=device_type_id,
            purchase_date=datetime.strptime(purchase_date, '%Y-%m-%d').date() if purchase_date else None,
            warranty_expiration=datetime.strptime(warranty_expiration, '%Y-%m-%d').date() if warranty_expiration else None,
            notes=notes,
            status='disponible'
        )
        
        db.session.add(device)
        db.session.commit()
        
        flash('Dispositivo registrado exitosamente.', 'success')
        return redirect(url_for('device.index'))
    
    device_types = DeviceType.query.all()
    return render_template('devices/create.html', device_types=device_types)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    """Edit a device"""
    device = Device.query.get_or_404(id)
    
    if request.method == 'POST':
        serial_number = request.form.get('serial_number')
        brand = request.form.get('brand')
        model = request.form.get('model')
        device_type_id = request.form.get('device_type_id')
        user_id = request.form.get('user_id')
        status = request.form.get('status')
        purchase_date = request.form.get('purchase_date')
        warranty_expiration = request.form.get('warranty_expiration')
        notes = request.form.get('notes')
        
        # Check if serial number is taken by another device
        existing = Device.query.filter(
            Device.serial_number == serial_number,
            Device.id != id
        ).first()
        
        if existing:
            flash('Ya existe otro dispositivo con ese número de serie.', 'error')
            return redirect(url_for('device.edit', id=id))
        
        device.serial_number = serial_number
        device.brand = brand
        device.model = model
        device.device_type_id = device_type_id
        device.user_id = int(user_id) if user_id else None
        device.status = status
        device.purchase_date = datetime.strptime(purchase_date, '%Y-%m-%d').date() if purchase_date else None
        device.warranty_expiration = datetime.strptime(warranty_expiration, '%Y-%m-%d').date() if warranty_expiration else None
        device.notes = notes
        
        db.session.commit()
        
        flash('Dispositivo actualizado exitosamente.', 'success')
        return redirect(url_for('device.index'))
    
    device_types = DeviceType.query.all()
    users = User.query.all()
    return render_template('devices/edit.html', device=device, device_types=device_types, users=users)

@bp.route('/<int:id>')
def detail(id):
    """View device details"""
    device = Device.query.get_or_404(id)
    return render_template('devices/detail.html', device=device, Delivery=Delivery, Reception=Reception, Maintenance=Maintenance)
