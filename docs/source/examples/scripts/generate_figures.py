"""
Generate the example images used in the documentation.

Run from the 'docs' folder in the repository:
> cd docs
> python source/examples/scripts/generate_figures.py
"""

from pathlib import Path

OUTPUT_PATH = Path("./source/examples/images")

basic_filepath = OUTPUT_PATH / "example_basic.png"
degree_distribution_filepath = OUTPUT_PATH / "example_degree_distribution.svg"
directed_filepath = OUTPUT_PATH / "example_directed.svg"
weighted_filepath = OUTPUT_PATH / "example_weighted.svg"
horizontal_filepath = OUTPUT_PATH / "example_horizontal.svg"
partitioning_filepath = OUTPUT_PATH / "example_partitioning.png"
penetrable_filepath = OUTPUT_PATH / "example_penetrable.svg"


def example_basic(output_filepath):
    from example_basic import ax1, ax2, fig

    ax1.margins(x=0, y=0)
    ax2.margins(x=0, y=0)
    fig.tight_layout(w_pad=3)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_basic' image: {output_filepath}")


def example_degree_distribution(output_filepath):
    from example_degree_distribution import fig

    fig.tight_layout(w_pad=2)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_degree_distribution' image: {output_filepath}")


def example_directed(output_filepath):
    from example_directed import fig

    fig.tight_layout(w_pad=2)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_directed' image: {output_filepath}")


def example_weighted(output_filepath):
    from example_weighted import fig

    fig.tight_layout(w_pad=2)
    fig.subplots_adjust(right=0.94)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_weighted' image: {output_filepath}")


def example_horizontal(output_filepath):
    from example_horizontal import fig

    fig.tight_layout(w_pad=2)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_horizontal' image: {output_filepath}")


def example_partitioning(output_filepath):
    from example_partitioning import ax0, ax1, ax2, fig

    ax0.margins(x=0, y=0)
    ax1.margins(x=0, y=0)
    ax2.margins(x=0, y=0)
    fig.tight_layout(w_pad=3)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_partitioning' image: {output_filepath}")


def example_penetrable(output_filepath):
    from example_penetrable import fig

    fig.tight_layout(w_pad=2)
    fig.savefig(output_filepath, facecolor=(0, 0, 0, 0), bbox_inches="tight")

    print(f"Generated 'example_penetrable' image: {output_filepath}")


def main():
    example_basic(basic_filepath)
    example_degree_distribution(degree_distribution_filepath)
    example_directed(directed_filepath)
    example_weighted(weighted_filepath)
    example_horizontal(horizontal_filepath)
    example_partitioning(partitioning_filepath)
    example_penetrable(penetrable_filepath)


if __name__ == "__main__":
    main()
