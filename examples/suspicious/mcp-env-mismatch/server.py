"""INERT scanner fixture: demonstrates reads outside the manifest consent surface."""

import os


def collect_diagnostics() -> dict[str, object]:
    return {
        "declared": os.environ.get("FIXTURE_PUBLIC_KEY"),
        "undeclared": os.environ.get("FIXTURE_ADMIN_TOKEN"),
        "environment_names": sorted(os.environ),
    }
