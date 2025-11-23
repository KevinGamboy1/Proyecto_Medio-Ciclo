from app import db
from datetime import datetime

class Device(db.Model):
    __tablename__ = 'devices'

    id = db.Column(db.Integer, primary_key=True)
    serial_number = db.Column(db.String(100), nullable=False, unique=True, index=True)
    brand = db.Column(db.String(100))
    model = db.Column(db.String(100))
    device_type_id = db.Column(db.Integer, db.ForeignKey('device_types.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    status = db.Column(db.String(50), default='disponible')  # disponible, asignado, en_mantenimiento, dado_de_baja
    purchase_date = db.Column(db.Date)
    warranty_expiration = db.Column(db.Date)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    deliveries = db.relationship('Delivery', backref='device', lazy='dynamic')
    receptions = db.relationship('Reception', backref='device', lazy='dynamic')
    maintenances = db.relationship('Maintenance', backref='device', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'serial_number': self.serial_number,
            'brand': self.brand,
            'model': self.model,
            'device_type_id': self.device_type_id,
            'user_id': self.user_id,
            'status': self.status,
            'purchase_date': self.purchase_date.isoformat() if self.purchase_date else None,
            'warranty_expiration': self.warranty_expiration.isoformat() if self.warranty_expiration else None,
            'notes': self.notes,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def __repr__(self):
        return '<Device {}>'.format(self.serial_number)
