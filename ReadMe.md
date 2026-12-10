
# Maze Bot Project

A small Python program that runs three maze algorithms through a set of bots. Three bots generate mazes, three bots solve them, and a validator checks that every generated maze is correct.

**Timeline:** 2 to 3 days (or less)

## Overview

- **Language:** Python
- **Bots:** 6 total
  - 3 **Generators** (create mazes)
  - 3 **Solvers** (find paths through mazes)
- **Algorithms:** 3, each with a generator and a solver bot *(assumed pairing, see Notes)*
- **Validation:** Every generated maze is checked for correctness before it's used.

## Goals

- Keep one standard format for all bots so new ones are easy to add.
- Use **enums** to enforce that every bot uses valid names, types, and settings.
- Catch formatting and generation errors early through testing.

## Project Structure

```
maze_bots/
├── README.md
├── main.py              # Runs the algorithms
├── enums.py             # Bot names, bot types, algorithm names, status codes
├── bots/
│   ├── base.py          # Base class all bots inherit from
│   ├── generators/      # Maze generator bots
│   └── solvers/         # Maze solver bots
├── validator.py         # Checks generated mazes are valid
└── tests/
    └── test_bots.py
```

## Enums

Enums are the single source of truth for bot names and format. If a name or value isn't in an enum, the program should reject it.

| Enum | Purpose |
|------|---------|
| `BotType` | `GENERATOR` or `SOLVER` |
| `BotName` | One entry per bot (all 6) |
| `Algorithm` | One entry per algorithm (all 3) |
| `ValidationStatus` | `VALID`, `INVALID`, `UNSOLVABLE` |

## Adding a New Bot

Follow this checklist every time:

1. Add the bot's name to `BotName` in `enums.py`.
2. Add it to the correct `BotType` (generator or solver).
3. Add its algorithm to `Algorithm` if it's new.
4. Create the bot file in `bots/generators/` or `bots/solvers/`.
5. Inherit from `base.py` and implement the required methods.
6. Register the bot so `main.py` can find it.
7. Add a test in `tests/test_bots.py`.
8. Run the validator on the bot's output.

## Maze Validation

Every generated maze must pass these checks before it's used:

- Correct width and height
- Start and end points exist and are inside the grid
- Every cell is reachable (no isolated sections, if the algorithm requires a perfect maze)
- No invalid cell values
- The maze is solvable from start to end

## Running

```bash
python main.py
```

Running `main.py` executes all three algorithms, runs each generator, passes the output to its matching solver, and reports validation results.

## Testing

```bash
python -m pytest tests/
```

Each new bot should have tests for:
- Output passes validation
- Correct enum values are used
- Bot fails cleanly on bad input

## Notes

- Assumed each algorithm has one generator and one solver. Adjust the pairing in `enums.py` if that's not the case.
- Keep bots small and focused. If a bot needs extra settings, add them to the base class rather than each bot.

## Status

- [ ] Set up `enums.py`
- [ ] Build `base.py`
- [ ] Build 3 generators
- [ ] Build 3 solvers
- [ ] Build `validator.py`
- [ ] Write tests
- [ ] Final run through `main.py`

## Related

- [[Python Notes]]
- [[Maze Algorithms]]
# maze_ai
