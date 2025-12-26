from datetime import datetime, timezone
from app import db


class Risk(db.Model):
    __tablename__ = 'Risk'
    
    RISK_ID = db.Column(db.Integer, primary_key=True)
    RISK_TITLE = db.Column(db.Text, nullable=False)
    RISK_DESCRIPTION = db.Column(db.Text)
    
    # Foreign Keys
    ASSET_ID = db.Column(db.Integer, db.ForeignKey('Asset.ASSET_ID'), nullable=False)
    THREAT_ID = db.Column(db.Integer, db.ForeignKey('Threat.THREAT_ID'), nullable=False)
    VULNERABILITY_ID = db.Column(db.Integer, db.ForeignKey('Vulnerability.VULNERABILITY_ID'), nullable=False)
    ASSESSOR_ID = db.Column(db.Integer, db.ForeignKey('User.USER_ID'), nullable=False)
    
    # Risk Scoring (1-5 scale)
    RISK_LIKELIHOOD = db.Column(db.Integer, nullable=False)  # 1=Very Low, 5=Very High
    RISK_IMPACT = db.Column(db.Integer, nullable=False)  # 1=Very Low, 5=Very High
    RISK_SCORE = db.Column(db.Integer)  # likelihood × impact
    RISK_LEVEL = db.Column(db.Text)  # Low, Medium, High, Critical
    
    # Timestamps
    RISK_ASSESSMENT_DATE = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    RISK_REVIEW_DATE = db.Column(db.DateTime)
    RISK_CREATED_AT = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    RISK_UPDATED_AT = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now(timezone.utc))
    
    # Relationships
    asset = db.relationship('Asset', foreign_keys=[ASSET_ID])
    threat = db.relationship('Threat', foreign_keys=[THREAT_ID])
    vulnerability = db.relationship('Vulnerability', foreign_keys=[VULNERABILITY_ID])
    assessor = db.relationship('User', foreign_keys=[ASSESSOR_ID])
    # treatments = db.relationship('Risk_Treatment', lazy=True, cascade='all, delete-orphan')

    
    def calculate_risk(self) -> None:
        """Calculate risk score and level."""
        self.RISK_SCORE = self.RISK_LIKELIHOOD * self.RISK_IMPACT
        if self.RISK_SCORE <= 5: self.RISK_LEVEL = 'Low'
        elif self.RISK_SCORE <= 12: self.RISK_LEVEL = 'Medium'
        elif self.RISK_SCORE <= 19: self.RISK_LEVEL = 'High'
        else: self.RISK_LEVEL = 'Critical'
    
    def __repr__(self) -> str:
        return f'<Risk {self.RISK_TITLE}>'

    @property
    def id(self):
        return self.RISK_ID


    @property
    def title(self):
        return self.RISK_TITLE

    @title.setter
    def title(self, value):
        self.RISK_TITLE = value


    @property
    def description(self):
        return self.RISK_DESCRIPTION

    @description.setter
    def description(self, value):
        self.RISK_DESCRIPTION = value


    @property
    def likelihood(self):
        return self.RISK_LIKELIHOOD

    @likelihood.setter
    def likelihood(self, value):
        self.RISK_LIKELIHOOD = value


    @property
    def impact(self):
        return self.RISK_IMPACT

    @impact.setter
    def impact(self, value):
        self.RISK_IMPACT = value


    @property
    def risk_score(self):
        return self.RISK_SCORE

    @risk_score.setter
    def risk_score(self, value):
        self.RISK_SCORE = value


    @property
    def risk_level(self):
        return self.RISK_LEVEL

    @risk_level.setter
    def risk_level(self, value):
        self.RISK_LEVEL = value


    @property
    def assessment_date(self):
        return self.RISK_ASSESSMENT_DATE

    @assessment_date.setter
    def assessment_date(self, value):
        self.RISK_ASSESSMENT_DATE = value


    @property
    def review_date(self):
        return self.RISK_REVIEW_DATE

    @review_date.setter
    def review_date(self, value):
        self.RISK_REVIEW_DATE = value


    @property
    def created_at(self):
        return self.RISK_CREATED_AT


    @property
    def updated_at(self):
        return self.RISK_UPDATED_AT

    # @updated_at.setter
    # def updated_at(self. value):
    #     self.RISK_UPDATED_AT = value
