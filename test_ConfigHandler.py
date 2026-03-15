import pytest
from ConfigHandler import ConfigHandler

cfg = ConfigHandler()

@pytest.mark.parametrize("a,b,expected", [
    (4, 8, 12.0),
    (10, 20, 30.0),
])
def test_xxxx(a, b, expected):
    assert cfg.xxxx(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (4, 8, 19.0),
    (10, 20, 37.0),
])
def test_yyyy(a, b, expected):
    assert cfg.yyyy(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (4, 8, 9.5),
    (10, 20, 18.5),
])
def test_zzzz(a, b, expected):
    assert cfg.zzzz(a, b) == expected
