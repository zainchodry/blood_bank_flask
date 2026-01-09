from functools import wraps
from flask import abort
from flask_login import current_user

def role_required(*roles):
    """Decorator to require one or more roles.

    Usage:
      @role_required('staff')
      @role_required('admin', 'staff')
    """
    def wrapper(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            if current_user.role not in roles:
                abort(403)
            return fn(*args, **kwargs)
        return decorated
    return wrapper
