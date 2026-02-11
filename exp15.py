# %%
import pandas as pd
import numpy as np
df = pd.DataFrame({
'A': [1, np.nan, np.nan, 4],
'B': [np.nan, np.nan, 3, 4],
'C': [np.nan, 2, np.nan, 4]
})
result = df[df.isnull().sum(axis=1) >= 2]
print(result)