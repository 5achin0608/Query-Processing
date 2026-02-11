import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

csv_data = """Date,Open,High,Low,Close
10-03-16,774.25,776.065002,769.5,772.559998
10-04-16,776.030029,778.710022,772.890015,776.429993
10-05-16,779.309998,782.070007,775.650024,776.469971
10-06-16,779,780.47998,775.539978,776.859985
10-07-16,779.659973,779.659973,770.75,775.080017
"""

df = pd.read_csv(StringIO(csv_data))

df['Date'] = pd.to_datetime(df['Date'], format='%m-%d-%y')
df.set_index('Date', inplace=True)

plt.figure(figsize=(10, 6))
df.plot(marker='o')

plt.title('Alphabet Inc. Stock Trends (Oct 3 - Oct 7, 2016)', fontsize=14)
plt.xlabel('Trading Date', fontsize=12)
plt.ylabel('Price (USD)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(title="Price Metrics")

plt.tight_layout()
plt.show()
