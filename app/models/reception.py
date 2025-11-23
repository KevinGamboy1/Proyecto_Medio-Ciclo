from app import db
from datetime import datetime

class Reception(db.Model):
    __tablename__ = 'receptions'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)  # Usuario que devuelve
    received_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)  # Usuario que recibe
    reception_date = db.Column(db.DateTime, default=datetime.utcnow)
    condition_notes = db.Column(db.Text)  # Notas sobre el estado del dispositivo al recibir
    damage_reported = db.Column(db.Boolean, default=False)
    damage_description = db.Column(db.Text)
    signature = db.Column(db.String(255))  # Ruta a imagen de firma digital
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones adicionales para usuarios
    returner = db.relationship('User', foreign_keys=[user_id], backref='made_returns')
    receiver = db.relationship('User', foreign_keys=[received_by], backref='received_returns')

    def to_dict(self):
        return {
            'id': self.id,
            'device_id': self.device_id,
            'user_id': self.user_id,
            'received_by': self.received_by,
            'reception_date': self.reception_date,
            'condition_notes': self.condition_notes,
            'damage_reported': self.damage_reported,
            'damage_description': self.damage_description,
            'signature': self.signature,
            'created_at': self.created_at
        }

    def __repr__(self):
        return '<Reception {} from User {}>'.format(self.device_id, self.user_id)
