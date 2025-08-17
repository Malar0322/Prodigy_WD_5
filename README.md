
# Weather App 🌦️

This is a simple web application built with **Python (Flask)** that fetches weather data from the **OpenWeather API**.
Users can either allow location access or enter a city name to see the current weather conditions, temperature, and other relevant details.

## Features

* Get weather data based on **user’s current location** or **manual input**.
* Display current **temperature, weather condition, humidity, wind speed**, etc.
* Simple and responsive user interface.

## Technologies Used

* **Python (Flask)** – Backend framework
* **HTML, CSS, JavaScript** – Frontend
* **OpenWeather API** – Weather data provider

## Installation & Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/your-username/weather-app.git
   cd weather-app
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate   # On macOS/Linux
   venv\Scripts\activate      # On Windows
   ```

3. Install dependencies:

   ```bash
   pip install flask requests
   ```

4. Get a free API key from [OpenWeather](https://openweathermap.org/api) and add it in your `app.py`:

   ```python
   API_KEY = "your_api_key_here"
   ```

5. Run the Flask app:

   ```bash
   python app.py
   ```

6. Open in your browser:

   ```
   http://127.0.0.1:5000/
   ```


