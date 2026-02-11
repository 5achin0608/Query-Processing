import pandas as pd
import matplotlib.pyplot as plt
data = {
'Date': ['2016-10-03', '2016-10-04', '2016-10-05', '2016-10-06', '2016-10-07'],
'Close': [772.56, 776.43, 776.47, 776.86, 775.08],
'Volume': [1284100, 1431700, 1322500, 1565300, 1911400]
}
df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])
plt.scatter(df['Close'], df['Volume'])
plt.xlabel("Closing Price")
plt.ylabel("Trading Volume")
plt.title("Alphabet Inc. Stock Price vs Trading Volume")
plt.show()