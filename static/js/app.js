let currentLocation = '';

async function getWeather() {
    const location = document.getElementById('locationInput').value.trim();
    
    if (!location) {
        showError('Please enter a location');
        return;
    }
    
    currentLocation = location;
    showLoading();
    hideError();
    hideResults();
    
    try {
        const response = await fetch(`/api/weather?location=${encodeURIComponent(location)}`);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to fetch weather data');
        }
        
        displayWeather(data);
        hideLoading();
        showResults();
    } catch (error) {
        hideLoading();
        showError(error.message);
    }
}

function displayWeather(data) {
    const { location, country, weather, fishing } = data;
    
    // Location
    document.getElementById('locationName').textContent = `${location}, ${country}`;
    
    // Temperature
    document.getElementById('temperature').textContent = Math.round(weather.main.temp);
    
    // Weather icon
    const iconCode = weather.weather[0].icon;
    document.getElementById('weatherIcon').src = `http://openweathermap.org/img/wn/${iconCode}@2x.png`;
    document.getElementById('weatherIcon').alt = weather.weather[0].description;
    
    // Weather description
    document.getElementById('weatherDescription').textContent = weather.weather[0].description;
    
    // Fishing rating
    const ratingBadge = document.getElementById('ratingBadge');
    ratingBadge.textContent = fishing.rating;
    ratingBadge.className = 'rating-badge ' + fishing.rating.toLowerCase().replace(' ', '-');
    
    // Score
    const score = fishing.score;
    document.getElementById('scoreValue').textContent = Math.round(score);
    
    // Animate score circle
    const circumference = 2 * Math.PI * 45;
    const offset = circumference - (score / 100) * circumference;
    const scoreCircle = document.getElementById('scoreCircle');
    scoreCircle.style.strokeDashoffset = offset;
    
    // Change color based on score (using Fishing Expo SA colors)
    if (score >= 80) {
        scoreCircle.style.stroke = '#20B2AA'; // Teal - Excellent
    } else if (score >= 65) {
        scoreCircle.style.stroke = '#48D1CC'; // Light Teal - Very Good
    } else if (score >= 50) {
        scoreCircle.style.stroke = '#FF6B35'; // Orange - Good
    } else if (score >= 35) {
        scoreCircle.style.stroke = '#FFA500'; // Gold - Fair
    } else {
        scoreCircle.style.stroke = '#FF6B6B'; // Red - Poor
    }
    
    // Main message
    document.getElementById('mainMessage').textContent = fishing.message;
    
    // Recommendations
    const recommendationsList = document.getElementById('recommendationsList');
    recommendationsList.innerHTML = '';
    fishing.recommendations.slice(1).forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        recommendationsList.appendChild(li);
    });
    
    // Time recommendations
    const timeRecsList = document.getElementById('timeRecommendationsList');
    timeRecsList.innerHTML = '';
    fishing.time_recommendations.forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        timeRecsList.appendChild(li);
    });
    
    // Details
    const details = fishing.details;
    const factors = fishing.factors;
    
    document.getElementById('detailTemp').textContent = `${Math.round(details.temperature)}°C`;
    document.getElementById('statusTemp').textContent = factors.temperature || '';
    
    document.getElementById('detailPressure').textContent = `${Math.round(details.pressure)} hPa`;
    document.getElementById('statusPressure').textContent = factors.pressure || '';
    
    document.getElementById('detailWind').textContent = `${Math.round(details.wind_speed)} km/h`;
    document.getElementById('statusWind').textContent = factors.wind || '';
    
    document.getElementById('detailClouds').textContent = `${details.cloudiness}%`;
    document.getElementById('statusClouds').textContent = factors.clouds || '';
    
    document.getElementById('detailHumidity').textContent = `${details.humidity}%`;
    
    document.getElementById('detailVisibility').textContent = `${details.visibility.toFixed(1)} km`;
    document.getElementById('statusVisibility').textContent = factors.visibility || '';
}

async function getForecast() {
    if (!currentLocation) {
        showError('Please search for a location first');
        return;
    }
    
    const container = document.getElementById('forecastContainer');
    container.innerHTML = '<p>Loading forecast...</p>';
    
    try {
        const response = await fetch(`/api/forecast?location=${encodeURIComponent(currentLocation)}`);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to fetch forecast data');
        }
        
        displayForecast(data.forecast);
    } catch (error) {
        container.innerHTML = `<p style="color: red;">Error: ${error.message}</p>`;
    }
}

function displayForecast(forecast) {
    const container = document.getElementById('forecastContainer');
    container.innerHTML = '';
    
    forecast.forEach(item => {
        const div = document.createElement('div');
        div.className = 'forecast-item';
        
        const datetime = new Date(item.datetime);
        const hours = datetime.getHours();
        const dateStr = datetime.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
        const timeStr = `${hours}:00`;
        
        const rating = item.fishing.rating;
        const ratingClass = rating.toLowerCase().replace(' ', '-');
        let ratingColor = '#20B2AA'; // Default teal
        if (rating.includes('Excellent')) ratingColor = '#20B2AA'; // Teal
        else if (rating.includes('Very Good')) ratingColor = '#48D1CC'; // Light Teal
        else if (rating.includes('Good')) ratingColor = '#FF6B35'; // Orange
        else if (rating.includes('Fair')) ratingColor = '#FFA500'; // Gold
        else if (rating.includes('Poor')) ratingColor = '#FF6B6B'; // Red
        
        div.innerHTML = `
            <h4>${dateStr} ${timeStr}</h4>
            <div class="forecast-temp">${Math.round(item.weather.main.temp)}°C</div>
            <p>${item.weather.weather[0].description}</p>
            <div class="forecast-rating" style="background: ${ratingColor}">${rating}</div>
        `;
        
        container.appendChild(div);
    });
}

function useCurrentLocation() {
    if (!navigator.geolocation) {
        showError('Geolocation is not supported by your browser');
        return;
    }
    
    showLoading();
    hideError();
    
    navigator.geolocation.getCurrentPosition(
        position => {
            const lat = position.coords.latitude;
            const lon = position.coords.longitude;
            document.getElementById('locationInput').value = `${lat},${lon}`;
            getWeather();
        },
        error => {
            hideLoading();
            showError('Unable to retrieve your location: ' + error.message);
        }
    );
}

// Allow Enter key to trigger search
document.getElementById('locationInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        getWeather();
    }
});

function showLoading() {
    document.getElementById('loading').classList.remove('hidden');
}

function hideLoading() {
    document.getElementById('loading').classList.add('hidden');
}

function showError(message) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = message;
    errorDiv.classList.remove('hidden');
}

function hideError() {
    document.getElementById('error').classList.add('hidden');
}

function showResults() {
    document.getElementById('results').classList.remove('hidden');
}

function hideResults() {
    document.getElementById('results').classList.add('hidden');
}

