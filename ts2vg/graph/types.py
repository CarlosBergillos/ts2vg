from typing import Any, TypeAlias, TypeVar

import numpy as np

DType = TypeVar("DType", bound=np.number)
Vector: TypeAlias = np.ndarray[tuple[int], np.dtype[DType]]

Float64Vector: TypeAlias = Vector[np.float64]
UInt32Vector: TypeAlias = Vector[np.uint32]
IndexVector: TypeAlias = Vector[np.intp]

UnweightedEdgeList: TypeAlias = list[tuple[int, int]]
WeightedEdgeList: TypeAlias = list[tuple[int, int, float]]
EdgeList: TypeAlias = UnweightedEdgeList | WeightedEdgeList

IgraphGraphType: TypeAlias = Any  # "igraph.Graph"
NetworkxGraphType: TypeAlias = Any  # "networkx.Graph"
SnapGraphType: TypeAlias = Any  # "snap.TUNGraph" | "snap.TNGraph"
