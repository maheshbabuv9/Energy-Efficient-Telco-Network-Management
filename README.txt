Energy Efficient Telco Network Management System

This project simulates 3 cellular base stations and performs load-based power optimization.
The exporter generates real-time power and network load values.
Prometheus stores and scrapes the data.
Grafana visualizes power, load, and power-saving mode.
The optimizer switches base stations to power-saving mode when load is low.

How to Run:
1) Terminal 1:
cd ~/EnergyEfficientTelco
source venv/bin/activate
python scripts/power_exporter.py

2) Terminal 2:
cd ~/EnergyEfficientTelco/scripts
source ../venv/bin/activate
python power_optimizer.py

3) Open Grafana:
http://localhost:3000

4) Open Prometheus Alerts:
http://localhost:9090/classic/alerts
