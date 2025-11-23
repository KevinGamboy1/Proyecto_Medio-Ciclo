from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.user_service import UserService

bp = Blueprint('user', __name__)

@bp.route('/')
def index():
    users = UserService.get_all_users()
    return render_template('index.html', users=users)

@bp.route('/create', methods=('GET', 'POST'))
def create():
    if request.method == 'POST':
        data = {
            'name': request.form['name'],
            'email': request.form['email'],
            'role': request.form['role']
        }
        UserService.create_user(data)
        flash('User created successfully!')
        return redirect(url_for('user.index'))
    return render_template('create.html')

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit(id):
    user = UserService.get_user_by_id(id)
    if request.method == 'POST':
        data = {
            'name': request.form['name'],
            'email': request.form['email'],
            'role': request.form['role']
        }
        UserService.update_user(id, data)
        flash('User updated successfully!')
        return redirect(url_for('user.index'))
    return render_template('edit.html', user=user)

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    UserService.delete_user(id)
    flash('User deleted successfully!')
    return redirect(url_for('user.index'))
