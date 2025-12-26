from datetime import datetime
from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    __tablename__ = 'User'
    
    USER_ID = db.Column(db.Integer, primary_key=True)
    USER_USERNAME = db.Column(db.String(80), unique=True, nullable=False, index=True)
    USER_EMAIL = db.Column(db.String(120), unique=True, nullable=False, index=True)
    USER_PASSWORD_HASH = db.Column(db.String(255), nullable=False)
    USER_FULL_NAME = db.Column(db.String(100))
    USER_ACTIVE = db.Column(db.Boolean, default=True, nullable=False)
    USER_ADMIN = db.Column(db.Boolean, default=False, nullable=False)
    USER_CREATED_AT = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    USER_UPDATED_AT = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    Asset = db.relationship('Asset', backref='Owner', lazy=True, cascade='all, delete-orphan')
    Risk = db.relationship('Risk', backref='Assessor', lazy=True)
    
    def set_password(self, password: str) -> None:
        self.USER_PASSWORD_HASH = generate_password_hash(password)
    
    def check_password(self, password: str) -> bool:
        return check_password_hash(self.USER_PASSWORD_HASH, password)
    
    def __repr__(self) -> str:
        return f'<User {self.USER_USERNAME}>'

    def get_id(self):
        return str(self.USER_ID)

    @property
    def id(self):
        return self.USER_ID
    
    @property
    def is_active(self):
        return self.USER_ACTIVE
    
    @property
    def is_authenticated(self):
        return True
    
    @property
    def is_anonymous(self):
        return False
