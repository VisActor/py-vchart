import subprocess
import sys


def main():
    commands = (
        [
            "nose2", "--with-coverage", "--coverage", "pyvchart",
            "--coverage-config", ".coveragerc", "-s", "test",
        ],
        [
            "pytest", "--cov-branch", "--cov-report=xml",
            "--cov-config=.coveragerc", "--cov=./", "test/",
        ],
    )
    for command in commands:
        result = subprocess.run([sys.executable, "-m", *command])
        if result.returncode:
            return result.returncode

    # Lint is informational until the existing violations are addressed.
    lint = subprocess.run([
        sys.executable, "-m", "flake8", "--exclude=build,example,images",
        "--max-line-length=89", "--ignore=F401",
    ])
    if lint.returncode:
        print("flake8 reported issues (non-blocking).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
