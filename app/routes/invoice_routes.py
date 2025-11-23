from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Invoice, User, Maintenance, Payment
from datetime import datetime
from decimal import Decimal

bp = Blueprint('invoice', __name__, url_prefix='/invoices')

@bp.route('/')
def index():
    """List all invoices"""
    invoices = Invoice.query.order_by(Invoice.invoice_date.desc()).all()
    return render_template('invoices/index.html', invoices=invoices)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    """Create a new invoice"""
    if request.method == 'POST':
        invoice_number = request.form.get('invoice_number')
        user_id = request.form.get('user_id')
        maintenance_id = request.form.get('maintenance_id')
        invoice_date = request.form.get('invoice_date')
        due_date = request.form.get('due_date')
        subtotal = request.form.get('subtotal')
        tax = request.form.get('tax', '0.00')
        total = request.form.get('total')
        description = request.form.get('description')
        
        # Check if invoice number already exists
        existing = Invoice.query.filter_by(invoice_number=invoice_number).first()
        if existing:
            flash('Ya existe una factura con ese número.', 'error')
            return redirect(url_for('invoice.create'))
        
        invoice = Invoice(
            invoice_number=invoice_number,
            user_id=user_id,
            maintenance_id=int(maintenance_id) if maintenance_id else None,
            invoice_date=datetime.strptime(invoice_date, '%Y-%m-%dT%H:%M') if invoice_date else datetime.utcnow(),
            due_date=datetime.strptime(due_date, '%Y-%m-%dT%H:%M') if due_date else None,
            subtotal=Decimal(subtotal),
            tax=Decimal(tax) if tax else Decimal('0.00'),
            total=Decimal(total),
            description=description,
            status='pendiente'
        )
        
        db.session.add(invoice)
        db.session.commit()
        
        flash('Factura creada exitosamente.', 'success')
        return redirect(url_for('invoice.index'))
    
    users = User.query.all()
    maintenances = Maintenance.query.filter_by(status='completado').all()
    return render_template('invoices/create.html', users=users, maintenances=maintenances)

@bp.route('/<int:id>')
def detail(id):
    """View invoice details"""
    invoice = Invoice.query.get_or_404(id)
    return render_template('invoices/detail.html', invoice=invoice, db=db, Payment=Payment)
