import pytest
from client.api_client import OpenWeatherClient
from client.exceptions import APIError

HTTP_UNAUTHORIZED = 401  # HTTP 401 Unauthorized status code


def test_invalid_key_raises():
    """Test that an invalid API key raises APIError."""
    client = OpenWeatherClient("invalid_key")
    with pytest.raises(APIError) as exc_info:
        client.get_current_weather("London")
    assert exc_info.value.status_code == HTTP_UNAUTHORIZED  # noqa: WPS441
    assert "401" in str(exc_info.value)  # noqa: WPS441
