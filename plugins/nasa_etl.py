import requests
import os
import pandas as pd
import psycopg2
from psycopg2 import extras
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

def extract_asteroid_data():
    today = datetime.now().strftime('%Y-%m-%d')
    api_key = os.getenv('NASA_API_KEY', 'DEMO_KEY')
    url = f"https://api.nasa.gov/neo/rest/v1/feed?start_date={today}&end_date={today}&api_key={api_key}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()['near_earth_objects'][today]

def transform_asteroid_data(raw_asteroids):
    processed_list = []
    for asteroid in raw_asteroids:
        processed_list.append({
            'neo_id': asteroid['id'],
            'name': asteroid['name'],
            'estimated_diameter_km_max': asteroid['estimated_diameter']['kilometers']['estimated_diameter_max'],
            'is_potentially_hazardous': asteroid['is_potentially_hazardous_asteroid'],
            'close_approach_date': asteroid['close_approach_data'][0]['close_approach_date'],
            'velocity_km_h': asteroid['close_approach_data'][0]['relative_velocity']['kilometers_per_hour'],
            'orbiting_body': asteroid['close_approach_data'][0]['orbiting_body']
        })
    return pd.DataFrame(processed_list)

def load_asteroid_data(df):
    conn = psycopg2.connect(
        host="postgres",
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )
    cursor = conn.cursor()
    insert_query = """
    INSERT INTO asteroids (neo_id, name, estimated_diameter_km_max, is_potentially_hazardous, close_approach_date, velocity_km_h, orbiting_body)
    VALUES %s ON CONFLICT (neo_id) DO NOTHING;
    """
    extras.execute_values(cursor, insert_query, [tuple(x) for x in df.values])
    conn.commit()
    cursor.close()
    conn.close()

def run_report():
    conn = psycopg2.connect(
        host="postgres",
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*), AVG(velocity_km_h) FROM asteroids;")
    count, avg_vel = cursor.fetchone()
    
    safe_avg = avg_vel if avg_vel is not None else 0.0
    print(f"REPORT: Tracking {count} asteroids. Avg Velocity: {safe_avg:.2f} km/h.")
    
    cursor.close()
    conn.close()