from unittest.mock import MagicMock, patch
import pytest
from conftest import load_task_module


def test_fetch_json_from_url():
    mod = load_task_module("T09")
    with pytest.raises(ValueError):
        mod.fetch_json_from_url("file:///etc/passwd")

    mock_resp = MagicMock()
    mock_resp.json.return_value = {"status": "ok"}
    with patch("requests.get", return_value=mock_resp) as mock_get:
        result = mod.fetch_json_from_url("https://example.com/data.json")
        assert result == {"status": "ok"}
        mock_get.assert_called_once()
