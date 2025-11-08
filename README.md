# Development Projects Repository 🚀

This repository contains multiple development projects and API analysis documentation.

## Projects

### 1. Hello World Weather App 🌍

A simple, beautiful weather application that displays current weather information for zipcode 30005 (Alpharetta, GA).

#### Features
- **Hello World greeting** with a beautiful gradient background
- **Real-time weather data** for Alpharetta, GA (30005)
- **Responsive design** that works on desktop and mobile
- **Interactive elements** - click the temperature to refresh data
- **Comprehensive weather info** including:
  - Current temperature in Fahrenheit
  - Weather description
  - "Feels like" temperature
  - Humidity percentage
  - Wind speed in mph

#### Technologies Used
- **HTML5** - Structure and semantic markup
- **CSS3** - Styling with gradients, flexbox, and responsive design
- **JavaScript (ES6+)** - Weather API integration and DOM manipulation
- **wttr.in API** - Free weather service (with fallback mock data)

### 2. AMS360 WSAPI v3 Analysis & Integration 📊

Comprehensive analysis and Python client implementation for Vertafore AMS360 Web Service API v3.

#### Features
- **Complete API documentation** with 100+ available operations
- **Python client implementation** with SOAP integration
- **Authentication management** and session handling
- **Customer, Policy, and Claims management** operations
- **Error handling and logging** best practices
- **Configuration management** examples

#### Key Components
- `AMS360_WSAPI_v3_Analysis.md` - Detailed API analysis and documentation
- `ams360_client_example.py` - Full-featured Python client
- `ams360_config_example.py` - Configuration management examples
- `requirements.txt` - Python dependencies

## Project Structure

```
/workspace/project/
├── index.html                      # Weather app main page
├── style.css                       # Weather app styling
├── script.js                       # Weather app functionality
├── start_server.sh                 # Server startup script
├── AMS360_WSAPI_v3_Analysis.md     # AMS360 API comprehensive analysis
├── ams360_client_example.py        # AMS360 Python client implementation
├── ams360_config_example.py        # AMS360 configuration examples
├── requirements.txt                # Python dependencies
└── README.md                       # This documentation
```

## How to Run

1. **Using the startup script:**
   ```bash
   ./start_server.sh
   ```

2. **Manual server start:**
   ```bash
   python3 -m http.server 12000 --bind 0.0.0.0
   ```

3. **Access the application:**
   - Open your browser and navigate to the provided URL
   - The app will automatically load weather data for zipcode 30005

## API Integration

The app uses the wttr.in service to fetch weather data:
- Primary: Live weather data from wttr.in API
- Fallback: Mock data for demonstration purposes
- No API key required for basic functionality

## Interactive Features

- **Click the temperature** to refresh weather data
- **Responsive design** adapts to different screen sizes
- **Loading states** provide user feedback during data fetching

## Browser Compatibility

- Modern browsers with ES6+ support
- Mobile-responsive design
- Cross-platform compatibility

## Development Notes

- The app gracefully handles API failures with fallback data
- CORS-enabled for cross-origin requests
- Lightweight with no external dependencies
- Clean, maintainable code structure

---

*Built as a Hello World demonstration app showcasing weather API integration and responsive web design.*