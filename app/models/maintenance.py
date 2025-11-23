from app import db
from datetime import datetime

class Maintenance(db.Model):
    __tablename__ = 'maintenances'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=False)
    maintenance_type = db.Column(db.String(50), nullable=False)  # preventivo, correctivo, garantia
    description = db.Column(db.Text, nullable=False)
    technician_name = db.Column(db.String(100))
    start_date = db.Column(db.DateTime, default=datetime.utcnow)
    end_date = db.Column(db.DateTime)
    status = db.Column(db.String(50), default='en_proceso')  # en_proceso, completado, cancelado
    cost = db.Column(db.Numeric(10, 2), default=0.00)
    parts_replaced = db.Column(db.Text)  # Descripción de partes reemplazadas
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'device_id': self.device_id,
            'maintenance_type': self.maintenance_type,
            'description': self.description,
            'technician_name': self.technician_name,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'status': self.status,
            'cost': float(self.cost) if self.cost else 0.00,
            'parts_replaced': self.parts_replaced,
            'notes': self.notes,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def __repr__(self):
        return '<Maintenance {} for Device {}>'.format(self.maintenance_type, self.device_id)
