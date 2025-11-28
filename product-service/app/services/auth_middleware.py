from functools import wraps
from flask import request, jsonify, g
import jwt
from app.config import Config

def require_jwt(roles=None):
    """
    roles: lista de roles permitidos, ejemplo ["ADMIN", "EDITOR"].
    Si es None, solo valida que haya token correcto.
    """
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization", "")
            parts = auth_header.split()

            if len(parts) != 2 or parts[0].lower() != "bearer":
                return jsonify({"message": "Token no proporcionado"}), 401

            token = parts[1]

            try:
                payload = jwt.decode(token, Config.JWT_SECRET_KEY, algorithms=["HS256"])
            except jwt.ExpiredSignatureError:
                return jsonify({"message": "Token expirado"}), 401
            except jwt.InvalidTokenError:
                return jsonify({"message": "Token invalido"}), 401

            # guardar datos del usuario en el contexto de la request
            g.current_user_id = payload.get("sub")
            g.current_username = payload.get("username")
            g.current_role = payload.get("role")

            if roles and g.current_role not in roles:
                return jsonify({"message": "No tienes permisos para esta accion"}), 403

            return fn(*args, **kwargs)
        return wrapper
    return decorator
