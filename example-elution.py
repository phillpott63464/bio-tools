import micropip
await micropip.install(['numpy', 'matplotlib'])

pcta_1 = [57.70, 12.8, 0.61, 0.21, 0.11, 0.66, 8.67, 8.78, 5.60, 3.27, 2.52, 2.04, 1.73, 1.55, 1.46, 1.62, 2.76, 3.20, 2.53, 1.98, 1.65, 1.35, 1.10, 0.98, 0.0, 1.34, 2.33, 1.57, 0.93, 0.55, 0.43, 0.38, 0.33, 0.34, 0.32, 0.53]
pcta_2 = [49.91, 10.57, 0.49, 0.18, 0.11, 0.59, 9.48, 8.69, 4.99, 7.65, 2.98, 2.59, 0.89, 3.11, 5.33, 1.15, 0.69, 1.18, 2.60, 3.68, 0.56,  0.94, 0.71, 0.36, 0.28, 0.78, 0.58, 1.00, 0.14, 0.19, 0.38, 0.27, 0.24, 0.51, 0.25, 0.58]
labels = 'FT, W-1, W-2,W-3, W-4, W1-1, W1-2, W1-3, W1-4, W1-5, W1-6, W1-7, W1-8, W1-9, W1-10, W2-1, W2-2, W2-3, W2-4, W2-5, W2-6, W2-7, W2-8, W2-9, W2-10, W3-1, W3-2, W3-3, W3-4, W3-5, W3-6, W3-7, W3-8, W3-9, W3-10, W4'

import matplotlib.pyplot as plt

# Convert labels into a list
labels = labels.replace(',', ' ').split()

# Create two elution profiles
fig, axes = plt.subplots(2, 1, figsize=(15, 9), sharex=True)

# PCTA 1
axes[0].plot(labels, pcta_1, marker='o', linestyle='-',
             color='blue', linewidth=2, markersize=4)

axes[0].set_title('PCTA 1 Elution Profile')
axes[0].set_ylabel('PCTA 1')
axes[0].grid(True, alpha=0.3)

# PCTA 2
axes[1].plot(labels, pcta_2, marker='o', linestyle='-',
             color='red', linewidth=2, markersize=4)

axes[1].set_title('PCTA 2 Elution Profile')
axes[1].set_xlabel('Fraction')
axes[1].set_ylabel('PCTA 2')
axes[1].grid(True, alpha=0.3)

for ax in axes:
    ax.set_ylim(0, 12)

# Format x-axis
plt.xticks(rotation=90)

# Define fraction groups: (start index, end index, colour, label)
groups = [
    (0, 0, '#D9D9D9', 'FT'),
    (1, 4, '#FFE6CC', 'Wash'),
    (5, 14, '#DDEBF7', 'W1'),
    (15, 24, '#E2F0D9', 'W2'),
    (25, 34, '#FCE4D6', 'W3'),
    (35, 35, '#E4DFEC', 'W4')
]

# Add coloured background blocks to both plots
for ax in axes:
    for start, end, colour, group_name in groups:
        ax.axvspan(
            start - 0.5,
            end + 0.5,
            facecolor=colour,
            alpha=0.45,
            zorder=0
        )

# Adjust spacing
plt.tight_layout()

# Display plots
plt.show()
