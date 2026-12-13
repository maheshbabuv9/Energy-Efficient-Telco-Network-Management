# power_exporter.py
from prometheus_client import start_http_server, Gauge
import random
import time
import csv
from datetime import datetime

# Define Prometheus metrics
power_usage = Gauge('base_station_power_watts', 'Simulated power usage of base stations', ['station_id'])
network_load = Gauge('base_station_network_load', 'Simulated network load (%)', ['station_id'])

# CSV logging setup
csv_file = "/home/venusai/EnergyEfficientTelco/data/power_data.csv"
fieldnames = ['timestamp', 'station_id', 'power_watts', 'network_load']

# Create CSV header if not exists
with open(csv_file, mode='a', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    if f.tell() == 0:
        writer.writeheader()

def simulate_data():
    """Simulate power and network load for 3 base stations"""
    base_stations = ['BS001', 'BS002', 'BS003']
    while True:
        with open(csv_file, mode='a', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            for station in base_stations:
                power = random.uniform(800, 1500)     # watts
                load = random.uniform(10, 90)         # %
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                # Update Prometheus metrics
                power_usage.labels(station_id=station).set(power)
                network_load.labels(station_id=station).set(load)

                # Write to CSV
                writer.writerow({'timestamp': timestamp, 'station_id': station,
                                 'power_watts': round(power, 2),
                                 'network_load': round(load, 2)})

        time.sleep(5)

if __name__ == "__main__":
    start_http_server(8000)
    print("✅ Power Exporter running at http://localhost:8000/metrics")
    simulate_data()
