import runpy
import sys
from pathlib import Path

def main():
    module_path = Path(__file__).parent / "src" / "slm_from_scratch" / "pipeline.py"
    runpy.run_path(str(module_path))

if __name__ == "__main__":
    sys.exit(main())
