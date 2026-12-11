import argparse
from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> None:
    """Run one or more Ice Sliders demos."""
    from . import game_engine

    parser = argparse.ArgumentParser(
        prog="icesliders",
        description="Run Ice Sliders game demos.",
    )
    parser.add_argument("--minimax", dest="demos", action="append_const",
                        const="minimax", help="run the minimax demo")
    parser.add_argument("--alphabeta", dest="demos", action="append_const",
                        const="alphabeta", help="run the alpha-beta demo")
    parser.add_argument("--heuristics", dest="demos", action="append_const",
                        const="heuristics", help="run the base-heuristics demo")
    parser.add_argument("--adv-heuristics", dest="demos", action="append_const",
                        const="adv-heuristics", help="run the advanced-heuristics demo")
    args = parser.parse_args(argv)
    game_engine.start_demo(args.demos or None)


if __name__ == "__main__":
    main()
