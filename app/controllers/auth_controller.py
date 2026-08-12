from flask import Blueprint, jsonify, redirect, render_template, request, session, url_for
from app.services.authentication_service import AuthenticationService

auth_bp = Blueprint('auth', __name__)

def _is_json():
    return request.is_json

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    data = request.get_json(silent=True) if _is_json() else request.form
    email = data.get('email', '')
    password = data.get('password', '')
    user = AuthenticationService.authenticate(email, password)
    if not user:
        if _is_json():
            return jsonify({'success': False, 'error': 'Invalid credentials.'}), 401
        return render_template('login.html', error='Credenciales inválidas.'), 401
    session.clear()
    session['user_id'] = user.id
    session['role'] = user.role.value
    session['csrf_token'] = __import__('secrets').token_hex(32)
    if _is_json():
        return jsonify({'success': True, 'user': {'id': user.id, 'name': user.name, 'role': user.role.value}}), 200
    return redirect(url_for('inventory.dashboard'))

@auth_bp.post('/logout')
def logout():
    session.clear()
    if request.is_json:
        return jsonify({'success': True}), 200
    return redirect(url_for('auth.login'))
