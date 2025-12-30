import matplotlib.pyplot as plt

# Sample OHLC data
data = [
    (1, 100, 110, 95, 105),
    (2, 105, 115, 100, 110),
    (3, 110, 112, 102, 103),
]

fig, ax = plt.subplots()

for x, o, h, l, c in data:
    color = "green" if c >= o else "red"

    # Wick
    ax.plot([x, x], [l, h], color=color)

    # Body
    ax.add_patch(
        plt.Rectangle(
            (x - 0.2, min(o, c)),
            0.4,
            abs(c - o),
            color=color
        )
    )

ax.set_title("Basic Candlestick Chart")
plt.show()
