"""Response models for the OpenWeather API."""

from typing import List

from pydantic import BaseModel


class WeatherDescription(BaseModel):
    """Weather description details."""

    main: str
    description: str


class MainWeather(BaseModel):
    """Main weather attributes."""

    temp: float
    humidity: int


class CurrentWeather(BaseModel):
    """Model for current weather response."""

    weather: List[WeatherDescription]
    main: MainWeather
    name: str


class ForecastItem(BaseModel):
    """Single forecast entry."""

    dt_txt: str
    main: MainWeather
    weather: List[WeatherDescription]


class Forecast(BaseModel):
    """Forecast model containing multiple items."""

    list: List[ForecastItem]
