"""Custom exceptions for the OpenWeather client."""


class APIError(Exception):
    """Exception raised for API response errors.

    Parameters
    ----------
    message : str
        The error message returned by the API.
    status_code : int
        The HTTP status code.

    Attributes
    ----------
    status_code : int
        The HTTP status code of the error.
    """

    def __init__(self, message: str, status_code: int) -> None:
        """Initialize APIError with message and status code.

        Parameters
        ----------
        message : str
            The error message returned by the API.
        status_code : int
            The HTTP status code.

        """
        self.status_code = status_code
        super().__init__(f'APIError {status_code}: {message}')
