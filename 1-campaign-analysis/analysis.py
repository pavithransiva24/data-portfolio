"""Did an ad campaign lift sales? All data is SYNTHETIC."""
import sqlite3, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = np.random.default_rng(1)
rows = []
for d in pd.date_range('2025-01-01', '2025-06-30'):
    for p, base in [('Facial', 20), ('Laser', 12), ('Consultation', 30)]:
        boost = 1.3 if p == 'Laser' and d.month >= 5 else 1.0   # campaign starts 1 May
        rows.append((d.strftime('%Y-%m-%d'), p, int(r.poisson(base * boost))))
df = pd.DataFrame(rows, columns=['date', 'product', 'units'])
df.to_csv('sales.csv', index=False)
db = sqlite3.connect(':memory:'); df.to_sql('sales', db, index=False)
q = """SELECT product,
 AVG(CASE WHEN date BETWEEN '2025-03-01' AND '2025-04-30' THEN units END) AS before,
 AVG(CASE WHEN date >= '2025-05-01' THEN units END) AS during
FROM sales GROUP BY product"""
out = pd.read_sql(q, db)
out['change_pct'] = ((out.during / out.before - 1) * 100).round(1)
print(out.round(2).to_string(index=False))
out.plot.bar(x='product', y=['before', 'during'], rot=0, title='Average daily units (synthetic)')
plt.tight_layout(); plt.savefig('chart.png', dpi=120)
