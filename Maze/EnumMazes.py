from enum import Enum

class Algorithm(Enum):
    RECURSIVE_BACKTRACKER = "recursive_backtracker"
    KRUSKAL = "kruskal"
    RECURSIVE_DIVISION = "recursive_division"

class MazeType(Enum):
    PERFECT = "perfect"
    IMPERFECT = "imperfect"