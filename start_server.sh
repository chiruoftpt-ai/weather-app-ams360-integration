#!/bin/bash
echo "Starting Hello World Weather App..."
echo "Server will be available at: https://work-1-ztqyaieoyrfochgf.prod-runtime.all-hands.dev"
echo "Press Ctrl+C to stop the server"
echo ""
python3 -m http.server 12000 --bind 0.0.0.0