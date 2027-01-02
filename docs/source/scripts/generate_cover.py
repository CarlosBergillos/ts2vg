"""
Generate the cover image used in the documentation and README.

Run from the 'docs' folder in the repository:
> cd docs
> python source/scripts/generate_cover.py
"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon

from ts2vg import NaturalVG

N = 1000
SEED = 17
FIG_SIZE = (8, 3.2)
FIG_DPI = 150
OUTPUT_PATH = Path("./source/images")


def get_brownian_motion_ts(n: int):
    np.random.seed(SEED)
    noise = np.random.normal(size=n - 1)
    return np.insert(np.cumsum(noise), 0, 0)


def gradient_fill(
    ax,
    xs,
    ys,
    fill_color="#000000",
    fill_min_alpha=0,
    fill_max_alpha=1.0,
    p_low=0,
    p_high=1,
    xlim=None,
    ylim=None,
    zorder=None,
):
    # Adapted from https://stackoverflow.com/questions/29321835/is-it-possible-to-get-color-gradients-under-curve-in-matplotlib/29331211
    bands_gradient = 256
    bands_total = int(bands_gradient / (-p_low + p_high))
    bands_low = int(p_low * bands_total)
    bands_high = bands_total - bands_gradient - bands_low

    z = np.empty((bands_total, 1, 4), dtype=float)
    rgb = mcolors.colorConverter.to_rgb(fill_color)
    z[:, :, :3] = rgb
    gradient = np.power(
        np.linspace(np.sqrt(fill_min_alpha), np.sqrt(fill_max_alpha), bands_gradient), 2
    )
    z[:, :, -1] = np.hstack(
        [
            np.repeat(fill_min_alpha, bands_low),
            gradient,
            np.repeat(fill_max_alpha, bands_high),
        ]
    )[:, None]

    xmin, xmax = xlim or ax.get_xlim()
    ymin, ymax = ylim or ax.get_ylim()

    image = ax.imshow(
        z,
        aspect="auto",
        extent=[xmin, xmax, ymin, ymax],
        origin="lower",
        zorder=zorder,
    )

    clip_coordinates = np.vstack(
        [
            [xmin, ymin],
            np.column_stack([xs, ys]),
            [xmax, ymin],
            [xmin, ymin],
        ]
    )
    clip_path = Polygon(
        clip_coordinates, facecolor="none", edgecolor="none", closed=True
    )
    ax.add_patch(clip_path)
    image.set_clip_path(clip_path)


def plot_vg(
    ax,
    vg,
    edges_color="#000000",
    edges_alpha=0.04,
    edges_width=1,
):
    lines = [[(vg.xs[a], vg.ts[a]), (vg.xs[b], vg.ts[b])] for a, b in vg.edges]
    line_collection = LineCollection(
        lines,
        color=edges_color,
        alpha=edges_alpha,
        linewidth=edges_width,
        linestyle="solid",
        capstyle="butt",
        rasterized=True,
    )
    ax.add_collection(line_collection)


def plot_ts(
    ax,
    xs,
    ys,
    line_color="#000000",
    line_width=1,
    line_alpha=1,
    gradient_color="#000000",
    gradient_min_alpha=0,
    gradient_max_alpha=0.2,
    ylim=None,
):
    xmin = np.min(xs)
    xmax = np.max(xs) + 1
    ymin, ymax = ylim or ax.get_ylim()

    # plot gradient
    gradient_fill(
        ax,
        xs,
        ys,
        fill_color=gradient_color,
        fill_min_alpha=gradient_min_alpha,
        fill_max_alpha=gradient_max_alpha,
        p_low=0.05,
        p_high=0.85,
        xlim=(xmin, xmax),
        ylim=(ymin, ymax),
        zorder=1,
    )

    # plot line
    ax.plot(
        xs,
        ys,
        color=line_color,
        linewidth=line_width,
        alpha=line_alpha,
        zorder=2,
    )

    ax.set_xlim((xmin, xmax))
    ax.set_ylim((ymin, ymax))


def main():
    ts = get_brownian_motion_ts(N)
    vg = NaturalVG().build(ts)

    mpl.style.use("seaborn-v0_8")
    mpl.rcParams["figure.dpi"] = FIG_DPI
    fig, ax = plt.subplots(figsize=FIG_SIZE)

    plot_ts(
        ax,
        xs=range(ts.size),
        ys=ts,
        line_color="#002171",
        line_width=1,
        gradient_color="#1e88e5",
        gradient_min_alpha=0.2,
        gradient_max_alpha=0.7,
        ylim=(-10, 35),
    )

    plot_vg(
        ax,
        vg,
        edges_color="#002171",
        edges_width=1,
        edges_alpha=0.065,
    )

    ax.tick_params(labelleft=False, labelbottom=False)
    fig.set_tight_layout({"pad": -0.1})

    output_filepath = OUTPUT_PATH / "cover.png"
    plt.savefig(output_filepath, transparent=False)
    plt.close()

    print(f"Generated cover image: {output_filepath}")


if __name__ == "__main__":
    main()
