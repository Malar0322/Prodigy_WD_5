from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "21e818330d8e847b6154991cfccd4ff9"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error_message = None

    if request.method == "POST":
        city = request.form.get("city").strip()

        # If user just enters "Navi Mumbai", encode it properly
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_URL, params=params)
        data = response.json()
        print(data)  # 👈 See actual API response for debugging

        if response.status_code == 200 and data.get("cod") == 200:
            weather_data = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"].title(),
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
                "country": data["sys"]["country"]
            }
        else:
            error_message = "City not found. Try again!"
            
    return render_template("index.html", weather=weather_data, error=error_message)

if __name__ == "__main__":
    app.run(debug=True)
