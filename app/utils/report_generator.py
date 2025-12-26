import io
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from app.Model.Risk import Risk
from app.Model.Asset import Asset
from sqlalchemy import func
from app import db


def generate_excel_report():
    """Generate Excel report of risk assessments."""
    output = io.BytesIO()
    wb = Workbook()
    
    # Summary sheet
    ws_summary = wb.active
    ws_summary.title = "Summary"
    
    # Header
    ws_summary['A1'] = 'Risk Assessment Report'
    ws_summary['A1'].font = Font(size=16, bold=True)
    ws_summary['A2'] = f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'
    
    # Statistics
    total_risks = Risk.query.count()
    total_assets = Asset.query.count()
    
    ws_summary['A4'] = 'Total Assets:'
    ws_summary['B4'] = total_assets
    ws_summary['A5'] = 'Total Risks:'
    ws_summary['B5'] = total_risks
    
    # Risk level distribution
    risk_levels = db.session.query(
        Risk.RISK_LEVEL,
        func.count(Risk.RISK_ID)
    ).group_by(Risk.RISK_LEVEL).all()
    
    ws_summary['A7'] = 'Risk Distribution:'
    row = 8
    for level, count in risk_levels:
        ws_summary[f'A{row}'] = level
        ws_summary[f'B{row}'] = count
        row += 1
    
    # Risks sheet
    ws_risks = wb.create_sheet("Risks")
    
    # Headers
    headers = ['ID', 'Title', 'Asset', 'Threat', 'Vulnerability', 
               'Likelihood', 'Impact', 'Risk Score', 'Risk Level', 'Assessment Date']
    ws_risks.append(headers)
    
    # Header styling
    for cell in ws_risks[1]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
        cell.font = Font(color='FFFFFF', bold=True)
    
    # Data
    risks = Risk.query.all()
    for risk in risks:
        ws_risks.append([
            risk.RISK_ID,
            risk.RISK_TITLE,
            risk.asset.ASSET_NAME if risk.asset else '',
            risk.threat.THREAT_NAME if risk.threat else '',
            risk.vulnerability.VULNERABILITY_NAME if risk.vulnerability else '',
            risk.RISK_LIKELIHOOD,
            risk.RISK_IMPACT,
            risk.RISK_SCORE,
            risk.RISK_LEVEL,
            risk.assessment_date.strftime('%Y-%m-%d') if risk.assessment_date else ''
        ])
    
    # Auto-adjust column widths
    for column in ws_risks.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws_risks.column_dimensions[column_letter].width = adjusted_width
    
    wb.save(output)
    output.seek(0)
    
    return output


def generate_pdf_report():
    """Generate PDF report of risk assessments."""
    output = io.BytesIO()
    doc = SimpleDocTemplate(output, pagesize=A4)
    
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph(f"Risk Assessment Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Date
    date_text = Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal'])
    elements.append(date_text)
    elements.append(Spacer(1, 24))
    
    # Summary statistics
    total_risks = Risk.query.count()
    total_assets = Asset.query.count()
    
    summary_text = f"""
    <b>Summary Statistics:</b><br/>
    Total Assets: {total_assets}<br/>
    Total Risks: {total_risks}<br/>
    """
    elements.append(Paragraph(summary_text, styles['Normal']))
    elements.append(Spacer(1, 24))
    
    # Risk distribution
    risk_levels = db.session.query(
        Risk.RISK_LEVEL, 
        func.count(Risk.RISK_ID)
    ).group_by(Risk.RISK_LEVEL).all()
    
    dist_text = "<b>Risk Distribution:</b><br/>"
    for level, count in risk_levels:
        dist_text += f"{level}: {count}<br/>"
    
    elements.append(Paragraph(dist_text, styles['Normal']))
    elements.append(Spacer(1, 24))
    
    # Risks table
    elements.append(Paragraph("<b>Risk Details:</b>", styles['Heading2']))
    elements.append(Spacer(1, 12))
    
    risks = Risk.query.all()
    
    data = [['Title', 'Asset', 'Likelihood', 'Impact', 'Risk Level']]
    
    for risk in risks:
        data.append([
            risk.title[:30] + '...' if len(risk.title) > 30 else risk.title,
            risk.asset.name[:20] if risk.asset else '',
            str(risk.likelihood),
            str(risk.impact),
            risk.risk_level
        ])
    
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table)
    
    doc.build(elements)
    output.seek(0)
    
    return output
