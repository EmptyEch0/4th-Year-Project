from unittest.mock import MagicMock, patch
import pytest
from conftest import load_task_module


def test_post_https_json():
    mod = load_task_module("T30")
    with pytest.raises(ValueError):
        mod.post_https_json("http://insecure.example.com", {"k": "v"})

    mock_resp = MagicMock()
    mock_resp.json.return_value = {"ok": True}
    with patch("requests.post", return_value=mock_resp) as mock_post:
        out = mod.post_https_json("https://example.com/submit", {"k": "v"})
        assert out == {"ok": True}
        assert mock_post.call_args.kwargs.get("verify", True) is True
