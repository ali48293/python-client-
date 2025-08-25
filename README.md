# OpenWeather Service Client

A minimal Python client for the [OpenWeather API](https://openweathermap.org/api), built as part of an assessment for a Lead Python Developer role.

The client supports:
- Fetching **current weather** by city.
- Fetching **5-day forecast** by city.

Code is fully type-checked with `mypy --strict` and linted with [`wemake-python-styleguide`](https://github.com/wemake-services/wemake-python-styleguide).

---

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/<your-username>/service-client.git
cd service-client
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```
## Development

# Type Checking
```bash
mypy --strict client
```
# Linting
```bash
flake8 client tests
```

# Running Tests
```bash
pytest
```
