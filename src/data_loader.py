import requests
import pandas as pd
import os

def fetch_nasa_weather_data(start_date="20230101", end_date="20230131"):
    """
    Fetches hourly solar irradiance and temperature data for Kuwait from the NASA POWER API.
    """
    print(f"Fetching Kuwait weather data from NASA ({start_date} to {end_date})...")
    
    # Coordinates for Kuwait City
    latitude = 29.3759
    longitude = 47.9774
    
    # NASA POWER API Endpoint
    # T2M = Temperature at 2 Meters
    # ALLSKY_SFC_SW_DWN = All Sky Surface Shortwave Downward Irradiance (Solar Power)
    url = (
        f"https://power.larc.nasa.gov/api/temporal/hourly/point"
        f"?parameters=T2M,ALLSKY_SFC_SW_DWN"
        f"&community=RE" # Renewable Energy community standard
        f"&longitude={longitude}"
        f"&latitude={latitude}"
        f"&start={start_date}"
        f"&end={end_date}"
        f"&format=JSON"
    )

    # 1. Ping the API
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        
        # 2. Extract the specific hourly data payload
        hourly_data = data['properties']['parameter']
        
        # 3. Convert the JSON dictionary into a Pandas DataFrame (like an Excel sheet)
        df = pd.DataFrame(hourly_data)
        
        # Ensure our data folder exists before saving
        os.makedirs("data", exist_ok=True)
        
        # 4. Save to a CSV file in our data folder
        output_path = "data/kuwait_weather_data.csv"
        df.to_csv(output_path)
        print(f"Success! Data saved to {output_path}")
        
    else:
        print(f"Failed to fetch data. Status Code: {response.status_code}")

# This line runs the function when we execute the script
if __name__ == "__main__":
    fetch_nasa_weather_data()