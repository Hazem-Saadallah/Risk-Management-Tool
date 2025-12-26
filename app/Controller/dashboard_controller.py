from flask import Blueprint, render_template
from flask_login import login_required
from app.Model.Asset import Asset
from app.Model.Risk import Risk
from app.Model.Risk_Treatment import Risk_Treatment 
from sqlalchemy import func
from app import db

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')


@dashboard_bp.route('/')
@login_required
def index():
    """Main dashboard."""
    # Get statistics
    total_assets = Asset.query.count()
    total_risks = Risk.query.count()
    
    # Risk level counts
    risk_levels = db.session.query(
        Risk.RISK_LEVEL,
        func.count(Risk.RISK_ID)
    ).group_by(Risk.RISK_LEVEL).all()
    
    risk_level_data = {level: count for level, count in risk_levels}
    
    # Treatment status counts
    treatment_status = db.session.query(
        Risk_Treatment.RISK_TREATMENT_STATUS,
        func.count(Risk_Treatment.RISK_TREATMENT_ID)
    ).group_by(Risk_Treatment.RISK_TREATMENT_STATUS).all()
    
    treatment_status_data = {status: count for status, count in treatment_status}
    
    # Recent risks
    recent_risks = Risk.query.order_by(Risk.RISK_CREATED_AT.desc()).limit(5).all()
    
    # Critical risks
    critical_risks = Risk.query.filter_by(RISK_LEVEL='Critical').all()
    
    return render_template('dashboard/index.html',
                         total_assets=total_assets,
                         total_risks=total_risks,
                         risk_level_data=risk_level_data,
                         treatment_status_data=treatment_status_data,
                         recent_risks=recent_risks,
                         critical_risks=critical_risks)
