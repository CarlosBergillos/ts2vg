from typing import Optional

from ts2vg.graph._natural import _compute_graph
from ts2vg.graph.base import VG


class DualPerspectiveVG(VG):
    r"""
    Dual Perspective Visibility Graph [*planned, not implemented yet*].
    As obtained from an input time series according to the mathematical definition in:

        - Minzhang Zheng et al., "*Visibility graph based temporal community detection with applications in biological time series*", 2021.
    """

    def __init__(self, *, directed: Optional[str] = None, weighted: Optional[str] = None):
        super().__init__(directed=directed, weighted=weighted)

    def _compute_graph(self, only_degrees: bool):
        upper_edges, upper_degrees_in, upper_degrees_out = _compute_graph(
            self.ts, self.xs, self._directed, self._weighted, only_degrees
        )

        flipped_ts = -1 * self.ts.copy()
        lower_edges, lower_degrees_in, lower_degrees_out = _compute_graph(
            flipped_ts, self.xs, self._directed, self._weighted, only_degrees
        )
        return edges, degrees_in, degrees_out

    def summary(self):
        self._validate_is_built()

        txt = f"Dual perspective visibility graph"
        if self.is_directed and self.is_weighted:
            txt += " (directed, weighted)"
        elif self.is_directed:
            txt += " (directed)"
        elif self.is_weighted:
            txt += " (weighted)"

        txt += f" with {self.n_vertices} vertices and {self.n_edges} edges."

        return txt
