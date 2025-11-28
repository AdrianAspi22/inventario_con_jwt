import os

class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:db1235879@localhost:5432/inventario"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # clave secreta para firmar JWT
    JWT_SECRET_KEY = "clave_super_secreta_cambiala_luego"
