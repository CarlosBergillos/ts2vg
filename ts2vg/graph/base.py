from dataclasses import dataclass
import numpy as np
from numpy.typing import ArrayLike

from typing import Any, Final, Literal, Self, cast, overload

from ts2vg.graph.summary import simple_summary
from ts2vg.graph.types import (
    EdgeList,
    Float64Vector,
    IgraphGraphType,
    IndexVector,
    NetworkxGraphType,
    SnapGraphType,
    UInt32Vector,
    UnweightedEdgeList,
    WeightedEdgeList,
)

_DIRECTED_OPTIONS: Final[dict[str | None, int]] = {
    None: 0,
    "left_to_right": 1,
    "top_to_bottom": 2,
}

_WEIGHTED_OPTIONS: Final[dict[str | None, int]] = {
    None: 0,
    "distance": 1,
    "sq_distance": 2,
    "v_distance": 3,
    "abs_v_distance": 4,
    "h_distance": 5,
    "abs_h_distance": 6,
    "slope": 7,
    "abs_slope": 8,
    "angle": 9,
    "abs_angle": 10,
    "num_penetrations": 11,
}


class NotBuiltError(Exception):
    """
    Exception class to raise if certain graph attributes or methods are accessed before
    the graph has been built.
    """


@dataclass(frozen=True)
class _BuildResult:
    n_vertices: int
    n_edges: int
    edges: EdgeList
    degrees: UInt32Vector
    degrees_in: UInt32Vector
    degrees_out: UInt32Vector

    @classmethod
    def empty(cls) -> Self:
        return cls(
            n_vertices=0,
            n_edges=0,
            edges=[],
            degrees=np.zeros(0, dtype=np.uint32),
            degrees_in=np.zeros(0, dtype=np.uint32),
            degrees_out=np.zeros(0, dtype=np.uint32),
        )


@dataclass(frozen=True)
class _BuildResultOnlyDegrees:
    n_vertices: int
    n_edges: int
    degrees: UInt32Vector
    degrees_in: UInt32Vector
    degrees_out: UInt32Vector

    @classmethod
    def empty(cls) -> Self:
        return cls(
            n_vertices=0,
            n_edges=0,
            degrees=np.zeros(0, dtype=np.uint32),
            degrees_in=np.zeros(0, dtype=np.uint32),
            degrees_out=np.zeros(0, dtype=np.uint32),
        )


