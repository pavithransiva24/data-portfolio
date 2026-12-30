"""Creates SYNTHETIC sales data for a Power BI dashboard."""
import numpy as np, pandas as pd
r = np.random.default_rng(2)
prices = {'Facial': 180, 'Laser': 450, 'Consultation': 100}
rows = [(d.strftime('%Y-%m-%d'), reg, p, n, n * price)
        for d in pd.date_range('2025-01-01', '2025-12-31')
        for reg in ['Selangor', 'Kuala Lumpur', 'Penang']
        for p, price in prices.items() for n in [int(r.poisson(5))]]
pd.DataFrame(rows, columns=['date', 'region', 'product', 'units', 'revenue']).to_csv('sales.csv', index=False)
print(len(rows), 'rows written')
