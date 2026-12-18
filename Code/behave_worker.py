"""Pinned Behave entry point: add exception provenance to its JSON report."""
import sys
from pathlib import Path

from behave.__main__ import main
from behave.formatter import _registry
from behave.formatter.json import JSONFormatter


class EvidenceFormatter(JSONFormatter):
    def result(self, step):
        super().result(step)
        result = self.current_feature_element["steps"][self._step_index - 1]["result"]
        exc = getattr(step, "exception", None)
        if exc is None:
            return
        result["exception_type"] = type(exc).__name__
        if isinstance(exc, AssertionError):
            tb = getattr(step, "exc_traceback", None)
            while tb is not None and tb.tb_next is not None:
                tb = tb.tb_next
            result["assertion_origin"] = "unknown"
            if tb is not None:
                path = Path(tb.tb_frame.f_code.co_filename).resolve()
                work = Path.cwd()
                if path.is_relative_to(work / "features"):
                    result["assertion_origin"] = "test"
                elif path.is_relative_to(work / "src"):
                    result["assertion_origin"] = "source"
                else:
                    result["assertion_origin"] = "external"


if __name__ == "__main__":
    _registry.register_as("ws6-evidence", EvidenceFormatter)
    # Import the pinned Behave and register our formatter before exposing user source.
    # Avoid leaking the tool folder into the test import path.
    tool = Path(__file__).resolve().parent
    sys.path[:] = [p for p in sys.path if Path(p or ".").resolve() != tool]
    sys.path.insert(0, str(Path.cwd() / "src"))
    raise SystemExit(main(sys.argv[1:]))
