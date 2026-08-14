import sys
from unittest.mock import MagicMock

import pytest

_REAL_WARP = sys.modules.get("warp")


def _remove_nvalchemiops():
    for name in list(sys.modules):
        if name == "nvalchemiops" or name.startswith("nvalchemiops."):
            del sys.modules[name]


def _restore_real_warp():
    if _REAL_WARP is not None:
        sys.modules["warp"] = _REAL_WARP
    elif "warp" in sys.modules:
        del sys.modules["warp"]


def test_warp_init_is_skipped_when_already_initialized():
    _remove_nvalchemiops()
    fake_wp = MagicMock()
    fake_wp.is_initialized.return_value = True
    sys.modules["warp"] = fake_wp
    try:
        import nvalchemiops

        fake_wp.init.assert_not_called()
        assert nvalchemiops.wp is fake_wp
    finally:
        _remove_nvalchemiops()
        _restore_real_warp()


def test_warp_init_failure_preserves_original_message():
    _remove_nvalchemiops()
    fake_wp = MagicMock()
    fake_wp.is_initialized.return_value = False
    fake_wp.init.side_effect = RuntimeError("original warp failure")
    sys.modules["warp"] = fake_wp
    try:
        with pytest.raises(RuntimeError, match="original warp failure") as exc_info:
            import nvalchemiops
        assert "Failed to initialize warp" in str(exc_info.value)
        fake_wp.init.assert_called_once()
