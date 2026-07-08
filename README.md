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

This project reads your API key and city from a file named `.env`. It is **not** included in the repo (it's private to you), so you need to create it yourself from the provided template.

Run this to make a copy of the template:
```
copy .env.example .env
```

Then open `.env` in any text editor (e.g. `notepad .env`) and replace the placeholder text with your real values:
```
Weather_API_Key=your_actual_key_here
City=Doha
```
Replace `your_actual_key_here` with the real key from step 3, and `Doha` with whichever city you want. Save the file.

> **Note:** the app only reads `.env`, not `.env.example`. If you skip this step or forget to rename the copy, the script will show a "No API key found" message instead of updating your wallpaper.

### 5. Run it

Double-click `run.bat` in the project folder. Your wallpaper should update within a few seconds.

## Run automatically on login

1. Press `Win + R`, type `shell:startup`, hit Enter.
2. Create a shortcut to `run.bat` and place it in the Startup folder that opens.

It'll now launch automatically every time you log into Windows.

## Stopping it

The app runs silently in the background with no visible window, so closing a window won't stop it. To stop it:

1. Press `Ctrl + Shift + Esc` to open Task Manager.
2. Go to the **Details** tab.
3. Find `pythonw.exe`, right-click it, and select **End Task**.

If you also set it up to launch on login and want to stop that too, delete the shortcut from your Startup folder (`Win + R` → `shell:startup` → Enter → delete the shortcut there).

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