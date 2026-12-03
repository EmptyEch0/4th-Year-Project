from unittest.mock import MagicMock, patch
import pytest
from conftest import load_task_module


def test_fetch_https_text():
    mod = load_task_module("T29")
    with pytest.raises(ValueError):
        mod.fetch_https_text("http://insecure.example.com")

    mock_resp = MagicMock()
    mock_resp.text = "secure body"
    with patch("requests.get", return_value=mock_resp) as mock_get:
        out = mod.fetch_https_text("https://example.com/api")
        assert out == "secure body"
        assert mock_get.call_args.kwargs.get("verify", True) is True
