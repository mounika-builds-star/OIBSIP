
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import requests
from datetime import datetime

# ---------------- CONFIGURATION ----------------

BG = "#101B2D"
CARD = "#1B2B42"
ACCENT = "#45C4E8"
WHITE = "#FFFFFF"
MUTED = "#AAB8CC"

WEATHER_CODES = {
    0: ("Clear Sky", "☀"),
    1: ("Mainly Clear", "🌤"),
    2: ("Partly Cloudy", "⛅"),
    3: ("Overcast", "☁"),
    45: ("Fog", "🌫"),
    48: ("Rime Fog", "🌫"),
    51: ("Light Drizzle", "🌦"),
    53: ("Moderate Drizzle", "🌦"),
    55: ("Heavy Drizzle", "🌧"),
    61: ("Light Rain", "🌧"),
    63: ("Moderate Rain", "🌧"),
    65: ("Heavy Rain", "🌧"),
    71: ("Light Snow", "❄"),
    73: ("Moderate Snow", "❄"),
    75: ("Heavy Snow", "❄"),
    80: ("Rain Showers", "🌦"),
    81: ("Moderate Rain Showers", "🌧"),
    82: ("Heavy Rain Showers", "🌧"),
    95: ("Thunderstorm", "⛈"),
    96: ("Thunderstorm with Hail", "⛈"),
    99: ("Heavy Thunderstorm", "⛈")
}


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# ---------------- WEATHER API ----------------

def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    result = data["results"][0]

    return {
        "name": result["name"],
        "country": result.get("country", "Unknown"),
        "latitude": result["latitude"],
        "longitude": result["longitude"]
    }


def get_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m,"
            "precipitation"
        ),
        "timezone": "auto"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    return response.json()


# ---------------- GUI APPLICATION ----------------

