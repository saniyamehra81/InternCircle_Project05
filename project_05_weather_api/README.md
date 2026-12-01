# Project 05 – Python Weather Application

A command-line weather application that calls the OpenWeatherMap REST API, parses JSON responses, and displays current temperature, humidity, conditions, and a short forecast for a city.

## Features

- Current temperature in Celsius and feels-like temperature
- Humidity and current weather conditions
- Short forecast selected from the upcoming forecast intervals
- API key loaded from an environment file (never hard-coded)
- Friendly handling for unknown cities, invalid keys, network errors, and API limits
- Ten-minute local cache to reduce repeated API requests
- Simple interactive command-line interface

## Technologies

- Python 3.9+
- Requests
- python-dotenv
- JSON
- OpenWeatherMap Current Weather and 5 Day / 3 Hour Forecast APIs

## Project structure

```text
project_05_weather_api/
├── main.py
├── weather.py
├── cache.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 1. Get an API key

1. Create an account at https://openweathermap.org/.
2. Generate an API key from your account.
3. New keys may take some time to become active.

This project uses the Current Weather Data API and the 5 Day / 3 Hour Forecast API. Confirm that these API products are available on your account's plan.

## 2. Install dependencies

Open this folder in VS Code and run:

```bash
python -m venv venv
```

**Windows PowerShell**
```powershell
.\venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
source venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

## 3. Configure the API key

Make a copy of `.env.example` in the same folder and rename the copy to `.env`.

Open `.env` and replace the placeholder with your real key:

```env
OPENWEATHER_API_KEY=put_your_real_api_key_here
```

Do not add quotes unless required by your key format. Never share or commit `.env`.

## 4. Run the application

```bash
python main.py
```

Enter a city such as `Indore`, `Mumbai`, or `London`. Enter `q` to exit.

## Example display

```text
==============================================
 WEATHER REPORT: Indore, IN
==============================================
Temperature : 29.4 °C
Feels like  : 30.1 °C
Humidity    : 42%
Conditions  : scattered clouds
Forecast    : Light rain, 27.8 °C around Tue 08:00 PM
==============================================
```

The values above are illustrative only. Your application displays live values returned by the API.

## API key protection note

The API key is stored locally in `.env` and loaded with `python-dotenv`. The source code reads it from an environment variable; the key is not written directly into Python files. `.gitignore` excludes `.env`, virtual environments, Python cache files, and the local weather cache from Git. For sharing or submission, provide `.env.example` with a placeholder, never your real `.env`. If a key is exposed, revoke it and generate a new one.

## Caching

Successful results are cached locally for 10 minutes in `weather_cache.json`. Repeating a city search during that period uses the cached result instead of making new API calls. The cache file is excluded from Git.

## Error handling

- Missing API key: asks you to configure `.env`
- HTTP 401: invalid or not-yet-active API key
- HTTP 404: city not found
- HTTP 429: API request limit reached
- Network failures and unexpected JSON: shown as readable error messages

## Submission checklist

- [ ] Add your own API key to `.env` locally.
- [ ] Run the app and test a real city.
- [ ] Take a screenshot showing the actual result in the terminal.
- [ ] Keep `.env` out of GitHub/Google Drive submissions.
- [ ] Share the code and README link with view access.

## Important

This is a learning project. API availability and limits depend on your OpenWeatherMap account and plan. Do not publish your API key or make excessive requests.
