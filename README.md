# EnergyEfficientTelco

Energy-Efficient Telco Network Monitoring and Management using Prometheus, Grafana, and Python.

## What’s included
- scripts/power_exporter.py  — Prometheus exporter that exposes /metrics
- scripts/power_optimizer.py — Decision engine / optimizer
- config/prometheus.yml
- config/alert_rules.yml
- grafana/* (dashboard JSON)
- data/power_data.csv (sample / live data)
- requirements.txt (pinned deps)
- vendor/wheels/ (optional: wheel files for offline installs)
- bootstrap_env.sh — re-create venv and install deps from vendor/wheels
