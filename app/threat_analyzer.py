import random

def analyze_logs(log_text):
    """
    Mock threat analyzer.
    Input: log_text string
    Output: JSON threat report
    """
    threats_detected = []

    if "failed login" in log_text.lower():
        threats_detected.append({
            "type": "Multiple Failed Logins",
            "description": "Possible brute-force attack",
            "recommendation": "Enable IP block & MFA",
            "confidence": round(random.uniform(0.8,0.95),2),
            "risk": "Medium"
        })

    if "public bucket" in log_text.lower():
        threats_detected.append({
            "type": "Public S3 Bucket",
            "description": "Sensitive files publicly accessible",
            "recommendation": "Restrict bucket access immediately",
            "confidence": round(random.uniform(0.9,0.99),2),
            "risk": "High"
        })

    if "weak password" in log_text.lower():
        threats_detected.append({
            "type": "Weak Password",
            "description": "Admin account with weak password",
            "recommendation": "Force password update",
            "confidence": round(random.uniform(0.8,0.9),2),
            "risk": "Medium"
        })

    return {
        "threats_detected": len(threats_detected),
        "threats": threats_detected,
        "scan_date": "2025-12-01"
    }
