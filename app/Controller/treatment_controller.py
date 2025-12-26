from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.Model.Risk import Risk
from app.Model.Risk_Treatment import Risk_Treatment
from datetime import datetime

treatment_bp = Blueprint('treatment', __name__, url_prefix='/treatment')


@treatment_bp.route('/')
@login_required
def index():
    """List all risk treatments."""
    treatments = Risk_Treatment.query.all()
    
    # Get risks without treatments
    risks_with_treatments = [t.RISK_ID for t in treatments]
    risks_without_treatment = Risk.query.filter(~Risk.RISK_ID.in_(risks_with_treatments)).all()
    
    return render_template('treatments/index.html', 
                         treatments=treatments,
                         risks_without_treatment=risks_without_treatment)


@treatment_bp.route('/create/<int:risk_id>', methods=['GET', 'POST'])
@login_required
def create(risk_id):
    """Create treatment for a risk."""
    risk = Risk.query.get_or_404(risk_id)
    
    # Check if treatment already exists
    existing_treatment = Risk_Treatment.query.filter_by(RISK_ID=risk_id).first()
    if existing_treatment:
        flash('This risk already has a treatment plan!', 'warning')
        return redirect(url_for('treatment.edit', treatment_id=existing_treatment.id))
    
    if request.method == 'POST':
        # Parse dates
        implementation_date = request.form.get('implementation_date')
        target_date = request.form.get('target_completion_date')
        actual_date = request.form.get('actual_completion_date')
        
        treatment = Risk_Treatment(
            RISK_ID=risk_id,
            RISK_TREATMENT_STRATEGY=request.form.get('strategy'),
            RISK_TREATMENT_DESCRIPTION=request.form.get('description'),
            RISK_TREATMENT_ACTION_PLAN=request.form.get('action_plan'),
            RISK_TREATMENT_RESPONSIBLE_PERSON=request.form.get('responsible_person'),
            RISK_TREATMENT_STATUS=request.form.get('status'),
            RISK_TREATMENT_IMPLEMENTATION_DATE=datetime.strptime(implementation_date, '%Y-%m-%d').date() if implementation_date else None,
            RISK_TREATMENT_TARGET_COMPLETION_DATE=datetime.strptime(target_date, '%Y-%m-%d').date() if target_date else None,
            RISK_TREATMENT_ACTUAL_COMPLETION_DATE=datetime.strptime(actual_date, '%Y-%m-%d').date() if actual_date else None,
            RISK_TREATMENT_ESTIMATED_COST=float(request.form.get('estimated_cost', 0) or 0),
            RISK_TREATMENT_ACTUAL_COST=float(request.form.get('actual_cost', 0) or 0),
            RISK_TREATMENT_RESIDUAL_LIKELIHOOD=int(request.form.get('residual_likelihood')) if request.form.get('residual_likelihood') else None,
            RISK_TREATMENT_RESIDUAL_IMPACT=int(request.form.get('residual_impact')) if request.form.get('residual_impact') else None
        )
        
        treatment.calculate_residual_risk()
        
        db.session.add(treatment)
        db.session.commit()
        
        flash('Treatment plan created successfully!', 'success')
        return redirect(url_for('treatment.index'))
    
    return render_template('treatments/create.html', risk=risk)


@treatment_bp.route('/<int:treatment_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(treatment_id):
    """Edit existing treatment."""
    treatment = Risk_Treatment.query.get_or_404(treatment_id)
    risk = Risk.query.get_or_404(treatment.RISK_ID)
    
    if request.method == 'POST':
        # Parse dates
        implementation_date = request.form.get('implementation_date')
        target_date = request.form.get('target_completion_date')
        actual_date = request.form.get('actual_completion_date')
        
        treatment.RISK_TREATMENT_STRATEGY = request.form.get('strategy')
        treatment.RISK_TREATMENT_DESCRIPTION = request.form.get('description')
        treatment.RISK_TREATMENT_ACTION_PLAN = request.form.get('action_plan')
        treatment.RISK_TREATMENT_RESPONSIBLE_PERSON = request.form.get('responsible_person')
        treatment.RISK_TREATMENT_STATUS = request.form.get('status')
        treatment.RISK_TREATMENT_IMPLEMENTATION_DATE = datetime.strptime(implementation_date, '%Y-%m-%d').date() if implementation_date else None
        treatment.RISK_TREATMENT_TARGET_COMPLETION_DATE = datetime.strptime(target_date, '%Y-%m-%d').date() if target_date else None
        treatment.RISK_TREATMENT_ACTUAL_COMPLETION_DATE = datetime.strptime(actual_date, '%Y-%m-%d').date() if actual_date else None
        treatment.RISK_TREATMENT_ESTIMATED_COST = float(request.form.get('estimated_cost', 0) or 0)
        treatment.RISK_TREATMENT_ACTUAL_COST = float(request.form.get('actual_cost', 0) or 0)
        treatment.RISK_TREATMENT_RESIDUAL_LIKELIHOOD = int(request.form.get('residual_likelihood')) if request.form.get('residual_likelihood') else None
        treatment.RISK_TREATMENT_RESIDUAL_IMPACT = int(request.form.get('residual_impact')) if request.form.get('residual_impact') else None
        
        treatment.calculate_residual_risk()
        
        db.session.commit()
        
        flash('Treatment plan updated successfully!', 'success')
        return redirect(url_for('treatment.index'))
    
    return render_template('treatments/edit.html', treatment=treatment, risk=risk)


@treatment_bp.route('/<int:treatment_id>/delete', methods=['POST'])
@login_required
def delete(treatment_id):
    """Delete treatment."""
    treatment = Risk_Treatment.query.get_or_404(treatment_id)
    
    db.session.delete(treatment)
    db.session.commit()
    
    flash('Treatment plan deleted successfully!', 'success')
    return redirect(url_for('treatment.index'))


@treatment_bp.route('/<int:treatment_id>/view')
@login_required
def view(treatment_id):
    """View treatment details."""
    treatment = Risk_Treatment.query.get_or_404(treatment_id)
    risk = Risk.query.get_or_404(treatment.RISK_ID)
    
    return render_template('treatments/view.html', treatment=treatment, risk=risk)
