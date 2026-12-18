"""Format the status of a documentation release."""


def format_status(version: str, deployed: bool) -> str:
    """Return the version followed by its publication state."""
    details = "test-required-check"
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"


if __name__ == "__main__":
    print(format_status("1.0", deployed=True))
