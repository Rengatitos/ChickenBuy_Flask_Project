from app.models import User

class UserRepository:
    @staticmethod
    def get_by_email(email):
        return User.query.filter_by(email=email.lower().strip()).first()
