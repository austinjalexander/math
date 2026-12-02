"""Draw the learner's thin-lens example, with all lengths in centimeters."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse



def main() -> None:
    plt.rcParams.update({"figure.dpi": 120, "savefig.dpi": 160})
    focal_length = 10.0
    object_distance = 30.0
    image_distance = 1 / (1 / focal_length - 1 / object_distance)
    object_height = 6.0
    image_height = -image_distance / object_distance * object_height
    background, ink, muted = "#fbfcff", "#182b45", "#53657b"
    orange, green = "#bc5709", "#247969"

    fig, ax = plt.subplots(figsize=(14, 7.8))
    fig.patch.set_facecolor(background)
    ax.set_facecolor(background)
    fig.subplots_adjust(left=0.035, right=0.985, top=0.82, bottom=0.08)
    ax.set_xlim(-35, 24)
    ax.set_ylim(-12, 10)
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    fig.text(0.055, 0.94, "Focal length, object distance, and image distance",
             fontsize=23, fontweight="bold", color=ink)
    fig.text(0.055, 0.885, "Same lens, three distances. Horizontal positions are to scale.",
             fontsize=14, color=muted)

    ax.plot([-34, 23], [0, 0], color="#aeb9c7", lw=1, zorder=0)
    ax.text(22.5, 0.6, "Optical axis", ha="right", fontsize=11, color=muted)

    # Two rays from the SAME object point meet at the same image point.
    # The first arrives parallel to the axis and leaves through the far focus.
    ax.plot([-object_distance, 0, image_distance],
            [object_height, object_height, image_height],
            color=orange, lw=2.5, zorder=2)
    # A ray through the ideal thin lens's center is undeviated.
    ax.plot([-object_distance, image_distance], [object_height, image_height],
            color=green, lw=2.5, zorder=2)

    def direction(start: tuple[float, float], end: tuple[float, float], color: str) -> None:
        ax.annotate("", xy=end, xytext=start,
                    arrowprops={"arrowstyle": "-|>", "color": color,
                                "lw": 2.1, "mutation_scale": 15}, zorder=3)

    direction((-16, 6), (-13, 6), orange)
    direction((3, 4.2), (5, 3), orange)
    direction((-18, 3.6), (-15, 3), green)
    direction((5, -1), (8, -1.6), green)

    ax.add_patch(Ellipse((0, 0), width=1.0, height=15.5,
                         facecolor="#d4efff", edgecolor="#287aa3", lw=2,
                         alpha=0.8, zorder=4))
    ax.text(0, 8.5, "Converging lens", ha="center", fontsize=13, color=ink)

    for x, height in ((-object_distance, object_height), (image_distance, image_height)):
        ax.annotate("", xy=(x, height), xytext=(x, 0),
                    arrowprops={"arrowstyle": "-|>", "color": ink,
                                "lw": 3, "mutation_scale": 24}, zorder=5)
    ax.text(-object_distance, 7.4, "Object", ha="center", fontsize=15,
            fontweight="bold", color=ink)
    ax.annotate("Image\n(real, inverted)", xy=(image_distance, image_height),
                xytext=(18, -4.4), fontsize=13, ha="center", va="top", color=ink,
                arrowprops={"arrowstyle": "-", "color": muted, "lw": 1})

    ax.plot(focal_length, 0, "o", ms=7, color=ink, zorder=6)
    ax.text(focal_length, 1.4, "F", ha="center", fontsize=16,
            fontweight="bold", color=ink)
    ax.text(focal_length, 2.5, "Focal point", ha="center", fontsize=11, color=muted)

    # Distance guides are projections to the optical axis, not light rays.
    guides = ((-object_distance, -7.0), (0, -10.1),
              (image_distance, -7.0), (focal_length, -10.1))
    for x, bottom in guides:
        ax.plot([x, x], [-0.25, bottom], color="#aeb9c7", lw=1,
                linestyle=(0, (3, 4)), zorder=0)

    def distance(start: float, end: float, y: float, label: str) -> None:
        ax.annotate("", xy=(end, y), xytext=(start, y),
                    arrowprops={"arrowstyle": "<->", "color": ink, "lw": 1.6,
                                "mutation_scale": 13})
        ax.text((start + end) / 2, y - 1.45, label, ha="center", va="center",
                fontsize=16, color=ink,
                bbox={"facecolor": background, "edgecolor": "none", "pad": 2})

    distance(-object_distance, 0, -6.9, r"$d_o = 30\ \mathrm{cm}$")
    distance(0, image_distance, -6.9, r"$d_i = 15\ \mathrm{cm}$")
    distance(0, focal_length, -10.0, r"$f = 10\ \mathrm{cm}$")
    fig.text(0.055, 0.04,
             "Ideal thin-lens model. F marks the focus for incoming light parallel to the optical axis.",
             fontsize=12, color=muted)
    output = Path(__file__).resolve().parent
    fig.savefig(output / "lens-distances.png", dpi=170, facecolor=background)
    fig.savefig(output / "lens-distances.svg", facecolor=background)
    plt.close(fig)


if __name__ == "__main__":
    main()
