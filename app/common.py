from functools import wraps
from flask import abort, request, session
from app.extensions import db
from app.models import User

def current_user():
    user_id = session.get('user_id')
    if not user_id:
        return None
    user = db.session.get(User, user_id)
    if not user or not user.active:
        session.clear()
        return None
    return user

def require_csrf_if_needed():
    if request.is_json:
        expected = session.get('csrf_token')
        supplied = request.headers.get('X-CSRF-Token')
        if not expected or supplied != expected:
            abort(400, description='Invalid CSRF token.')
