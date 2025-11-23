from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Payment, Invoice
from datetime import datetime
from decimal import Decimal

bp = Blueprint('payment', __name__, url_prefix='/payments')

@bp.route('/')
def index():
    """List all payments"""
    payments = Payment.query.order_by(Payment.payment_date.desc()).all()
    return render_template('payments/index.html', payments=payments)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new payment"""
    if request.method == 'POST':
        invoice_id = request.form.get('invoice_id')
        amount = request.form.get('amount')
        payment_method = request.form.get('payment_method')
        payment_date = request.form.get('payment_date')
        transaction_reference = request.form.get('transaction_reference')
        notes = request.form.get('notes')
        
        payment = Payment(
            invoice_id=invoice_id,
            amount=Decimal(amount),
            payment_method=payment_method,
            payment_date=datetime.strptime(payment_date, '%Y-%m-%dT%H:%M') if payment_date else datetime.utcnow(),
            transaction_reference=transaction_reference,
            notes=notes
        )
        
        db.session.add(payment)
        
        # Check if invoice is fully paid
        invoice = Invoice.query.get(invoice_id)
        total_paid = db.session.query(db.func.sum(Payment.amount)).filter_by(invoice_id=invoice_id).scalar() or Decimal('0.00')
        total_paid += Decimal(amount)
        
        if total_paid >= invoice.total:
            invoice.status = 'pagada'
        
        db.session.commit()
        
        flash('Pago registrado exitosamente.', 'success')
        return redirect(url_for('invoice.detail', id=invoice_id))
    
    invoices = Invoice.query.filter(Invoice.status.in_(['pendiente', 'vencida'])).all()
    return render_template('payments/create.html', invoices=invoices)
