# Weather Wallpaper

Automatically changes your Windows desktop wallpaper based on live weather conditions for your city, using the OpenWeatherMap API. Wallpapers are chosen by weather type (clear, light rain, heavy rain, snow) and time of day (morning, noon, night), and refresh every 15 minutes.

## Requirements

- Python 3.11+
- Dependencies listed in `requirements.txt`

## Setup

### 1. Clone the repo

```
git clone https://github.com/YOUR_USERNAME/weather-wallpaper.git
cd weather-wallpaper
```

### 2. Create a virtual environment and install dependencies

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Get an OpenWeatherMap API key

Sign up for a free key at [openweathermap.org/api](https://openweathermap.org/api).

### 4. Set up your `.env` file

Copy `.env.example` to a new file named `.env`, then edit it to add your API key and your city:

```
Weather_API_Key=your_actual_key_here
City=Doha
```

### 5. Run it

Double-click `run.bat` in the project folder. Your wallpaper should update within a few seconds.

## Run automatically on login

1. Press `Win + R`, type `shell:startup`, hit Enter.
2. Create a shortcut to `run.bat` and place it in the Startup folder that opens.

It'll now launch automatically every time you log into Windows.

## Adding your own wallpapers

Images live in the `wallpapers` folder and follow this naming pattern:

```
{weather}_{time}.jpg
```

Weather: `clear`, `light_rain`, `heavy_rain`, `snow`
Time: `morning`, `noon`, `night`

Example: `heavy_rain_morning.jpg`

## Troubleshooting

- **Wallpaper not changing?** Check `error_log.txt` in the project root for `MISSING FILE` or `FAILED` messages.
- **Script won't start a second time?** Delete `wallpaper.lock` in the project root.
- **No API key error?** Make sure `.env` (not `.env.example`) exists in the project root with your real key.

## Credits

Wallpaper artwork was generated using **Google Gemini**.

## License

Personal project — feel free to fork and adapt for your own city and weather setup.