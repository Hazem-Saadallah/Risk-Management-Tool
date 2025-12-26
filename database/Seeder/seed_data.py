import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app import create_app, db
from app.Model.User import User
from app.Model.Asset import Asset
from app.Model.Threat import Threat
from app.Model.Vulnerability import Vulnerability
from app.Model.Risk import Risk
from app.Model.Risk_Treatment import Risk_Treatment
from datetime import datetime, timedelta, timezone
import random


def seed_users():
    """Seed Users."""
    users = [{
        'username': 'admin',
        'email': 'admin@riskmanagement.com',
        'password': 'admin123',
        'full_name': 'System Administrator',
        'is_admin': True
    }, {
        'username': 'john_doe',
        'email': 'john@example.com',
        'password': 'password123',
        'full_name': 'John Doe',
        'is_admin': False
    }, {
        'username': 'jane_smith',
        'email': 'jane@example.com',
        'password': 'password123',
        'full_name': 'Jane Smith',
        'is_admin': False
    }]
    
    created_users = []
    for user_data in users:
        if not User.query.filter_by(USER_USERNAME=user_data['username']).first():
            user = User(
                USER_USERNAME=user_data['username'],
                USER_EMAIL=user_data['email'],
                USER_FULL_NAME=user_data['full_name'],
                USER_ADMIN=user_data['is_admin']
            )
            user.set_password(user_data['password'])
            db.session.add(user)
            created_users.append(user)
    
    db.session.commit()
    print(f"Created {len(created_users)} users")
    return created_users


def seed_threats():
    """Seed threats."""
    threats_data = [ {
        "THREAT_NAME": "Malware Attack",
        "THREAT_DESCRIPTION": "Malicious software infection",
        "THREAT_CATEGORY": "Cyber",
        "THREAT_SOURCE": "External"
    }, {
        'THREAT_NAME': 'Phishing Attack',
        'THREAT_DESCRIPTION': 'Social engineering via email',
        'THREAT_CATEGORY': 'Social Engineering',
        'THREAT_SOURCE': 'External'
    }, {
        'THREAT_NAME': 'DDoS Attack',
        'THREAT_DESCRIPTION': 'Distributed Denial of Service',
        'THREAT_CATEGORY': 'Network',
        'THREAT_SOURCE': 'External'
    }, {
        'THREAT_NAME': 'Insider Threat',
        'THREAT_DESCRIPTION': 'Malicious insider activity',
        'THREAT_CATEGORY': 'Human',
        'THREAT_SOURCE': 'Internal'
    }, {
        'THREAT_NAME': 'Data Breach',
        'THREAT_DESCRIPTION': 'Unauthorized data access',
        'THREAT_CATEGORY': 'Data',
        'THREAT_SOURCE': 'External'
    }, {
        'THREAT_NAME': 'Ransomware',
        'THREAT_DESCRIPTION': 'Data encryption extortion',
        'THREAT_CATEGORY': 'Cyber',
        'THREAT_SOURCE': 'External'
    }, {
        'THREAT_NAME': 'SQL Injection',
        'THREAT_DESCRIPTION': 'Database exploitation',
        'THREAT_CATEGORY': 'Application',
        'THREAT_SOURCE': 'External'
    }, {
        'THREAT_NAME': 'Natural Disaster',
        'THREAT_DESCRIPTION': 'Fire, flood, earthquake',
        'THREAT_CATEGORY': 'Environmental',
        'THREAT_SOURCE': 'Environmental'
    }, {
        'THREAT_NAME': 'Power Outage',
        'THREAT_DESCRIPTION': 'Loss of electrical power',
        'THREAT_CATEGORY': 'Infrastructure',
        'THREAT_SOURCE': 'Environmental'
    }, {
        'THREAT_NAME': 'Hardware Failure',
        'THREAT_DESCRIPTION': 'Equipment malfunction',
        'THREAT_CATEGORY': 'Technical',
        'THREAT_SOURCE': 'Internal'
    }]
    
    created_threats = []
    for threat_data in threats_data:
        if not Threat.query.filter_by(THREAT_NAME=threat_data['THREAT_NAME']).first():
            threat = Threat(**threat_data)
            db.session.add(threat)
            created_threats.append(threat)
    
    db.session.commit()
    print(f"Created {len(created_threats)} threats")
    return created_threats


