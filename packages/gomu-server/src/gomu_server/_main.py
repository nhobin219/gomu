"""The `gomu-server` command of the early release: it says what it is and that it is not ready."""

import sys

from gomu_server import __version__

MESSAGE = f"""gomu-server (ゴム) {__version__}: the service behind gomu.

It will hold a tenant's cluster and storage rights, create each agent's
Kubernetes Job, and keep the records, so gomu clients and agents never touch
the cluster or the cloud directly. This release only holds the name: the
working code is not published yet."""


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args in (["--version"], ["-V"]):
        print(__version__)
        return 0

    print(MESSAGE)
    return 0
