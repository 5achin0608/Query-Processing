import pandas as pd
import matplotlib.pyplot as plt
data = {
'Date': ['2016-10-03', '2016-10-04', '2016-10-05', '2016-10-06', '2016-10-07'],
'Volume': [1284100, 1431700, 1322500, 1565300, 1911400]
}
df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)
df['Volume'].plot(kind='bar')
plt.xlabel("Date")
plt.ylabel("Trading Volume")
plt.title("Alphabet Inc. Trading Volume")
plt.show()