def seed_vulnerabilities():
    vulnerabilities_data = [{
        'VULNERABILITY_NAME': 'Outdated Software',
        'VULNERABILITY_DESCRIPTION': 'Software not patched',
        'VULNERABILITY_SEVERITY': 'High'
    }, {
        'VULNERABILITY_NAME': 'Weak Passwords',
        'VULNERABILITY_DESCRIPTION': 'Insufficient password complexity',
        'VULNERABILITY_SEVERITY': 'Medium'
    }, {
        'VULNERABILITY_NAME': 'No Firewall',
        'VULNERABILITY_DESCRIPTION': 'Missing network protection',
        'VULNERABILITY_SEVERITY': 'Critical'
    }, {
        'VULNERABILITY_NAME': 'Unencrypted Data',
        'VULNERABILITY_DESCRIPTION': 'Data transmitted in plaintext',
        'VULNERABILITY_SEVERITY': 'High'
    }, {
        'VULNERABILITY_NAME': 'No Backup System',
        'VULNERABILITY_DESCRIPTION': 'Missing data backup',
        'VULNERABILITY_SEVERITY': 'Critical'
    }, {
        'VULNERABILITY_NAME': 'Insufficient Access Controls',
        'VULNERABILITY_DESCRIPTION': 'Weak authentication',
        'VULNERABILITY_SEVERITY': 'High'
    }, {
        'VULNERABILITY_NAME': 'No Monitoring',
        'VULNERABILITY_DESCRIPTION': 'Lack of security monitoring',
        'VULNERABILITY_SEVERITY': 'Medium'
    }, {
        'VULNERABILITY_NAME': 'Poor Physical Security',
        'VULNERABILITY_DESCRIPTION': 'Inadequate physical controls',
        'VULNERABILITY_SEVERITY': 'Medium'
    }, {
        'VULNERABILITY_NAME': 'Missing Security Training',
        'VULNERABILITY_DESCRIPTION': 'Untrained staff',
        'VULNERABILITY_SEVERITY': 'Medium'
    }, {
        'VULNERABILITY_NAME': 'No Incident Response Plan',
        'VULNERABILITY_DESCRIPTION': 'Missing IR procedures',
        'VULNERABILITY_SEVERITY': 'High'
    }]
    
    created_vulns = []
    for vuln_data in vulnerabilities_data:
        if not Vulnerability.query.filter_by(VULNERABILITY_NAME=vuln_data['VULNERABILITY_NAME']).first():
            vuln = Vulnerability(**vuln_data)
            db.session.add(vuln)
            created_vulns.append(vuln)
    
    db.session.commit()
    print(f"Created {len(created_vulns)} vulnerabilities")
    return created_vulns


def seed_assets(users):
    """Seed assets."""
    assets_data = [{
        'ASSET_NAME': 'Web Server',
        'ASSET_DESCRIPTION': 'Primary web application server',
        'ASSET_ASSET_TYPE': 'Hardware',
        'ASSET_VALUE': 10000,
        'ASSET_CRITICALITY': 'High',
        'ASSET_LOCATION': 'Data Center A'
    }, {
        'ASSET_NAME': 'Database Server',
        'ASSET_DESCRIPTION': 'Customer database',
        'ASSET_ASSET_TYPE': 'Hardware',
        'ASSET_VALUE': 50000,
        'ASSET_CRITICALITY': 'Critical',
        'ASSET_LOCATION': 'Data Center A'
    }, {
        'ASSET_NAME': 'Employee Workstations',
        'ASSET_DESCRIPTION': 'Office computers',
        'ASSET_ASSET_TYPE': 'Hardware',
        'ASSET_VALUE': 30000,
        'ASSET_CRITICALITY': 'Medium',
        'ASSET_LOCATION': 'Office'
    }, {
        'ASSET_NAME': 'Customer Data',
        'ASSET_DESCRIPTION': 'Personal customer information',
        'ASSET_ASSET_TYPE': 'Data',
        'ASSET_VALUE': 100000,
        'ASSET_CRITICALITY': 'Critical',
        'ASSET_LOCATION': 'Database Server'
    }, {
        'ASSET_NAME': 'Financial Records',
        'ASSET_DESCRIPTION': 'Company financial data',
        'ASSET_ASSET_TYPE': 'Data',
        'ASSET_VALUE': 200000,
        'ASSET_CRITICALITY': 'Critical',
        'ASSET_LOCATION': 'File Server'
    }, {
        'ASSET_NAME': 'ERP System',
        'ASSET_DESCRIPTION': 'Enterprise resource planning',
        'ASSET_ASSET_TYPE': 'Software',
        'ASSET_VALUE': 75000,
        'ASSET_CRITICALITY': 'High',
        'ASSET_LOCATION': 'Cloud'
    }, {
        'ASSET_NAME': 'Email Server',
        'ASSET_DESCRIPTION': 'Corporate email system',
        'ASSET_ASSET_TYPE': 'Hardware',
        'ASSET_VALUE': 15000,
        'ASSET_CRITICALITY': 'High',
        'ASSET_LOCATION': 'Data Center B'
    }, {
        'ASSET_NAME': 'Backup Storage',
        'ASSET_DESCRIPTION': 'Backup data repository',
        'ASSET_ASSET_TYPE': 'Hardware',
        'ASSET_VALUE': 20000, 'ASSET_CRITICALITY': 'High',
        'ASSET_LOCATION': 'Data Center B'
    }, {
        'ASSET_NAME': 'Network Router',
        'ASSET_DESCRIPTION': 'Main network router',
        'ASSET_ASSET_TYPE': 'Hardware',
        'ASSET_VALUE': 5000,
        'ASSET_CRITICALITY': 'High',
        'ASSET_LOCATION': 'Network Room'
    }, {
        'ASSET_NAME': 'Mobile Application',
        'ASSET_DESCRIPTION': 'Customer mobile app',
        'ASSET_ASSET_TYPE': 'Software',
        'ASSET_VALUE': 40000,
        'ASSET_CRITICALITY': 'Medium',
        'ASSET_LOCATION': 'CLOUD'
    }]
    
    created_assets = []
    for asset_data in assets_data:
        if not Asset.query.filter_by(ASSET_NAME=asset_data['ASSET_NAME']).first():
            owner = random.choice(users)
            asset = Asset(**asset_data, ASSET_OWNER_ID=owner.USER_ID)
            db.session.add(asset)
            created_assets.append(asset)
    
    db.session.commit()
    print(f"Created {len(created_assets)} assets")
    return created_assets


