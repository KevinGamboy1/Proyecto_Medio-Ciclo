from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Maintenance, Device
from datetime import datetime
from decimal import Decimal

bp = Blueprint('maintenance', __name__, url_prefix='/maintenances')

@bp.route('/')
def index():
    """List all maintenances"""
    maintenances = Maintenance.query.order_by(Maintenance.start_date.desc()).all()
    return render_template('maintenances/index.html', maintenances=maintenances)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new maintenance"""
    if request.method == 'POST':
        device_id = request.form.get('device_id')
        maintenance_type = request.form.get('maintenance_type')
        description = request.form.get('description')
        technician_name = request.form.get('technician_name')
        start_date = request.form.get('start_date')
        status = request.form.get('status', 'en_proceso')
        cost = request.form.get('cost', '0.00')
        parts_replaced = request.form.get('parts_replaced')
        notes = request.form.get('notes')
        
        maintenance = Maintenance(
            device_id=device_id,
            maintenance_type=maintenance_type,
            description=description,
            technician_name=technician_name,
            start_date=datetime.strptime(start_date, '%Y-%m-%dT%H:%M') if start_date else datetime.utcnow(),
            status=status,
            cost=Decimal(cost) if cost else Decimal('0.00'),
            parts_replaced=parts_replaced,
            notes=notes
        )
        
        # Update device status
        device = Device.query.get(device_id)
        device.status = 'en_mantenimiento'
        
        db.session.add(maintenance)
        db.session.commit()
        
        flash('Mantenimiento registrado exitosamente.', 'success')
        return redirect(url_for('maintenance.index'))
    
    devices = Device.query.all()
    return render_template('maintenances/create.html', devices=devices)

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    """Edit a maintenance"""
    maintenance = Maintenance.query.get_or_404(id)
    
    if request.method == 'POST':
        maintenance.device_id = request.form.get('device_id')
        maintenance.maintenance_type = request.form.get('maintenance_type')
        maintenance.description = request.form.get('description')
        maintenance.technician_name = request.form.get('technician_name')
        
        start_date = request.form.get('start_date')
        if start_date:
            maintenance.start_date = datetime.strptime(start_date, '%Y-%m-%dT%H:%M')
        
        end_date = request.form.get('end_date')
        if end_date:
            maintenance.end_date = datetime.strptime(end_date, '%Y-%m-%dT%H:%M')
        
        maintenance.status = request.form.get('status')
        maintenance.cost = Decimal(request.form.get('cost', '0.00'))
        maintenance.parts_replaced = request.form.get('parts_replaced')
        maintenance.notes = request.form.get('notes')
        
        # Update device status based on maintenance status
        device = Device.query.get(maintenance.device_id)
        if maintenance.status == 'completado':
            device.status = 'disponible'
        elif maintenance.status == 'en_proceso':
            device.status = 'en_mantenimiento'
        
        db.session.commit()
        
        flash('Mantenimiento actualizado exitosamente.', 'success')
        return redirect(url_for('maintenance.index'))
    
    devices = Device.query.all()
    return render_template('maintenances/edit.html', maintenance=maintenance, devices=devices)
