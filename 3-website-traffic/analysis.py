"""When do visitors click? All data is SYNTHETIC."""
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = np.random.default_rng(3)
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
rows = [(d.strftime('%Y-%m-%d'), days[d.dayofweek], h, int(r.poisson(8 * (1.6 if 19 <= h <= 22 else 1) * (1.3 if d.dayofweek >= 5 else 1))))
        for d in pd.date_range('2025-01-01', '2025-03-31') for h in range(24)]
df = pd.DataFrame(rows, columns=['date', 'day', 'hour', 'clicks']); df.to_csv('clicks.csv', index=False)
t = df.pivot_table(index='day', columns='hour', values='clicks', aggfunc='mean').reindex(days)
print(df.groupby('hour').clicks.mean().nlargest(4).round(1))
print(df.groupby('day').clicks.mean().reindex(days).round(1))
plt.figure(figsize=(10, 4)); plt.imshow(t, aspect='auto'); plt.colorbar(label='average clicks')
plt.yticks(range(7), days); plt.xlabel('hour of day'); plt.title('Click heatmap (synthetic)')
plt.tight_layout(); plt.savefig('heatmap.png', dpi=120)
