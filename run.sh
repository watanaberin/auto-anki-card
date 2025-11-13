#!/bin/bash
# Convenience script to run the application

cd "$(dirname "$0")/src"
python main.py "$@"
