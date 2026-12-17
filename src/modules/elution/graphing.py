import matplotlib.pyplot as plt
import numpy as np


def plot_elution(names, labels, groups, data, ylabel, cap):
    fig, axes = plt.subplots(len(names), 1, figsize=(11, 3 * len(names) + 1), sharex=True, squeeze=False, layout="constrained")
    colors = ["#168577", "#db8842", "#647ac0", "#b25a83"]
    group_names = list(dict.fromkeys(groups))
    summary = []
    for i, (name, ax) in enumerate(zip(names, axes[:, 0])):
        for j, group in enumerate(groups):
            ax.axvspan(j - .5, j + .5, color=colors[group_names.index(group) % 4], alpha=.10)
        ax.plot(labels, data[:, i], "o-", color=colors[i % 4], markersize=4, linewidth=2)
        ax.set(title=name, ylabel=ylabel, ylim=(0, cap or None))
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=.18)
        peak = int(np.argmax(data[:, i]))
        summary.append({"Sample": name, "Peak fraction": labels[peak], "Peak signal": float(data[peak, i]), "Points above axis limit": int((data[:, i] > cap).sum()) if cap else 0})
    axes[-1, 0].set_xlabel("Fraction")
    axes[-1, 0].tick_params(axis="x", rotation=90)
    return fig, summary
