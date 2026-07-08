import ctypes
import os
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

from Functions import fetch_weather_data, get_temperature, get_time, get_weather_id

load_dotenv()  # reads the .env file and loads it

# base folder is project root
base_dir = Path(__file__).resolve().parent.parent
pics_dir = base_dir / "wallpapers"
log_path = base_dir / "error_log.txt"

# Atomic lock-file check: touch(exist_ok=False) either creates the file and
# succeeds, or raises FileExistsError if it already exists - as one
# indivisible OS-level operation. This closes the race condition where two
# near-simultaneous launches could both see "no lock file" and both proceed.
lock_path = base_dir / "wallpaper.lock"
try:
    lock_path.touch(exist_ok=False)
except FileExistsError:
    sys.exit()  # another instance is already running

API_KEY = os.environ.get("Weather_API_Key", "")
CITY = os.environ.get("City", "Doha")

HOT_THRESHOLD_C = 40  # if temp exceeds this, always show the "hot" wallpaper,
                       # regardless of what the weather condition ID says


def log_error(message):
    """Append a timestamped error message to error_log.txt so failures
    are visible even when running silently via pythonw.exe (no console)."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


def set_wallpaper(prefix, period):
    image_path = pics_dir / f"{prefix}_{period}.jpg"
    if not image_path.exists():
        log_error(f"MISSING FILE: {image_path}")
        return
    absolute_path = str(image_path.resolve())
    SPI_SETDESKWALLPAPER = 20
    result = ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, absolute_path, 3)
    if not result:
        log_error(f"FAILED to set wallpaper: {absolute_path}")


Clear = [800, 801, 802, 803, 804]  # Clear and cloudy together for now
L_Rain = [500, 501]
H_rain = [502, 503, 504, 511, 520, 521, 522]
snow = [600, 601, 602, 611, 612, 613, 615, 616, 620, 621, 622]


try:
    while True:
        try:
            if not API_KEY:
                log_error("No API key found. Check your .env file has Weather_API_Key set.")
                time.sleep(900)
                continue

            data = fetch_weather_data(CITY, api_key=API_KEY)
            temp = get_temperature(data)
            current_time = get_time(data)
            weather_id = get_weather_id(data)

            # Temperature check comes first and overrides weather condition:
            # a "clear" day over the hot threshold should show the hot wallpaper,
            # not the regular clear one.
            if temp > HOT_THRESHOLD_C:
                prefix = "hot"
            elif weather_id in Clear:
                prefix = "clear"
            elif weather_id in L_Rain:
                prefix = "light_rain"
            elif weather_id in H_rain:
                prefix = "heavy_rain"
            else:
                prefix = "snow"

            if "06:00:00" <= current_time < "12:00:00":
                period = "morning"
            elif "12:00:00" <= current_time < "18:00:00":
                period = "noon"
            else:
                period = "night"

            set_wallpaper(prefix, period)

        except Exception:
            # Catches anything: no internet, bad API response, missing keys
            # in the JSON, etc. Logs full details instead of crashing the
            # script, so it keeps retrying every 15 minutes rather than dying.
            log_error("Unexpected error:\n" + traceback.format_exc())

        time.sleep(900)  # Sleep for 15 minutes before checking the weather again
finally:
    lock_path.unlink(missing_ok=True)  # remove lock file on any exit so the next launch isn't blocked