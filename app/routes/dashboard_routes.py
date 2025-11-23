from flask import Blueprint, render_template
from flask_login import login_required
from app import db
from app.models import Device, Delivery, Maintenance
from sqlalchemy import func

bp = Blueprint('dashboard', __name__)

@bp.route('/')
@login_required
def index():
    """Dashboard with statistics and recent activity"""
    
    # Calculate statistics
    stats = {
        'total_devices': Device.query.count(),
        'available_devices': Device.query.filter_by(status='disponible').count(),
        'assigned_devices': Device.query.filter_by(status='asignado').count(),
        'maintenance_devices': Device.query.filter_by(status='en_mantenimiento').count()
    }
    
    # Get recent deliveries (last 5)
    recent_deliveries = Delivery.query.order_by(Delivery.delivery_date.desc()).limit(5).all()
    
    # Get active maintenances (last 5 in process)
    recent_maintenances = Maintenance.query.filter_by(status='en_proceso').order_by(Maintenance.start_date.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                         stats=stats,
                         recent_deliveries=recent_deliveries,
                         recent_maintenances=recent_maintenances)