class VG:
    """
    Abstract class for a visibility graph (VG).

    .. caution::
        Should not be used directly, use one of the subclasses instead,
        e.g :class:`ts2vg.NaturalVG` or :class:`ts2vg.HorizontalVG`.
    """

    _general_type_name = "Visibility Graph"

    def __init__(
        self,
        *,
        directed: str | None = None,
        weighted: str | None = None,
        min_weight: float | None = None,
        max_weight: float | None = None,
        penetrable_limit: int = 0,
    ):
        self.ts: Float64Vector | None = None
        """1D array of the time series. ``None`` if the graph has not been built yet."""

        self.xs: Float64Vector | None = None
        """1D array of the X coordinates of the time series. ``None`` if the graph has not been built yet."""

        if directed not in _DIRECTED_OPTIONS:
            raise ValueError(
                f"Invalid 'directed' parameter: {directed}. Must be one of {list(_DIRECTED_OPTIONS.keys())}"
            )

        self.directed: str | None = directed
        """`str` indicating the strategy used for the edge directions (same as passed to the constructor). ``None`` if the graph is undirected."""
        self._directed: int = _DIRECTED_OPTIONS[directed]

        if weighted not in _WEIGHTED_OPTIONS:
            raise ValueError(
                f"Invalid 'weighted' parameter: {weighted}. Must be one of {list(_WEIGHTED_OPTIONS.keys())}."
            )

        self.weighted: str | None = weighted
        """`str` indicating the strategy used for the edge weights (same as passed to the constructor). ``None`` if the graph is unweighted."""
        self._weighted: int = _WEIGHTED_OPTIONS[weighted]

        if weighted is None and min_weight is not None:
            raise ValueError("'min_weight' can only be used in weighted graphs.")

        self.min_weight: float | None = min_weight

        if weighted is None and max_weight is not None:
            raise ValueError("'max_weight' can only be used in weighted graphs.")

        self.max_weight: float | None = max_weight

        if penetrable_limit < 0:
            raise ValueError(
                f"'penetrable_limit' cannot be negative (got {penetrable_limit})."
            )

        self.penetrable_limit: int | None = penetrable_limit

        self._result: _BuildResult | _BuildResultOnlyDegrees | None = None

    def _validate_is_built(self, allow_degrees_only: bool = False) -> None:
        if self._result is None:
            raise NotBuiltError(
                "Visibility graph is not built, call '.build(...)' first."
            )

        if not allow_degrees_only and isinstance(self._result, _BuildResultOnlyDegrees):
            raise NotBuiltError(
                "Visibility graph is built with only_degrees=True, edges are not available."
            )

    def build(
        self, ts: ArrayLike, xs: ArrayLike | None = None, only_degrees: bool = False
    ) -> Self:
        """
        Compute and build the visibility graph for the given time series.

        Parameters
        ----------
        ts : 1D array like
            Input time series.

        xs : 1D array like, optional
            X coordinates for the time series.
            Length of ``xs`` must match length of ``ts``.

            If not provided, ``[0, 1, 2...]`` will be used.

        only_degrees : bool
            If ``True`` only compute the graph degrees, otherwise compute the whole graph.
            Default ``False``.

        Returns
        -------
            self
        """
        self.ts = np.asarray(ts, dtype=np.float64)

        if self.ts.ndim != 1:
            raise ValueError("Input time series must be one-dimensional.")

        if xs is None:
            self.xs = np.arange(len(self.ts), dtype=np.float64)
        else:
            self.xs = np.asarray(xs, dtype=np.float64)

            if len(self.xs) != len(self.ts):
                raise ValueError(
                    f"Length of 'xs' ({len(self.xs)}) does not match length of 'ts' ({len(self.ts)})."
                )

            if self.xs.ndim != 1:
                raise ValueError("Input 'xs' series must be one-dimensional.")

            if np.any(np.diff(self.xs) <= 0):
                raise ValueError("Input 'xs' series must be monotonically increasing.")

        if only_degrees and self.is_weighted:
            raise ValueError(
                "Building with 'only_degrees' is only supported for unweighted graphs."
            )

        if len(self.ts) == 0:
            # empty time series results in an empty graph
            if only_degrees:
                self._result = _BuildResultOnlyDegrees.empty()
            else:
                self._result = _BuildResult.empty()

            return self

        edges, degrees_in, degrees_out = self._compute_graph(only_degrees)
        degrees = degrees_in + degrees_out

        if only_degrees:
            self._result = _BuildResultOnlyDegrees(
                n_vertices=self.ts.size,
                n_edges=np.sum(degrees, dtype=int) // 2,
                degrees=degrees,
                degrees_in=degrees_in,
                degrees_out=degrees_out,
            )
        else:
            self._result = _BuildResult(
                n_vertices=self.ts.size,
                n_edges=len(edges),
                edges=edges,
                degrees=degrees,
                degrees_in=degrees_in,
                degrees_out=degrees_out,
            )

        return self

    @property
    def is_directed(self) -> bool:
        """``True`` if the graph is directed, ``False`` otherwise."""
        return self.directed is not None

    @property
    def is_weighted(self) -> bool:
        """``True`` if the graph is weighted, ``False`` otherwise."""
        return self.weighted is not None

    @property
    def n_vertices(self) -> int:
        """
        Number of vertices (nodes) in the graph.
        """
        self._validate_is_built(allow_degrees_only=True)
        assert isinstance(self._result, (_BuildResult, _BuildResultOnlyDegrees))

        return self._result.n_vertices

    @property
    def n_edges(self) -> int:
        """
        Number of edges (links) in the graph.
        """
        self._validate_is_built(allow_degrees_only=True)
        assert isinstance(self._result, (_BuildResult, _BuildResultOnlyDegrees))

        return self._result.n_edges

    @property
    def edges(self) -> EdgeList:
        """
        List of edges (links) of the graph.

        If the graph is unweighted, a list of tuple pairs `(source_node, target_node)`.
        If the graph is weighted, an iterable of tuple triplets `(source_node, target_node, weight)`.

        Nodes are identified using an integer from 0 to *n*-1 assigned sequentially in the same order as the input time series.
        """
        self._validate_is_built()
        assert isinstance(self._result, _BuildResult)

        return self._result.edges

    @property
    def edges_unweighted(self) -> UnweightedEdgeList:
        """
        List of edges (links) of the graph without including the weights.

        A list of tuple pairs `(source_node, target_node)`.
        For unweighted graphs this is the same as :attr:`edges`.

        Nodes are identified using an integer from 0 to *n*-1 assigned sequentially in the same order as the input time series.
        """
        if not self.is_weighted:
            return cast(UnweightedEdgeList, self.edges)

        edges = cast(WeightedEdgeList, self.edges)
        return [(source_node, target_node) for (source_node, target_node, _) in edges]

    @property
    def weights(self) -> list[float] | None:
        """
        Weights of the edges of the graph.

        A list of the weights of the edges of the graph (listed in the same order as in :attr:`edges`).
        ``None`` if the graph is unweighted.
        """
        if not self.is_weighted:
            return None

        edges = cast(WeightedEdgeList, self.edges)
        return [weight for (_, _, weight) in edges]

    @property
    def degrees(self) -> UInt32Vector:
        """
        Degree sequence of the graph.

        A 1D array with degree values for each node in the graph, in the same order as the input time series.
        """
        self._validate_is_built(allow_degrees_only=True)
        assert isinstance(self._result, (_BuildResult, _BuildResultOnlyDegrees))

        return self._result.degrees

    @property
    def degrees_in(self) -> UInt32Vector:
        """
        In-degree sequence of the graph.

        A 1D array with in-degree values for each node in the graph, in the same order as the input time series.
        """
        self._validate_is_built(allow_degrees_only=True)
        assert isinstance(self._result, (_BuildResult, _BuildResultOnlyDegrees))

        return self._result.degrees_in

    @property
    def degrees_out(self) -> UInt32Vector:
        """
        Out-degree sequence of the graph.

        A 1D array with out-degree values for each node in the graph, in the same order as the input time series.
        """
        self._validate_is_built(allow_degrees_only=True)
        assert isinstance(self._result, (_BuildResult, _BuildResultOnlyDegrees))

        return self._result.degrees_out

    @property
    def degree_counts(self) -> tuple[UInt32Vector, IndexVector]:
        """
        Degree counts of the graph.

        Two 1D arrays `ks`, `cs` are returned.
        `cs[i]` is the number of nodes in the graph that have degree `ks[i]`.

        The count of any other degree value not listed in `ks` is 0.
        """
        ks, cs = np.unique(self.degrees, return_counts=True)

        return ks, cs

    @property
    def degree_distribution(self) -> tuple[UInt32Vector, Float64Vector]:
        """
        Degree distribution of the graph.

        Two 1D arrays `ks`, `ps` are returned.
        `ps[i]` is the empirical probability that a node in the graph has degree `ks[i]`.

        The probability for any other degree value not listed in `ks` is 0.
        """
        ks, cs = self.degree_counts
        ps = cs / self.n_vertices

        return ks, ps

    def adjacency_matrix(
        self,
        triangle: Literal["lower", "upper", "both"] = "both",
        use_weights: bool = False,
        no_weight_value: float = np.nan,
    ) -> (
        np.ndarray[tuple[int, int], np.dtype[np.uint32]]
        | np.ndarray[tuple[int, int], np.dtype[np.float64]]
    ):
        """
        Adjacency matrix of the graph.

        Parameters
        ----------
        triangle : str
            One of ``'lower'`` (uses the lower triangle of the matrix),
            ``'upper'`` (uses the upper triangle of the matrix)
            or ``'both'`` (uses both).
            Only applicable for undirected graphs.

            Default ``'both'``.

        use_weights : bool
            If ``True``, return an adjacency matrix containing the edge weights,
            otherwise return a binary adjacency matrix.
            Only applicable for weighted graphs.

            Default ``False``.

        no_weight_value : float
            The value used in the matrix for the cases where the nodes are not connected.
            Only applicable for weighted graphs and when using ``use_weights=True``.

            Default ``np.nan``.

        Returns
        -------
        2D array
            Adjacency matrix of the graph.

        """
        self._validate_is_built()

        if triangle != "both" and self.is_directed:
            raise ValueError(
                f"'triangle' value '{triangle}' not valid for directed graphs."
            )

        if triangle not in ["lower", "upper", "both"]:
            raise ValueError(
                f"'triangle' must be one of 'lower', 'upper', 'both'. Got '{triangle}'."
            )

        if use_weights and not self.is_weighted:
            raise ValueError(f"'use_weights=True' only valid for weighted graphs.")

        e = np.asarray(self.edges_unweighted, dtype=np.uint32)
        w = self.weights

        if self.is_weighted and use_weights:
            m = np.full(
                (self.n_vertices, self.n_vertices),
                fill_value=no_weight_value,
                dtype=np.float64,
            )
            if self.is_directed:
                m[e[:, 0], e[:, 1]] = w
            else:
                if triangle == "both" or triangle == "upper":
                    m[e[:, 0], e[:, 1]] = w

                if triangle == "both" or triangle == "lower":
                    m[e[:, 1], e[:, 0]] = w
        else:
            m = np.zeros((self.n_vertices, self.n_vertices), dtype=np.uint32)
            if self.is_directed:
                m[e[:, 0], e[:, 1]] = 1
            else:
                if triangle == "both" or triangle == "upper":
                    m[e[:, 0], e[:, 1]] = 1

                if triangle == "both" or triangle == "lower":
                    m[e[:, 1], e[:, 0]] = 1

        return m

    def as_igraph(self) -> IgraphGraphType:
        """
        Return an `igraph <https://igraph.org/python/>`_ graph object corresponding to this graph.

        The ``igraph`` package is required.
        """
        self._validate_is_built()

        from igraph import Graph

        g = Graph(
            n=self.n_vertices,
            edges=self.edges_unweighted,
            vertex_attrs={"name": range(self.n_vertices)},
            edge_attrs={"weight": self.weights} if self.is_weighted else {},
            directed=self.is_directed,
        )

        return g

    def as_networkx(self) -> NetworkxGraphType:
        """
        Return a `NetworkX <https://networkx.github.io/>`_ graph object corresponding to this graph.

        The ``networkx`` package is required.
        """
        self._validate_is_built()

        from networkx import DiGraph, Graph

        if self.is_directed:
            g = DiGraph()
        else:
            g = Graph()

        g.add_nodes_from(range(self.n_vertices))

        if self.is_weighted:
            g.add_weighted_edges_from(self.edges)
        else:
            g.add_edges_from(self.edges)

        return g

    def as_snap(self) -> SnapGraphType:
        """
        Return a `SNAP <https://snap.stanford.edu/snappy/>`_ graph object corresponding to this graph.

        The ``snap`` package is required.
        """
        self._validate_is_built()

        from snap import TUNGraph, TNGraph

        if self.is_weighted:
            raise NotImplementedError("SNAP weighted graphs not currently supported.")

        if self.is_directed:
            g = TNGraph.New(self.n_vertices, self.n_edges)
        else:
            g = TUNGraph.New(self.n_vertices, self.n_edges)

        for i in range(self.n_vertices):
            g.AddNode(i)

        for e in self.edges:
            g.AddEdge(*e)

        return g

    def node_positions(self) -> dict[int, tuple[float, float]]:
        """
        Dictionary with nodes as keys and positions *(x, y)* as values.
        """
        self._validate_is_built()
        assert self.xs is not None
        assert self.ts is not None

        return {i: (self.xs[i], self.ts[i]) for i in range(self.n_vertices)}

    @overload
    def summary(
        self, prints: Literal[True] = True, title: str = "Visibility Graph"
    ) -> str: ...

    @overload
    def summary(
        self, prints: Literal[False], title: str = "Visibility Graph"
    ) -> None: ...

    def summary(
        self, prints: bool = True, title: str = "Visibility Graph"
    ) -> str | None:
        """
        Prints (or returns) a simple text summary describing the visibility graph.

        Parameters
        ----------
        prints : bool
            If ``True`` prints the summary, otherwise returns the summary as a string.
            Default ``True``.

        title : str
            Title for the table. Default is 'Visibility Graph'.

        Returns
        -------
        str
            A string containing the short summary (only if ``prints=False``).
        """
        text = simple_summary(self, title=title)

        if prints:
            print(text)
            return None
        else:
            return text

    def _compute_graph(
        self, only_degrees: bool
    ) -> tuple[EdgeList, UInt32Vector, UInt32Vector]:
        # Implemented by subclasses
        raise NotImplementedError()
