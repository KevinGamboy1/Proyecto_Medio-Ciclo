from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import DeviceType

bp = Blueprint('device_type', __name__, url_prefix='/device-types')

@bp.route('/')
def index():
    """List all device types"""
    device_types = DeviceType.query.all()
    return render_template('device_types/index.html', device_types=device_types)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new device type"""
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        
        # Check if device type already exists
        existing = DeviceType.query.filter_by(name=name).first()
        if existing:
            flash('Ya existe un tipo de dispositivo con ese nombre.', 'error')
            return redirect(url_for('device_type.create'))
        
        device_type = DeviceType(
            name=name,
            description=description
        )
        
        db.session.add(device_type)
        db.session.commit()
        
        flash('Tipo de dispositivo creado exitosamente.', 'success')
        return redirect(url_for('device_type.index'))
    
    return render_template('device_types/create.html')

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    """Edit a device type"""
    device_type = DeviceType.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        
        # Check if name is taken by another device type
        existing = DeviceType.query.filter(
            DeviceType.name == name,
            DeviceType.id != id
        ).first()
        
        if existing:
            flash('Ya existe otro tipo de dispositivo con ese nombre.', 'error')
            return redirect(url_for('device_type.edit', id=id))
        
        device_type.name = name
        device_type.description = description
        
        db.session.commit()
        
        flash('Tipo de dispositivo actualizado exitosamente.', 'success')
        return redirect(url_for('device_type.index'))
    
    return render_template('device_types/edit.html', device_type=device_type)

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    """Delete a device type"""
    device_type = DeviceType.query.get_or_404(id)
    
    # Check if there are devices using this type
    if device_type.devices.count() > 0:
        flash('No se puede eliminar este tipo porque tiene dispositivos asociados.', 'error')
        return redirect(url_for('device_type.index'))
    
    db.session.delete(device_type)
    db.session.commit()
    
    flash('Tipo de dispositivo eliminado exitosamente.', 'success')
    return redirect(url_for('device_type.index'))
