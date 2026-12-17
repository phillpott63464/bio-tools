import re
from datetime import timedelta

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit


def elapsed_hours(labels, start):
    values = []
    for label in labels:
        match = re.fullmatch(r"(\d{1,2}):(\d{2})(?:\+(\d+))?", label)
        if not match:
            raise ValueError("Use HH:MM times, with +1 for the next day (for example 11:09+1).")
        h, m, day = map(int, (match[1], match[2], match[3] or 0))
        if h > 23 or m > 59:
            raise ValueError("Hours must be 0–23 and minutes 0–59.")
        value = day * 24 + h + m / 60 - start.hour - start.minute / 60
        values.append(value)
    hours = np.array(values)
    if (hours < 0).any() or (np.diff(hours) <= 0).any():
        raise ValueError("Times must be after the start and strictly increasing. Add +1, +2, etc. for later days.")
    return hours

def plot_growth(names, labels, data, start, target, fit_from):
    hours = elapsed_hours(labels, start)
    fig, ax = plt.subplots(figsize=(10, 5), layout="constrained")
    rows = []
    messages = []
    for i, name in enumerate(names):
        od = data[:, i]
        color = ["#168577", "#db8842", "#647ac0", "#b25a83"][i % 4]
        ax.scatter(hours, od, color=color, label=f"{name} observed", s=40)
        mask = (od > 0) & (hours >= fit_from)
        if mask.sum() < 3:
            messages.append(f"{name}: include at least three positive measurements in the fit window.")
            continue
        t, y = hours[mask], od[mask]
        origin = t[0]
        slope, intercept = np.polyfit(t - origin, np.log(y), 1)
        def model(t, log_a, k):
            return np.exp(np.clip(log_a + k * t, -700, 700))
        try:
            params, _ = curve_fit(model, t - origin, y, p0=[intercept, slope], maxfev=10000)
            log_a, k = params
            if not np.isfinite(params).all() or k <= 1e-9:
                raise ValueError("No positive growth trend; target time is unavailable.")
            prediction = float((np.log(target) - log_a) / k + origin)
            when = start + timedelta(hours=prediction)
        except (RuntimeError, ValueError, OverflowError) as error:
            messages.append(f"{name}: unable to predict — {error}")
            continue
        residual = np.sum((y - model(t - origin, *params)) ** 2)
        total = np.sum((y - y.mean()) ** 2)
        r2 = 1 - residual / total if total else float("nan")
        status = "Extrapolated" if prediction > hours[-1] else "At or before latest observation"
        rows.append({"Culture": name, "Target time": when.strftime("%d %b %Y, %H:%M"), "Hours from start": round(prediction, 2), "Doubling time (h)": round(float(np.log(2) / k), 2), "Growth rate (1/h)": round(float(k), 4), "R²": round(float(r2), 4), "Status": status})
        curve = np.linspace(t.min(), max(hours[-1], min(prediction, hours[-1] + 168)), 300)
        ax.plot(curve, model(curve - origin, *params), "--", color=color, label=f"{name} fit")
        if curve[0] <= prediction <= curve[-1]:
            ax.scatter([prediction], [target], marker="x", s=80, color=color)
    ax.axhline(target, color="#9c5269", linestyle=":", label=f'Target OD600 {target:g}')
    ax.set(xlabel="Hours since culture start", ylabel="OD600", ylim=(0, None))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(alpha=.18)
    ax.legend(fontsize=9)
    return fig, rows, messages
