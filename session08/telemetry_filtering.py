import numpy as np
import pandas as pd

data = {
    "time_sec" : [1.0, 2.0, 3.0, 4.0],
        "x" : [10.00, 10.15, 10.35, 10.50],
        "-y" : [-4.00, -4.05, -4.12, -4.20],
        "drift_error" : [0.01, 0.04, 0.08, 0.02]
}
df = pd.DataFrame(data)

# Find all timestamps where drift exceded 5 cm
high_drift = df[df["drift_error"] > 0.05]
print(f"Drift warnings detected: {len(high_drift)}")

# Compute discrete flight velocity
dt = df["time_sec"].diff()
dx = np.sqrt(df["x"].diff()**2 + df["-y"].diff()**2)
veloctities = dx / dt

print(f"Max velocity: {veloctities.max():.2f} m/s")
print("High drift samples: ")
print(high_drift[["time_sec", "drift_error"]])