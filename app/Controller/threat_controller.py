from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.Model.Threat import Threat

threat_bp = Blueprint('threat', __name__, url_prefix='/threat')


@threat_bp.route('/')
@login_required
def index():
    """List all threats."""
    threats = Threat.query.all()
    return render_template('threats/index.html', threats=threats)


@threat_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Create new threat."""
    if request.method == 'POST':
        threat = Threat(
            THREAT_NAME=request.form.get('name'),
            THREAT_DESCRIPTION=request.form.get('description'),
            THREAT_CATEGORY=request.form.get('category'),
            THREAT_SOURCE=request.form.get('source')
        )
        
        db.session.add(threat)
        db.session.commit()
        
        flash('Threat created successfully!', 'success')
        return redirect(url_for('threat.index'))
    
    return render_template('threats/create.html')


@threat_bp.route('/<int:threat_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(threat_id):
    """Edit existing threat."""
    threat = Threat.query.get_or_404(threat_id)
    
    if request.method == 'POST':
        threat.THREAT_NAME = request.form.get('name')
        threat.THREAT_DESCRIPTION = request.form.get('description')
        threat.THREAT_CATEGORY = request.form.get('category')
        threat.THREAT_SOURCE = request.form.get('source')
        
        db.session.commit()
        
        flash('Threat updated successfully!', 'success')
        return redirect(url_for('threat.index'))
    
    return render_template('threats/edit.html', threat=threat)


@threat_bp.route('/<int:threat_id>/delete', methods=['POST'])
@login_required
def delete(threat_id):
    """Delete threat."""
    threat = Threat.query.get_or_404(threat_id)
    
    # Check if threat is used in any risk assessments
    if threat.risks:
        flash('Cannot delete threat that is used in risk assessments!', 'danger')
        return redirect(url_for('threat.index'))
    
    db.session.delete(threat)
    db.session.commit()
    
    flash('Threat deleted successfully!', 'success')
    return redirect(url_for('threat.index'))
