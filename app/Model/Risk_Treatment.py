from datetime import datetime
from app import db


class Risk_Treatment(db.Model):
    __tablename__ = 'Risk_Treatment'
    
    RISK_TREATMENT_ID = db.Column(db.Integer, primary_key=True)
    RISK_ID = db.Column(db.Integer, db.ForeignKey('Risk.RISK_ID'), nullable=False)
    
    # Treatment Strategy
    RISK_TREATMENT_STRATEGY = db.Column(db.Text, nullable=False)  # Mitigate, Accept, Transfer, Avoid
    RISK_TREATMENT_DESCRIPTION = db.Column(db.Text)
    RISK_TREATMENT_ACTION_PLAN = db.Column(db.Text)
    
    # Responsible Party
    RISK_TREATMENT_RESPONSIBLE_PERSON = db.Column(db.Text)
    
    # Timeline
    RISK_TREATMENT_IMPLEMENTATION_DATE = db.Column(db.Date)
    RISK_TREATMENT_TARGET_COMPLETION_DATE = db.Column(db.Date)
    RISK_TREATMENT_ACTUAL_COMPLETION_DATE = db.Column(db.Date)
    
    # Status
    RISK_TREATMENT_STATUS = db.Column(db.Text, default='Pending')  # Pending, In Progress, Completed
    
    # Residual Risk (after treatment)
    RISK_TREATMENT_RESIDUAL_LIKELIHOOD = db.Column(db.Integer)
    RISK_TREATMENT_RESIDUAL_IMPACT = db.Column(db.Integer)
    RISK_TREATMENT_RESIDUAL_RISK_SCORE = db.Column(db.Integer)
    
    # Budget
    RISK_TREATMENT_ESTIMATED_COST = db.Column(db.Float)
    RISK_TREATMENT_ACTUAL_COST = db.Column(db.Float)
    
    RISK_TREATMENT_CREATED_AT = db.Column(db.DateTime, default=datetime.utcnow)
    RISK_TREATMENT_UPDATED_AT = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    risk = db.relationship('Risk', foreign_keys=[RISK_ID])
    
    def calculate_residual_risk(self) -> None:
        """Calculate residual risk score."""
        if self.RISK_TREATMENT_RESIDUAL_LIKELIHOOD and self.RISK_TREATMENT_RESIDUAL_IMPACT:
            self.RISK_TREATMENT_RESIDUAL_RISK_SCORE = self.RISK_TREATMENT_RESIDUAL_LIKELIHOOD * self.RISK_TREATMENT_RESIDUAL_IMPACT
    
    def __repr__(self) -> str:
        return f'<Risk_Treatment {self.RISK_TREATMENT_STRATEGY} for Risk {self.RISK_ID}>'

  
    @property
    def id(self):
        return self.RISK_TREATMENT_ID
    
    @property
    def strategy(self):
        return self.RISK_TREATMENT_STRATEGY
    
    @property
    def description(self):
        return self.RISK_TREATMENT_DESCRIPTION
    
    @property
    def action_plan(self):
        return self.RISK_TREATMENT_ACTION_PLAN
    
    @property
    def responsible_person(self):
        return self.RISK_TREATMENT_RESPONSIBLE_PERSON
    
    @property
    def implementation_date(self):
        return self.RISK_TREATMENT_IMPLEMENTATION_DATE
    
    @property
    def target_completion_date(self):
        return self.RISK_TREATMENT_TARGET_COMPLETION_DATE
    
    @property
    def actual_completion_date(self):
        return self.RISK_TREATMENT_ACTUAL_COMPLETION_DATE
    
    @property
    def status(self):
        return self.RISK_TREATMENT_STATUS
    
    @property
    def residual_likelihood(self):
        return self.RISK_TREATMENT_RESIDUAL_LIKELIHOOD
    
    @property
    def residual_impact(self):
        return self.RISK_TREATMENT_RESIDUAL_IMPACT
    
    @property
    def residual_risk_score(self):
        return self.RISK_TREATMENT_RESIDUAL_RISK_SCORE
    
    @property
    def estimated_cost(self):
        return self.RISK_TREATMENT_ESTIMATED_COST
    
    @property
    def actual_cost(self):
        return self.RISK_TREATMENT_ACTUAL_COST
