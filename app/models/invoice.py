from app import db
from datetime import datetime

class Invoice(db.Model):
    __tablename__ = 'invoices'

    id = db.Column(db.Integer, primary_key=True)
    invoice_number = db.Column(db.String(50), nullable=False, unique=True, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    maintenance_id = db.Column(db.Integer, db.ForeignKey('maintenances.id'))  # Opcional, puede ser por mantenimiento
    invoice_date = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.DateTime)
    subtotal = db.Column(db.Numeric(10, 2), nullable=False)
    tax = db.Column(db.Numeric(10, 2), default=0.00)
    total = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(50), default='pendiente')  # pendiente, pagada, vencida, cancelada
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    user = db.relationship('User', backref='invoices')
    maintenance = db.relationship('Maintenance', backref='invoices')
    payments = db.relationship('Payment', backref='invoice', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'invoice_number': self.invoice_number,
            'user_id': self.user_id,
            'maintenance_id': self.maintenance_id,
            'invoice_date': self.invoice_date,
            'due_date': self.due_date,
            'subtotal': float(self.subtotal) if self.subtotal else 0.00,
            'tax': float(self.tax) if self.tax else 0.00,
            'total': float(self.total) if self.total else 0.00,
            'status': self.status,
            'description': self.description,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def __repr__(self):
        return '<Invoice {}>'.format(self.invoice_number)
