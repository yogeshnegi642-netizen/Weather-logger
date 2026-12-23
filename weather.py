import requests
response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=29.22&longitude=79.51&current=temperature_2m&timezone=Asia/Kolkata",timeout = 10)
response.raise_for_status()
data = response.json()


def describe(temperature):
    
    if temperature >= 30:
        return "It's hot today."
    elif temperature >= 15:
        return "It's pleasant today."
    
    return "It's cold."

temperature = data["current"]["temperature_2m"]
time = data["current"]["time"]
with open("weather_log.txt","a") as file:
    file.write(f"{time},{temperature}\n")
print(f"It's {temperature} degrees in Haldwani.")
print("===============================")
print(describe(temperature))

temperatures = []
with open("weather_log.txt") as f :
    for line in f:
        time, temp = line.strip().split(",")
        temperatures.append(float(temp))
avg_temp = sum(temperatures)/len(temperatures)
print("===============================")
print(f"The average temperature of Haldwani : {avg_temp:.2f} °C")