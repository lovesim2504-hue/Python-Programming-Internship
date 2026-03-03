import requests

API_KEY = "5aeb368fdc2c464d86482739261902"

city = input("Enter city name: ")

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no"

response = requests.get(url)
data = response.json()

if response.status_code == 200:
    location = data["location"]["name"]
    country = data["location"]["country"]
    temp = data["current"]["temp_c"]
    humidity = data["current"]["humidity"]
    condition = data["current"]["condition"]["text"]

    print("\n🌤 Weather Report")
    print("----------------------------")
    print("Location   :", location, ",", country)
    print("Temperature:", temp, "°C")
    print("Humidity   :", humidity, "%")
    print("Condition  :", condition)
    print("----------------------------")

else:
    print("❌ Error:", data.get("error", {}).get("message", "Something went wrong"))
