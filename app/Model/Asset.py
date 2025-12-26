from datetime import datetime, timezone
from app import db
from app.Model.User import User


class Asset(db.Model):
    __tablename__ = 'Asset'
    
    ASSET_ID = db.Column(db.Integer, primary_key=True)
    ASSET_NAME = db.Column(db.Text, nullable=False)
    ASSET_DESCRIPTION = db.Column(db.Text)
    ASSET_ASSET_TYPE = db.Column(db.Text, nullable=False)  # Hardware, Software, Data, Personnel
    ASSET_VALUE = db.Column(db.Float)  # Business value in currency
    ASSET_CRITICALITY = db.Column(db.Text)  # High, Medium, Low
    ASSET_LOCATION = db.Column(db.Text)
    ASSET_OWNER_ID = db.Column(db.Integer, db.ForeignKey('User.USER_ID'), nullable=False)
    ASSET_CREATED_AT = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    ASSET_UPDATED_AT = db.Column(db.DateTime, default=datetime.now(timezone.utc),
                                 onupdate=datetime.now(timezone.utc))
    
    Risk = db.relationship('Risk', backref='Asset', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self) -> str:
        return f'<Asset {self.ASSET_NAME}>'

    @property
    def id(self):
        return self.ASSET_ID

    @property
    def name(self):
        return self.ASSET_NAME

    @name.setter
    def name(self, value):
        self.ASSET_NAME = value
    

    @property
    def description(self):
        return self.ASSET_DESCRIPTION

    @description.setter
    def description(self, value):
        self.ASSET_DESCRIPTION = value

    
    @property
    def asset_type(self):
        return self.ASSET_ASSET_TYPE

    @asset_type.setter
    def asset_type(self, value):
        self.ASSET_ASSET_TYPE = value

    
    @property
    def value(self):
        return self.ASSET_VALUE

    @value.setter
    def value(self, value):
        self.ASSET_VALUE = value

    
    @property
    def criticality(self):
        return self.ASSET_CRITICALITY

    @criticality.setter
    def criticality(self, value):
        self.ASSET_CRITICALITY = value

    
    @property
    def location(self):
        return self.ASSET_LOCATION

    @location.setter
    def location(self, value):
        self.ASSET_LOCATION = value

    
    @property
    def owner(self):
        return self.ASSET_OWNER_ID
        # return db.session.get(User, self.ASSET_OWNER_ID)


    @property
    def created_at(self):
        return self.ASSET_CREATED_AT


    @property
    def updated_at(self):
        return self.ASSET_UPDATED_AT
