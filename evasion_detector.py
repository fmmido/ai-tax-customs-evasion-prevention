import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.feature_extraction.text import TfidfVectorizer
from transformers import pipeline
import joblib

# Load data
df = pd.read_csv('data/sample_invoices.csv')

# Anomaly detection on numerical features
features = ['amount', 'declared_value']
iso_forest = IsolationForest(contamination=0.2, random_state=42)
df['anomaly_score'] = iso_forest.fit_predict(df[features])
df['anomaly'] = df['anomaly_score'] == -1  # -1 = anomaly (suspected evasion)

# NLP: Classify descriptions for fraud (using zero-shot)
classifier = pipeline('zero-shot-classification', model='facebook/bart-large-mnli')
descriptions = df['description'].tolist()
results = classifier(descriptions, candidate_labels=['legitimate', 'fraudulent'])
df['nlp_risk'] = [r['labels'][0] == 'fraudulent' for r in results]
df['risk_score'] = (df['anomaly'].astype(int) + df['nlp_risk'].astype(int)) / 2 * 100  # 0-100%

# Save model
joblib.dump(iso_forest, 'models/isolation_forest.pkl')
df.to_csv('data/processed_invoices.csv', index=False)
print("Evasion detection model trained and risks calculated")