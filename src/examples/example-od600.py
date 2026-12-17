import micropip

await micropip.install(['matplotlib', 'numpy', 'scipy'])


import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from datetime import datetime, timedelta

# --- Input data ---
times = ["18:00", "11:09+1", "13:51+1", "16:12+1"]
flask_1 = [0, 0.08, 0.11, 0.18]
flask_2 = [0, 0.11, 0.14, 0.23]

target_OD = 0.6

# --- Convert times to elapsed hours ---
# +1 indicates the following day
start = datetime(2026, 11, 16, 18, 0)

def parse_time(t):
    parts = t.split("+")
    clock = datetime.strptime(parts[0], "%H:%M")
    days = int(parts[1]) if len(parts) > 1 else 0

    dt = start.replace(
        hour=clock.hour,
        minute=clock.minute
    ) + timedelta(days=days)

    return (dt - start).total_seconds() / 3600

hours = np.array([parse_time(t) for t in times])

# --- Exponential growth model ---
# OD = A * exp(k*t)
def exponential(t, A, k):
    return A * np.exp(k * t)

plt.figure(figsize=(10, 6))

for label, values, color in [
    ("Flask 1", flask_1, "blue"),
    ("Flask 2", flask_2, "orange")
]:
    od = np.array(values)

    # Exclude zero OD values for exponential fitting
    mask = od > 0
    t_fit = hours[mask]
    od_fit = od[mask]

    # Fit exponential growth
    popt, _ = curve_fit(
        exponential, t_fit, od_fit,
        p0=[0.01, 0.1],
        maxfev=10000
    )

    A, k = popt

    # Calculate time to reach OD 0.6
    predicted_hour = np.log(target_OD / A) / k
    predicted_datetime = start + timedelta(
        hours=float(predicted_hour)
    )

    print(f"\n{label}")
    print(f"Growth rate: {k:.4f} per hour")
    print(f"OD 0.6 after: {predicted_hour:.2f} hours")
    print(
        "Predicted time:",
        predicted_datetime.strftime("%d %b, %H:%M")
    )

    # Plot observed data
    plt.scatter(hours, od, color=color, s=65,
                label=f"{label} observed")

    # Plot fitted curve up to prediction
    t_curve = np.linspace(
        t_fit.min(), predicted_hour, 300
    )
    plt.plot(
        t_curve, exponential(t_curve, *popt),
        "--", color=color,
        label=f"{label} exponential fit"
    )

    # Mark predicted OD 0.6
    plt.scatter(
        predicted_hour, target_OD,
        color=color, marker="x", s=120
    )

    plt.annotate(
        predicted_datetime.strftime("%d %b %H:%M"),
        (predicted_hour, target_OD),
        xytext=(5, 12 if label == "Flask 1" else -20),
        textcoords="offset points",
        color=color
    )

# Target OD line
plt.axhline(
    target_OD, color="red", linestyle=":",
    label="Target OD = 0.6"
)

plt.xlabel("Hours since 6 PM on day 1")
plt.ylabel("Optical Density (OD)")
plt.title("Flask Growth and Predicted Time to OD 0.6")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


