import requests

API_KEY = "3903862762ed3b0b08738b233a76e8cb"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
city = input("Digite o nome da cidade: ")
request_url = f"{BASE_URL}?appid={API_KEY}&q={city}&units=metric&lang=pt_br"
response = requests.get(request_url)

if response.status_code == 200:
    data = response.json()
    weather = data['weather'][0]['description']
    temperature = (data['main']['temp'])
    print("Clima:", weather)
    print("Temperatura:", temperature, "celsius")
else:
    print("Ocorreu um erro.")
