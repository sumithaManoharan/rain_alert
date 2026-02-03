import os
from twilio.rest import Client
import requests as rt

account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
api_key = os.environ.get("OWM_API_KEY")
api_url = "https://api.openweathermap.org/data/2.5/forecast?"

parameters={
"appid" :api_key,
"lat" :10.934269,
"lon" :77.985283,
"cnt":4
}

weather = rt.get(api_url,parameters)
weather.raise_for_status()
data = weather.json()
will_rain = False
for forecast in data["list"]:
    if forecast["weather"][0]["id"] < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_="whatsapp:+14155238886",
        body="It's going to rain today🌧️. Don't forget your umbrella☂️!",
        to="whatsapp:+919994170602",
    )
else:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_="whatsapp:+14155238886",
        body="It's a nice and sunny day️🌞.Don't forget your Sunscreen🧴!",
        to="whatsapp:+919994170602",
    )

print(message.status)

