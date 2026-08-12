from app.models.role import Role

class AuthorizationService:
    PERMISSIONS = {
        'record_sale': {Role.POLLERIA_MANAGER},
        'record_waste': {Role.POLLERIA_MANAGER},
        'view_inventory': {Role.POLLERIA_MANAGER, Role.INVENTORY_MANAGER},
        'view_recommendation': {Role.PURCHASING_MANAGER},
    }

    @classmethod
    def has_permission(cls, user, action):
        return bool(user and user.active and user.role in cls.PERMISSIONS.get(action, set()))
