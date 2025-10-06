from flask import Blueprint, request
from controller import CountryController, CityController, HourlyWeatherController, DailyWeatherController, ForecastController, WarningController, AlertController

api_bp = Blueprint('api', __name__)

@api_bp.route('/countries', methods=['GET'])
def get_all_countries():
    return CountryController.get_all_countries()

@api_bp.route('/countries/<int:country_id>', methods=['GET'])
def get_country(country_id):
    return CountryController.get_country(country_id)

@api_bp.route('/countries', methods=['POST'])
def add_country():
    data = request.get_json()
    return CountryController.add_country(data)

@api_bp.route('/countries/<int:country_id>', methods=['PUT'])
def update_country(country_id):
    data = request.get_json()
    return CountryController.update_country(country_id, data)

@api_bp.route('/countries/<int:country_id>', methods=['DELETE'])
def delete_country(country_id):
    return CountryController.delete_country(country_id)

# Cities
@api_bp.route('/cities', methods=['GET'])
def get_all_cities():
    return CityController.get_all_cities()

@api_bp.route('/cities/<int:city_id>', methods=['GET'])
def get_city(city_id):
    return CityController.get_city(city_id)

@api_bp.route('/cities/by-country/<int:country_id>', methods=['GET'])
def get_cities_by_country(country_id):
    return CityController.get_cities_by_country(country_id)

@api_bp.route('/cities', methods=['POST'])
def add_city():
    data = request.get_json()
    return CityController.add_city(data)

@api_bp.route('/cities/<int:city_id>', methods=['PUT'])
def update_city(city_id):
    data = request.get_json()
    return CityController.update_city(city_id, data)

@api_bp.route('/cities/<int:city_id>', methods=['DELETE'])
def delete_city(city_id):
    return CityController.delete_city(city_id)

# Hourly weather
@api_bp.route('/hourly', methods=['GET'])
def get_all_hourly():
    return HourlyWeatherController.get_all_hourly()

@api_bp.route('/hourly/<int:hourly_id>', methods=['GET'])
def get_hourly(hourly_id):
    return HourlyWeatherController.get_hourly(hourly_id)

@api_bp.route('/hourly', methods=['POST'])
def add_hourly():
    data = request.get_json()
    return HourlyWeatherController.add_hourly(data)

# Daily weather
@api_bp.route('/daily', methods=['GET'])
def get_all_daily():
    return DailyWeatherController.get_all_daily()

@api_bp.route('/daily/<int:daily_id>', methods=['GET'])
def get_daily(daily_id):
    return DailyWeatherController.get_daily(daily_id)

@api_bp.route('/daily', methods=['POST'])
def add_daily():
    data = request.get_json()
    return DailyWeatherController.add_daily(data)

# Forecasts
@api_bp.route('/forecasts', methods=['GET'])
def get_all_forecasts():
    return ForecastController.get_all_forecasts()

@api_bp.route('/forecasts/<int:forecast_id>', methods=['GET'])
def get_forecast(forecast_id):
    return ForecastController.get_forecast(forecast_id)

# Warnings
@api_bp.route('/warnings', methods=['GET'])
def get_all_warnings():
    return WarningController.get_all_warnings()

@api_bp.route('/warnings/<int:warning_id>', methods=['GET'])
def get_warning(warning_id):
    return WarningController.get_warning(warning_id)

# Alerts
@api_bp.route('/alerts', methods=['GET'])
def get_all_alerts():
    return AlertController.get_all_alerts()

@api_bp.route('/alerts/<int:alert_id>', methods=['GET'])
def get_alert(alert_id):
    return AlertController.get_alert(alert_id)