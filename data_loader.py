import pandas as pd
import numpy as np

# Simulate realistic Egyptian tax/customs invoices (100 rows for demo)
np.random.seed(42)
n_samples = 100
data = {
    'invoice_id': range(1, n_samples + 1),
    'amount': np.random.uniform(1000, 100000, n_samples),  # EGP
    'hs_code': np.random.choice(['080810', '270900', '847130'], n_samples),  # Sample HS codes (fruits, oil, computers)
    'origin_country': np.random.choice(['CN', 'TR', 'SA', 'EG'], n_samples),
    'declared_value': np.random.uniform(800, 95000, n_samples),  # Potential under-valuation
    'description': np.random.choice([
        'Import of fresh apples from China',
        'Crude oil shipment undervalued',  # Fraudulent example
        'Laptops for export'
    ], n_samples)
}

df = pd.DataFrame(data)
df['evasion_suspect'] = np.random.choice([0, 1], n_samples, p=[0.8, 0.2])  # 20% fraud for training

df.to_csv('data/sample_invoices.csv', index=False)
print("Sample tax/customs data loaded and saved to data/sample_invoices.csv")