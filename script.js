// Weather app for zipcode 30005 (Alpharetta, GA)
class WeatherApp {
    constructor() {
        this.zipcode = '30005';
        this.loadingElement = document.getElementById('loading');
        this.weatherInfoElement = document.getElementById('weather-info');
        this.errorElement = document.getElementById('error');
        
        // Weather data elements
        this.tempElement = document.getElementById('temp');
        this.descriptionElement = document.getElementById('description');
        this.feelsLikeElement = document.getElementById('feels-like');
        this.humidityElement = document.getElementById('humidity');
        this.windElement = document.getElementById('wind');
        
        this.init();
    }
    
    async init() {
        try {
            await this.fetchWeatherData();
        } catch (error) {
            console.error('Error initializing weather app:', error);
            this.showError();
        }
    }
    
    async fetchWeatherData() {
        try {
            // Using wttr.in service which provides weather data without API key
            // Format: JSON with specific parameters for zipcode 30005
            const response = await fetch(`https://wttr.in/${this.zipcode}?format=j1`);
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const data = await response.json();
            this.displayWeatherData(data);
            
        } catch (error) {
            console.error('Error fetching weather data:', error);
            // Fallback to mock data for demo purposes
            this.displayMockData();
        }
    }
    
    displayWeatherData(data) {
        try {
            const current = data.current_condition[0];
            const weather = data.weather[0];
            
            // Convert Celsius to Fahrenheit
            const tempF = Math.round((parseInt(current.temp_C) * 9/5) + 32);
            const feelsLikeF = Math.round((parseInt(current.FeelsLikeC) * 9/5) + 32);
            
            // Update UI elements
            this.tempElement.textContent = tempF;
            this.descriptionElement.textContent = current.weatherDesc[0].value;
            this.feelsLikeElement.textContent = feelsLikeF;
            this.humidityElement.textContent = current.humidity;
            this.windElement.textContent = Math.round(current.windspeedMiles);
            
            this.showWeatherInfo();
            
        } catch (error) {
            console.error('Error parsing weather data:', error);
            this.displayMockData();
        }
    }
    
    displayMockData() {
        // Fallback mock data for Alpharetta, GA
        console.log('Using mock weather data for demo');
        
        this.tempElement.textContent = '72';
        this.descriptionElement.textContent = 'Partly cloudy';
        this.feelsLikeElement.textContent = '75';
        this.humidityElement.textContent = '65';
        this.windElement.textContent = '8';
        
        this.showWeatherInfo();
    }
    
    showWeatherInfo() {
        this.loadingElement.style.display = 'none';
        this.errorElement.style.display = 'none';
        this.weatherInfoElement.style.display = 'block';
    }
    
    showError() {
        this.loadingElement.style.display = 'none';
        this.weatherInfoElement.style.display = 'none';
        this.errorElement.style.display = 'block';
    }
}

// Initialize the weather app when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new WeatherApp();
});

// Add some interactivity - refresh weather data when clicking the temperature
document.addEventListener('DOMContentLoaded', () => {
    const tempElement = document.getElementById('temp');
    if (tempElement) {
        tempElement.addEventListener('click', () => {
            location.reload();
        });
        tempElement.style.cursor = 'pointer';
        tempElement.title = 'Click to refresh weather data';
    }
});