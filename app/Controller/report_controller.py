from flask import Blueprint, render_template, send_file, flash
from flask_login import login_required
from app.Model.Risk import Risk
from app.Model.Asset import Asset
from app.utils.report_generator import generate_excel_report, generate_pdf_report
import io

report_bp = Blueprint('report', __name__, url_prefix='/reports')


@report_bp.route('/')
@login_required
def index():
    """Reports page."""
    return render_template('reports/index.html')


@report_bp.route('/excel')
@login_required
def export_excel():
    """Export risk report to Excel."""
    try:
        output = generate_excel_report()
        
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name='risk_assessment_report.xlsx'
        )
    except Exception as e:
        flash(f'Error generating Excel report: {str(e)}', 'danger')
        return redirect(url_for('report.index'))


@report_bp.route('/pdf')
@login_required
def export_pdf():
    """Export risk report to PDF."""
    try:
        output = generate_pdf_report()
        
        return send_file(
            output,
            mimetype='application/pdf',
            as_attachment=True,
            download_name='risk_assessment_report.pdf'
        )
    except Exception as e:
        flash(f'Error generating PDF report: {str(e)}', 'danger')
        return redirect(url_for('report.index'))
