import pytest
from scripts.my_tool import get_crs_name


@pytest.mark.parametrize(
    "epsg,expect",
    [
        (4326, "GCS_WGS_1984"),
        (6340, "NAD_1983_2011_UTM_Zone_11N"),
    ],
)
def test_gets_name_for_valid_epsg(epsg: int, expect: str):
    assert get_crs_name(epsg) == expect


@pytest.mark.parametrize(
    "epsg",
    [
        -10,
        1023,
        32767,
        1234567,
    ],
)
def test_raises_error_for_invalid_epsg(epsg: int):
    with pytest.raises(ValueError):
        get_crs_name(epsg)
