from app import db
from datetime import datetime

class Payment(db.Model):
    __tablename__ = 'payments'

    id = db.Column(db.Integer, primary_key=True)
    invoice_id = db.Column(db.Integer, db.ForeignKey('invoices.id'), nullable=False)
    payment_date = db.Column(db.DateTime, default=datetime.utcnow)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.String(50))  # efectivo, tarjeta, transferencia, cheque
    transaction_reference = db.Column(db.String(100))  # Número de referencia bancaria
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'invoice_id': self.invoice_id,
            'payment_date': self.payment_date,
            'amount': float(self.amount) if self.amount else 0.00,
            'payment_method': self.payment_method,
            'transaction_reference': self.transaction_reference,
            'notes': self.notes,
            'created_at': self.created_at
        }

    def __repr__(self):
        return '<Payment {} for Invoice {}>'.format(self.amount, self.invoice_id)
