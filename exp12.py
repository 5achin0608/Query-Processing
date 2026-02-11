import sys
import subprocess

try:
    import jinja2
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "jinja2"])
    import jinja2

import pandas as pd
import numpy as np

df = pd.DataFrame(
    np.random.randn(10, 4),
    columns=['A', 'B', 'C', 'D']
)

styled_df = df.style.set_properties(**{
    'background-color': 'black',
    'color': 'yellow'
})

styled_df.to_html("styled_table.html")

print("styled_table.html generated")
