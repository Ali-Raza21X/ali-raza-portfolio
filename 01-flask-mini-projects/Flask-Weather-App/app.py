from flask import Flask, render_template, request,message_flashed
import requests

app = Flask(__name__)

API_KEY = "3243613148c7155612146a82577ceac5"

@app.route('/', methods=["POST", "GET"])
def index():
    weather = None

    if request.method == "POST":
        city = request.form.get("city")

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if data.get("cod") == 200:
            weather = {
                "city": city,
                "temp": data["main"]["temp"],
                "desc": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],     
                "wind": data["wind"]["speed"]   
            }
        else:
            
         return render_template("index.html")
    return render_template("index.html", weather=weather)


if __name__ == "__main__":
    app.run(debug=True)