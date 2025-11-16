import json
import pandas as pd
from datetime import datetime

# Load processed data
df = pd.read_csv('data/processed_invoices.csv')

# Generate alerts for high-risk (>70%)
high_risk = df[df['risk_score'] > 70]
alerts = high_risk[['invoice_id', 'risk_score', 'description']].to_dict('records')

evasion_report = {
    "last_update": datetime.now().isoformat(),
    "total_invoices": len(df),
    "high_risk_count": len(high_risk),
    "alerts": [
        {
            "invoice_id": alert['invoice_id'],
            "risk_score": round(alert['risk_score'], 2),
            "description": alert['description'],
            "mitigation": "Audit declaration and verify HS code with UN Comtrade API"
        }
        for alert in alerts
    ]
}

with open('data/evasion_report.json', 'w') as f:
    json.dump(evasion_report, f, indent=4)

print(f"Generated {len(alerts)} high-risk alerts in data/evasion_report.json")