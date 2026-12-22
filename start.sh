#!/usr/bin/env bash
# Arranque para Render: servidor web + simulador de buses en segundo plano
set -o errexit

python scripts/simular_buses.py &

exec gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
