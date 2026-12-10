from enum import Enum


class SolverAlgorithm(Enum):
    BREADTH_FIRST_SEARCH = "breadth_first_search"
    DEPTH_FIRST_SEARCH = "depth_first_search"
    A_STAR = "a_star"

    # Short aliases for callers that use algorithm abbreviations.



Algorithm = SolverAlgorithm