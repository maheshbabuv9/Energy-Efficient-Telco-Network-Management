#!/usr/bin/env bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
if [ -d vendor/wheels ] && [ -f requirements.txt ]; then
  pip install --no-index --find-links vendor/wheels -r requirements.txt
elif [ -f requirements.txt ]; then
  pip install -r requirements.txt
else
  echo "requirements.txt not found."
fi
echo "Activate with: source venv/bin/activate"
