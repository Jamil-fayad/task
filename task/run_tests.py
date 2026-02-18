import pytest
import sys
import os

# Ensure the current directory is in sys.path
sys.path.append(os.getcwd())

if __name__ == "__main__":
    print("Running tests...")
    exit_code = pytest.main(["tests", "-v"])
    sys.exit(exit_code)
