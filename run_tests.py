import pytest


if __name__ == "__main__":

    pytest.main([
        "-v",
        "-s",
        "--log-cli-level=INFO",
        "tests/"
    ])