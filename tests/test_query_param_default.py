"""QueryParam.default accepts any JSON value, not only objects."""

import pytest

from hotdata.models.query_param import QueryParam


@pytest.mark.parametrize(
    "default",
    [10, 1.5, "2026-01-01", True, None, [1, 2], {"a": 1}],
)
def test_scalar_and_structured_defaults_parse(default):
    param = QueryParam.from_dict({"name": "x", "type": "int", "default": default})
    assert param.default == default


def test_scalar_default_round_trips():
    data = {"name": "limit", "type": "int", "default": 10}
    assert QueryParam.from_dict(data).to_dict()["default"] == 10
