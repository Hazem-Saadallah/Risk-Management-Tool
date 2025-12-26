from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.Model.Asset import Asset

asset_bp = Blueprint('asset', __name__, url_prefix='/assets')


@asset_bp.route('/')
@login_required
def index():
    """List all assets."""
    assets = Asset.query.all()
    return render_template('assets/index.html', assets=assets)


@asset_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Create new asset."""
    if request.method == 'POST':
        asset = Asset(
            ASSET_NAME=request.form.get('name'),
            ASSET_DESCRIPTION=request.form.get('description'),
            ASSET_ASSET_TYPE=request.form.get('asset_type'),
            ASSET_VALUE=float(request.form.get('value', 0)),
            ASSET_CRITICALITY=request.form.get('criticality'),
            ASSET_LOCATION=request.form.get('location'),
            ASSET_OWNER_ID=current_user.id
        )
        
        db.session.add(asset)
        db.session.commit()
        
        flash('Asset created successfully!', 'success')
        return redirect(url_for('asset.index'))
    
    return render_template('assets/create.html')


@asset_bp.route('/<int:asset_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(asset_id):
    """Edit asset."""
    asset = Asset.query.get_or_404(asset_id)
    
    if request.method == 'POST':
        asset.name = request.form.get('name')
        asset.description = request.form.get('description')
        asset.asset_type = request.form.get('asset_type')
        asset.value = float(request.form.get('value', 0))
        asset.criticality = request.form.get('criticality')
        asset.location = request.form.get('location')
        
        db.session.commit()
        
        flash('Asset updated successfully!', 'success')
        return redirect(url_for('asset.index'))
    
    return render_template('assets/edit.html', asset=asset)


@asset_bp.route('/<int:asset_id>/delete', methods=['POST'])
@login_required
def delete(asset_id):
    """Delete asset."""
    asset = Asset.query.get_or_404(asset_id)
    
    db.session.delete(asset)
    db.session.commit()
    
    flash('Asset deleted successfully!', 'success')
    return redirect(url_for('asset.index'))
