from uuid import uuid4
from werkzeug.security import check_password_hash, generate_password_hash
from app.extensions import db
from app.models import User
from app.repositories.user_repository import UserRepository

class AuthenticationService:
    @staticmethod
    def authenticate(email, password):
        user = UserRepository.get_by_email(email or '')
        if not user or not user.active or not check_password_hash(user.password_hash, password or ''):
            return None
        return user

    @staticmethod
    def create_user(name, email, password, role):
        user = User(
            id=str(uuid4()), name=name, email=email.lower().strip(),
            password_hash=generate_password_hash(password), role=role, active=True,
        )
        db.session.add(user)
        return user
