"""OpenWeather API client."""

from __future__ import annotations

from typing import Any, cast

import requests

from client.exceptions import APIError
from client.models import CurrentWeather, Forecast

HTTP_OK = 200


class OpenWeatherClient:
    """Client to interact with OpenWeather API."""

    _base_url = 'https://api.openweathermap.org/data/2.5'

    def __init__(self, api_key: str) -> None:
        """Initialize the client.

        Parameters
        ----------
        api_key : str
            OpenWeather API key.

        """
        self.api_key = api_key

    def get_current_weather(self, city: str) -> CurrentWeather:
        """Fetch current weather for a given city.

        Parameters
        ----------
        city : str
            City name.

        Returns
        -------
        CurrentWeather
            Parsed current weather model.

        """
        response_data = self._get(
            'weather',
            {'q': city, 'units': 'metric'},
        )
        return CurrentWeather(**response_data)

    def get_forecast(self, city: str) -> Forecast:
        """Fetch weather forecast for a given city.

        Parameters
        ----------
        city : str
            City name.

        Returns
        -------
        Forecast
            Parsed forecast model.

        """
        response_data = self._get(
            'forecast',
            {'q': city, 'units': 'metric'},
        )
        return Forecast(**response_data)

    def _get(self, endpoint: str, query_params: dict[str, Any]) -> dict[str, Any]:
        """Perform a GET request to the OpenWeather API.

        Parameters
        ----------
        endpoint : str
            The API endpoint (e.g., 'weather', 'forecast').
        query_params : dict[str, Any]
            Query parameters for the request.

        Returns
        -------
        dict[str, Any]
            Parsed JSON response from the API.

        Raises
        ------
        APIError
            If the API response code is not 200.

        """
        query_params['appid'] = self.api_key
        response = requests.get(
            f'{self._base_url}/{endpoint}',
            params=query_params,
            timeout=10,
        )
        if response.status_code != HTTP_OK:
            raise APIError(response.text, response.status_code)
        return cast(dict[str, Any], response.json())
