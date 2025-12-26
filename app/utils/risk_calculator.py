def calculate_risk_score(likelihood: int, impact: int) -> tuple:
    """
    Calculate risk score and level.
    
    Args:
        likelihood: Likelihood value (1-5)
        impact: Impact value (1-5)
    
    Returns:
        Tuple of (risk_score, risk_level)
    """
    risk_score = likelihood * impact
    
    if risk_score <= 5:
        risk_level = 'Low'
    elif risk_score <= 12:
        risk_level = 'Medium'
    elif risk_score <= 19:
        risk_level = 'High'
    else:
        risk_level = 'Critical'
    
    return risk_score, risk_level


def get_risk_color(risk_level: str) -> str:
    """
    Get color code for risk level.
    
    Args:
        risk_level: Risk level string
    
    Returns:
        Color code
    """
    colors = {
        'Low': '#28a745',      # Green
        'Medium': '#ffc107',   # Yellow
        'High': '#fd7e14',     # Orange
        'Critical': '#dc3545'  # Red
    }
    return colors.get(risk_level, '#6c757d')