def seed_risks(assets, threats, vulnerabilities, users):
    """Seed risks."""
    created_risks = []
    
    # Create 15 sample risks
    for i in range(15):
        asset = random.choice(assets)
        threat = random.choice(threats)
        vulnerability = random.choice(vulnerabilities)
        assessor = random.choice(users)
        
        likelihood = random.randint(1, 5)
        impact = random.randint(1, 5)
        
        risk = Risk(
            RISK_TITLE=f'{threat.THREAT_NAME} on {asset.ASSET_NAME}',
            RISK_DESCRIPTION=f'Risk of {threat.THREAT_DESCRIPTION} affecting {asset.ASSET_NAME} due to {vulnerability.VULNERABILITY_NAME}',
            ASSET_ID=asset.ASSET_ID,
            THREAT_ID=threat.THREAT_ID,
            VULNERABILITY_ID=vulnerability.VULNERABILITY_ID,
            RISK_LIKELIHOOD=likelihood,
            RISK_IMPACT=impact,
            ASSESSOR_ID=assessor.USER_ID,
            RISK_ASSESSMENT_DATE=datetime.utcnow() - timedelta(days=random.randint(0, 30))
        )
        
        risk.calculate_risk()
        db.session.add(risk)
        created_risks.append(risk)
    
    db.session.commit()
    print(f"Created {len(created_risks)} risks")
    return created_risks


def seed_risk_treatments(risks):
    """Seed risk treatments."""
    strategies = ['Mitigate', 'Accept', 'Transfer', 'Avoid']
    statuses = ['Pending', 'In Progress', 'Completed']
    
    created_treatments = []
    
    # Add treatments for high and critical risks
    high_critical_risks = [r for r in risks if r.risk_level in ['High', 'Critical']]
    
    for risk in high_critical_risks[:10]:
        strategy = random.choice(strategies)
        
        treatment = Risk_Treatment(
            RISK_ID=risk.RISK_ID,
            RISK_TREATMENT_STRATEGY=strategy,
            RISK_TREATMENT_DESCRIPTION=f'{strategy} strategy for {risk.RISK_TITLE}',
            RISK_TREATMENT_ACTION_PLAN=f'Action plan to {strategy.lower()} the risk',
            RISK_TREATMENT_RESPONSIBLE_PERSON=f'Manager {random.randint(1, 3)}',
            RISK_TREATMENT_STATUS=random.choice(statuses),
            RISK_TREATMENT_IMPLEMENTATION_DATE=datetime.utcnow().date(),
            RISK_TREATMENT_TARGET_COMPLETION_DATE=(datetime.now(timezone.utc) + timedelta(days=random.randint(30, 90))).date(),
            RISK_TREATMENT_ESTIMATED_COST=random.uniform(1000, 50000),
            RISK_TREATMENT_RESIDUAL_LIKELIHOOD=max(1, risk.RISK_LIKELIHOOD - random.randint(1, 2)),
            RISK_TREATMENT_RESIDUAL_IMPACT=max(1, risk.RISK_IMPACT - random.randint(1, 2))
        )
        
        treatment.calculate_residual_risk()
        db.session.add(treatment)
        created_treatments.append(treatment)
    
    db.session.commit()
    print(f"Created {len(created_treatments)} risk treatments")
    return created_treatments


def run_seeders():
    """Run all seeders."""
    print("Starting database seeding...")
    
    # Create app context
    app = create_app('development')
    
    with app.app_context():
        # Clear existing data (optional - comment out to keep existing data)
        # db.drop_all()
        # db.create_all()
        
        # Run seeders
        users = seed_users()
        threats = seed_threats()
        vulnerabilities = seed_vulnerabilities()
        assets = seed_assets(users)
        risks = seed_risks(assets, threats, vulnerabilities, users)
        treatments = seed_risk_treatments(risks)
        
        print("\n=== Seeding Complete ===")
        print(f"Users: {len(users)}")
        print(f"Threats: {len(threats)}")
        print(f"Vulnerabilities: {len(vulnerabilities)}")
        print(f"Assets: {len(assets)}")
        print(f"Risks: {len(risks)}")
        print(f"Treatments: {len(treatments)}")
        print("\nLogin credentials:")
        print("Username: admin, Password: admin123")
        print("Username: john_doe, Password: password123")


if __name__ == '__main__':
    run_seeders()
