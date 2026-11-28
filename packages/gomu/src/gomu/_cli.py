"""The `gomu` command of the early release: it says what gomu is and that it is not ready."""

import sys

from gomu import __version__

MESSAGE = f"""gomu (ゴム) {__version__}: elastic compute for coding agents.

From a Claude Code, Codex or DeepSeek session, `gomu <agent> "<task>"` will
run that agent as a Kubernetes Job and bring back its debrief. This release
only holds the name: the working code is not published yet."""


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args in (["--version"], ["-V"]):
        print(__version__)
        return 0

    print(MESSAGE)
    return 0
