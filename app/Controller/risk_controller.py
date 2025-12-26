from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.Model.Risk import Risk
from app.Model.Asset import Asset
from app.Model.Threat import Threat
from app.Model.Vulnerability import Vulnerability
from app.Model.Risk_Treatment import Risk_Treatment
from sqlalchemy import func

risk_bp = Blueprint('risk', __name__, url_prefix='/risks')


@risk_bp.route('/')
@login_required
def index():
    """List all risks."""
    risks = Risk.query.all()
    return render_template('risks/index.html', risks=risks)


@risk_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Create new risk assessment."""
    if request.method == 'POST':
        risk = Risk(
            RISK_TITLE=request.form.get('title'),
            RISK_DESCRIPTION=request.form.get('description'),
            ASSET_ID=request.form.get('asset_id'),
            THREAT_ID=request.form.get('threat_id'),
            VULNERABILITY_ID=request.form.get('vulnerability_id'),
            RISK_LIKELIHOOD=int(request.form.get('likelihood')),
            RISK_IMPACT=int(request.form.get('impact')),
            ASSESSOR_ID=current_user.id
        )
        
        risk.calculate_risk()
        
        db.session.add(risk)
        db.session.commit()
        
        flash('Risk assessment created successfully!', 'success')
        return redirect(url_for('risk.index'))
    
    # Get data for dropdowns
    assets = Asset.query.all()
    threats = Threat.query.all()
    vulnerabilities = Vulnerability.query.all()
    
    return render_template('risks/create.html', 
                         assets=assets, 
                         threats=threats, 
                         vulnerabilities=vulnerabilities)


@risk_bp.route('/<int:risk_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(risk_id):
    """Edit risk assessment."""
    risk = Risk.query.get_or_404(risk_id)
    
    if request.method == 'POST':
        risk.title = request.form.get('title')
        risk.description = request.form.get('description')
        risk.asset_id = request.form.get('asset_id')
        risk.threat_id = request.form.get('threat_id')
        risk.vulnerability_id = request.form.get('vulnerability_id')
        risk.likelihood = int(request.form.get('likelihood'))
        risk.impact = int(request.form.get('impact'))
        
        risk.calculate_risk()
        
        db.session.commit()
        
        flash('Risk assessment updated successfully!', 'success')
        return redirect(url_for('risk.index'))
    
    assets = Asset.query.all()
    threats = Threat.query.all()
    vulnerabilities = Vulnerability.query.all()
    
    return render_template('risks/edit.html', 
                         risk=risk,
                         assets=assets, 
                         threats=threats, 
                         vulnerabilities=vulnerabilities)


@risk_bp.route('/<int:risk_id>/treatment', methods=['GET', 'POST'])
@login_required
def treatment(risk_id):
    """Add/edit risk treatment."""
    risk = Risk.query.get_or_404(risk_id)
    
    if request.method == 'POST':
        treatment = Risk_Treatment(
            RISK_ID=risk_id,
            RISK_TREATMENT_STRATEGY=request.form.get('strategy'),
            RISK_TREATMENT_DESCRIPTION=request.form.get('description'),
            RISK_TREATMENT_ACTION_PLAN=request.form.get('action_plan'),
            RISK_TREATMENT_RESPONSIBLE_PERSON=request.form.get('responsible_person'),
            RISK_TREATMENT_STATUS=request.form.get('status', 'Pending'),
            RISK_TREATMENT_ESTIMATED_COST=float(request.form.get('estimated_cost', 0))
        )
        
        db.session.add(treatment)
        db.session.commit()
        
        flash('Risk treatment added successfully!', 'success')
        return redirect(url_for('risk.index'))
    
    return render_template('risks/treatment.html', risk=risk)


@risk_bp.route('/matrix')
@login_required
def matrix():
    """Display risk matrix."""
    risks = Risk.query.all()
    
    # Create matrix data
    matrix_data = [[[] for _ in range(5)] for _ in range(5)]
    
    for risk in risks:
        likelihood_idx = risk.likelihood - 1
        impact_idx = risk.impact - 1
        matrix_data[4 - likelihood_idx][impact_idx].append(risk)
    
    return render_template('risks/matrix.html', matrix_data=matrix_data)


@risk_bp.route('/<int:risk_id>/delete', methods=['POST'])
@login_required
def delete(risk_id):
    """Delete risk."""
    risk = Risk.query.get_or_404(risk_id)
    
    db.session.delete(risk)
    db.session.commit()
    
    flash('Risk deleted successfully!', 'success')
    return redirect(url_for('risk.index'))
