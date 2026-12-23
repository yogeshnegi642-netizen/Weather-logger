# Weather Logger

## What It Does

A simple Python script that:

- Fetches the current weather for your area using the [Open-Meteo API](https://open-meteo.com/) (free, no API key needed)
- Prints the current temperature and conditions to the terminal
- Saves each reading to a local `.txt` file with a timestamp
- Calculates and displays the **average temperature** from all saved readings

## How to Run It

1. Make sure Python 3 is installed.
2. Install the `requests` library: 
  pip install request
3. 3. Open `main.py` and set the API URL with your area's latitude and longitude (you can find yours on [Open-Meteo's geocoding tool](https://geocoding-api.open-meteo.com/v1/search)). The URL looks like this:   
4. Run the scrip:
5. Each run appends a new reading to the local text file and prints the updated average temperature.

## What I Learned

- How to make an HTTP GET request to a REST API using Python's `requests` library
- How to build an API URL with query parameters (latitude, longitude, and the variables you want)
- How to parse the JSON response and pull out the data you need
- How to read from and append to local text files in Python
- How to calculate an average from a list of saved values
- That Open-Meteo is a free, open-source weather API that doesn't require an API key or account
