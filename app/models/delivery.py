from app import db
from datetime import datetime

class Delivery(db.Model):
    __tablename__ = 'deliveries'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    delivered_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)  # Usuario que entrega
    delivery_date = db.Column(db.DateTime, default=datetime.utcnow)
    condition_notes = db.Column(db.Text)  # Notas sobre el estado del dispositivo al entregar
    signature = db.Column(db.String(255))  # Ruta a imagen de firma digital
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones adicionales para usuarios
    recipient = db.relationship('User', foreign_keys=[user_id], backref='received_deliveries')
    deliverer = db.relationship('User', foreign_keys=[delivered_by], backref='made_deliveries')

    def to_dict(self):
        return {
            'id': self.id,
            'device_id': self.device_id,
            'user_id': self.user_id,
            'delivered_by': self.delivered_by,
            'delivery_date': self.delivery_date,
            'condition_notes': self.condition_notes,
            'signature': self.signature,
            'created_at': self.created_at
        }

    def __repr__(self):
        return '<Delivery {} to User {}>'.format(self.device_id, self.user_id)