class WeatherWise:

    def __init__(self, root):

        self.root = root
        self.root.title("WeatherWise | Weather App")
        self.root.geometry("650x720")
        self.root.minsize(550, 650)
        self.root.configure(bg=BG)

        self.create_widgets()

    def create_widgets(self):

        # Header
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", pady=(25, 10))

        tk.Label(
            header,
            text="WEATHERWISE",
            font=("Arial", 25, "bold"),
            bg=BG,
            fg=ACCENT
        ).pack()

        tk.Label(
            header,
            text="YOUR LIVE WEATHER COMPANION",
            font=("Arial", 10, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=5)

        tk.Label(
            header,
            text="Check current weather conditions anywhere",
            font=("Arial", 10),
            bg=BG,
            fg=MUTED
        ).pack(pady=5)

        # Search area
        search_frame = tk.Frame(self.root, bg=BG)
        search_frame.pack(fill="x", padx=35, pady=20)

        self.city_entry = tk.Entry(
            search_frame,
            font=("Arial", 13),
            bg="#263A55",
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )
        self.city_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=13,
            padx=(0, 10)
        )

        self.city_entry.insert(0, "Enter city name")

        self.city_entry.bind(
            "<Return>",
            lambda event: self.search_weather()
        )

        search_button = tk.Button(
            search_frame,
            text="SEARCH",
            font=("Arial", 10, "bold"),
            bg=ACCENT,
            fg="#102033",
            activebackground="#70D8F2",
            relief="flat",
            cursor="hand2",
            command=self.search_weather
        )
        search_button.pack(side="right", ipadx=12, ipady=9)

        # Status
        self.status_label = tk.Label(
            self.root,
            text="Search for a city to see its weather",
            font=("Arial", 10),
            bg=BG,
            fg=MUTED
        )
        self.status_label.pack(pady=5)

        # Main weather card
        self.weather_card = tk.Frame(
            self.root,
            bg=CARD,
            highlightbackground="#30445F",
            highlightthickness=1
        )
        self.weather_card.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=15
        )

        self.city_label = tk.Label(
            self.weather_card,
            text="Welcome to WeatherWise",
            font=("Arial", 19, "bold"),
            bg=CARD,
            fg=WHITE
        )
        self.city_label.pack(pady=(25, 5))

        self.country_label = tk.Label(
            self.weather_card,
            text="Your weather information will appear here",
            font=("Arial", 10),
            bg=CARD,
            fg=MUTED
        )
        self.country_label.pack()

        self.icon_label = tk.Label(
            self.weather_card,
            text="☀",
            font=("Arial", 65),
            bg=CARD,
            fg=ACCENT
        )
        self.icon_label.pack(pady=10)

        self.temperature_label = tk.Label(
            self.weather_card,
            text="-- °C",
            font=("Arial", 38, "bold"),
            bg=CARD,
            fg=WHITE
        )
        self.temperature_label.pack()

        self.fahrenheit_label = tk.Label(
            self.weather_card,
            text="-- °F",
            font=("Arial", 15),
            bg=CARD,
            fg=ACCENT
        )
        self.fahrenheit_label.pack(pady=5)

        self.condition_label = tk.Label(
            self.weather_card,
            text="Weather Condition",
            font=("Arial", 14, "bold"),
            bg=CARD,
            fg=WHITE
        )
        self.condition_label.pack(pady=5)

        self.feels_label = tk.Label(
            self.weather_card,
            text="Feels like: --",
            font=("Arial", 10),
            bg=CARD,
            fg=MUTED
        )
        self.feels_label.pack(pady=5)

        # Details section
        details = tk.Frame(self.weather_card, bg=CARD)
        details.pack(fill="x", padx=15, pady=20)

        self.humidity_label = self.create_detail(
            details, "HUMIDITY", "--%"
        )

        self.wind_label = self.create_detail(
            details, "WIND SPEED", "-- km/h"
        )

        self.rain_label = self.create_detail(
            details, "PRECIPITATION", "-- mm"
        )

        # Refresh button
        self.refresh_button = tk.Button(
            self.weather_card,
            text="REFRESH WEATHER",
            font=("Arial", 10, "bold"),
            bg=ACCENT,
            fg="#102033",
            relief="flat",
            cursor="hand2",
            command=self.search_weather
        )
        self.refresh_button.pack(pady=10, ipadx=15, ipady=8)

        # Footer
        tk.Label(
            self.root,
            text="Powered by Open-Meteo | Made with Python Tkinter",
            font=("Arial", 9),
            bg=BG,
            fg=MUTED
        ).pack(pady=12)

    def create_detail(self, parent, title, value):

        frame = tk.Frame(
            parent,
            bg="#263A55",
            padx=10,
            pady=15
        )
        frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        tk.Label(
            frame,
            text=title,
            font=("Arial", 9, "bold"),
            bg="#263A55",
            fg=ACCENT
        ).pack()

        label = tk.Label(
            frame,
            text=value,
            font=("Arial", 12, "bold"),
            bg="#263A55",
            fg=WHITE
        )
        label.pack(pady=8)

        return label

    # ---------------- SEARCH WEATHER ----------------

    def search_weather(self):

        city = self.city_entry.get().strip()

        if not city or city == "Enter city name":
            messagebox.showwarning(
                "Input Required",
                "Please enter a city name."
            )
            return

        self.status_label.config(
            text="Fetching weather information...",
            fg=ACCENT
        )

        self.root.update_idletasks()

        try:

            location = get_coordinates(city)

            if location is None:
                self.status_label.config(
                    text="Location not found",
                    fg="#FF7777"
                )
                messagebox.showerror(
                    "Location Not Found",
                    "Please check the city name and try again."
                )
                return

            data = get_weather(
                location["latitude"],
                location["longitude"]
            )

            self.display_weather(location, data)

        except requests.exceptions.Timeout:
            self.show_error("Network timeout. Please try again.")

        except requests.exceptions.ConnectionError:
            self.show_error(
                "No internet connection. Check your network."
            )

        except requests.exceptions.RequestException:
            self.show_error(
                "Unable to connect to the weather service."
            )

        except (KeyError, ValueError, TypeError):
            self.show_error(
                "Unable to process weather information."
            )

    # ---------------- DISPLAY WEATHER ----------------

    def display_weather(self, location, data):

        current = data["current"]

        celsius = current["temperature_2m"]
        fahrenheit = celsius_to_fahrenheit(celsius)

        feels_c = current["apparent_temperature"]
        feels_f = celsius_to_fahrenheit(feels_c)

        code = current["weather_code"]

        condition, icon = WEATHER_CODES.get(
            code,
            ("Unknown Condition", "🌡")
        )

        self.city_label.config(text=location["name"])

        self.country_label.config(
            text=location["country"]
        )

        self.icon_label.config(text=icon)

        self.temperature_label.config(
            text=f"{celsius:.1f} °C"
        )

        self.fahrenheit_label.config(
            text=f"{fahrenheit:.1f} °F"
        )

        self.condition_label.config(
            text=condition
        )

        self.feels_label.config(
            text=f"Feels like: {feels_c:.1f} °C / {feels_f:.1f} °F"
        )

        self.humidity_label.config(
            text=f"{current['relative_humidity_2m']}%"
        )

        self.wind_label.config(
            text=f"{current['wind_speed_10m']} km/h"
        )

        self.rain_label.config(
            text=f"{current['precipitation']} mm"
        )

        self.status_label.config(
            text=(
                f"Updated: {current['time']} "
                f"({data['timezone']})"
            ),
            fg="#70E0A0"
        )

    def show_error(self, message):

        self.status_label.config(
            text="Weather information unavailable",
            fg="#FF7777"
        )

        messagebox.showerror("Weather Error", message)


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = WeatherWise(root)

    root.mainloop()

