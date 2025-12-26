from datetime import datetime
from app import db


class Threat(db.Model):
    __tablename__ = 'Threat'
    
    THREAT_ID = db.Column(db.Integer, primary_key=True)
    THREAT_NAME = db.Column(db.String(200), nullable=False)
    THREAT_DESCRIPTION = db.Column(db.Text)
    THREAT_CATEGORY = db.Column(db.String(50))  # Malware, Phishing, Natural Disaster, etc.
    THREAT_SOURCE = db.Column(db.String(100))  # Internal, External, Environmental
    THREAT_CREATED_AT = db.Column(db.DateTime, default=datetime.utcnow)
    THREAT_UPDATED_AT = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    Risk = db.relationship('Risk', backref='Threat', lazy=True)
    
    def __repr__(self) -> str:
        return f'<Threat {self.THREAT_NAME}>'

    @property
    def id(self):
        return self.THREAT_ID


    @property
    def name(self):
        return self.THREAT_NAME

    @name.setter
    def name(self, value):
        self.THREAT_NAME = value


    @property
    def description(self):
        return self.THREAT_DESCRIPTION

    @description.setter
    def description(self, value):
        self.THREAT_DESCRIPTION = value


    @property
    def category(self):
        return self.THREAT_CATEGORY

    @category.setter
    def category(self, value):
        self.THREAT_CATEGORY = value


    @property
    def source(self):
        return self.THREAT_SOURCE

    @source.setter
    def source(self, value):
        self.THREAT_SOURCE = value

    
    @property
    def created_at(self):
        return self.THREAT_CREATED_AT
