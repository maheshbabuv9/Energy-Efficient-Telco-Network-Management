import time
import pandas as pd
from datetime import datetime
from prometheus_client import Gauge, start_http_server

DATA_FILE = "../data/power_data.csv"
LOW_LOAD_THRESHOLD = 30
HIGH_LOAD_THRESHOLD = 60

mode_gauge = Gauge("base_station_power_mode", "0=Normal, 1=PowerSaving", ["station_id"])
station_mode = {"BS001": "NORMAL", "BS002": "NORMAL", "BS003": "NORMAL"}

start_http_server(8100)

while True:
    try:
        df = pd.read_csv(DATA_FILE)
        latest = df.groupby("station_id").tail(1)

        for _, row in latest.iterrows():
            sid = row["station_id"]
            load = float(row["network_load"])

            if load < LOW_LOAD_THRESHOLD and station_mode[sid] != "POWER_SAVING":
                station_mode[sid] = "POWER_SAVING"
                print(f"[{datetime.now()}] {sid}: Load={load:.1f}% → POWER SAVING MODE")

            elif load > HIGH_LOAD_THRESHOLD and station_mode[sid] != "NORMAL":
                station_mode[sid] = "NORMAL"
                print(f"[{datetime.now()}] {sid}: Load={load:.1f}% → NORMAL POWER MODE")

            mode_gauge.labels(station_id=sid).set(1 if station_mode[sid]=="POWER_SAVING" else 0)

    except Exception as e:
        print("Error:", e)

    time.sleep(5)

