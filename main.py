import requests
from twilio.rest import Client
account_sid = "*"
auth_token = "*"
parameters={
"lat":*,
"lon":*     ,
"cnt":4,
"appid" : "*"
}
response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
response.raise_for_status()
weather_data=response.json()
print(weather_data)
will_rain=False
for i in weather_data['list']:
    condition_code=i['weather'][0]['id']
    if condition_code<700:
        will_rain=True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="Its going to rain today.Remember to bring an ☂️",
        from_="*",
        to="*",
    )
