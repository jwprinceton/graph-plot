import numpy as np
import matplotlib.pyplot as plt


def main():
    x = np.linspace(-10, 10, 400)
    y = x ** 2

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label=r"$y = x^2$", color="royalblue", linewidth=2.5)
    plt.title(r"Plot of $y = x^2$")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.legend()
    plt.tight_layout()
    plt.savefig("y_equals_x_squared.png", dpi=150)
    print("Saved plot to y_equals_x_squared.png")


if __name__ == "__main__":
    main()
