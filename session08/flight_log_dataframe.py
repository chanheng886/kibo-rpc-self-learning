import pandas as pd

data = {
    "time_sec" : [1.0, 2.0, 3.0, 4.0],
    "x" : [10.00, 10.15, 10.35, 10.50],
    "-y" : [-4.00, -4.05, -4.12, -4.20],
    "drift_error" : [0.01, 0.04, 0.08, 0.02]
}

df = pd.DataFrame(data)

print(df.describe())
