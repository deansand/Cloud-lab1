# ...existing code...
from flask import jsonify, request
from dao import CountryDAO, CityDAO, HourlyWeatherDAO, DailyWeatherDAO, ForecastDAO, WarningDAO, AlertDAO
from datetime import datetime, date

class CountryController:
    @staticmethod
    def get_all_countries():
        countries = CountryDAO.get_all_countries()
        return jsonify([c for c in countries])

    @staticmethod
    def get_country(country_id):
        country = CountryDAO.get_country_by_id(country_id)
        if country:
            return jsonify(country)
        return jsonify({'message': 'Country not found'}), 404

    @staticmethod
    def add_country(data):
        CountryDAO.add_country(data['country_name'], data['country_code'])
        return jsonify({'message': 'Country added successfully!'}), 201

    @staticmethod
    def update_country(country_id, data):
        ok = CountryDAO.update_country(country_id, data.get('country_name'), data.get('country_code'))
        if ok:
            return jsonify({'message': 'Country updated successfully!'}), 200
        return jsonify({'message': 'Country not found'}), 404

    @staticmethod
    def delete_country(country_id):
        ok = CountryDAO.delete_country(country_id)
        if ok:
            return jsonify({'message': 'Country deleted successfully!'}), 200
        return jsonify({'message': 'Country not found'}), 404


class CityController:
    @staticmethod
    def get_all_cities():
        cities = CityDAO.get_all_cities()
        return jsonify([c for c in cities])

    @staticmethod
    def get_city(city_id):
        city = CityDAO.get_city_by_id(city_id)
        if city:
            return jsonify(city)
        return jsonify({'message': 'City not found'}), 404

    @staticmethod
    def get_cities_by_country(country_id):
        cities = CityDAO.get_cities_by_country(country_id)
        return jsonify([c for c in cities])

    @staticmethod
    def add_city(data):
        CityDAO.add_city(data['city_name'], data.get('country_id'))
        return jsonify({'message': 'City added successfully!'}), 201

    @staticmethod
    def update_city(city_id, data):
        ok = CityDAO.update_city(city_id, data.get('city_name'), data.get('country_id'))
        if ok:
            return jsonify({'message': 'City updated successfully!'}), 200
        return jsonify({'message': 'City not found'}), 404

    @staticmethod
    def delete_city(city_id):
        ok = CityDAO.delete_city(city_id)
        if ok:
            return jsonify({'message': 'City deleted successfully!'}), 200
        return jsonify({'message': 'City not found'}), 404


class HourlyWeatherController:
    @staticmethod
    def get_all_hourly():
        rows = HourlyWeatherDAO.get_all_hourly()
        return jsonify([r for r in rows])

    @staticmethod
    def get_hourly(hourly_id):
        row = HourlyWeatherDAO.get_hourly_by_id(hourly_id)
        if row:
            return jsonify(row)
        return jsonify({'message': 'Hourly record not found'}), 404

    @staticmethod
    def add_hourly(data):
        # expecting ISO timestamp or MySQL-compatible string
        ts = data.get('timestamp')
        try:
            if ts:
                timestamp = datetime.fromisoformat(ts) if 'T' in ts or '-' in ts else None
            else:
                timestamp = None
        except Exception:
            return jsonify({'message': 'Invalid timestamp format'}), 400

        HourlyWeatherDAO.add_hourly(
            data.get('city_id'),
            data.get('condition_id'),
            data.get('temperature'),
            data.get('humidity'),
            data.get('wind_speed'),
            timestamp or data.get('timestamp')
        )
        return jsonify({'message': 'Hourly weather added successfully!'}), 201


class DailyWeatherController:
    @staticmethod
    def get_all_daily():
        rows = DailyWeatherDAO.get_all_daily()
        return jsonify([r for r in rows])

    @staticmethod
    def get_daily(daily_id):
        row = DailyWeatherDAO.get_daily_by_id(daily_id)
        if row:
            return jsonify(row)
        return jsonify({'message': 'Daily record not found'}), 404

    @staticmethod
    def add_daily(data):
        d = data.get('date')
        try:
            if d:
                parsed = date.fromisoformat(d)
            else:
                parsed = None
        except Exception:
            return jsonify({'message': 'Invalid date format'}), 400

        DailyWeatherDAO.add_daily(
            data.get('city_id'),
            data.get('condition_id'),
            parsed or data.get('date'),
            data.get('high_temperature'),
            data.get('low_temperature')
        )
        return jsonify({'message': 'Daily weather added successfully!'}), 201


class ForecastController:
    @staticmethod
    def get_all_forecasts():
        rows = ForecastDAO.get_all_forecasts()
        return jsonify([r for r in rows])

    @staticmethod
    def get_forecast(forecast_id):
        row = ForecastDAO.get_forecast_by_id(forecast_id)
        if row:
            return jsonify(row)
        return jsonify({'message': 'Forecast not found'}), 404


class WarningController:
    @staticmethod
    def get_all_warnings():
        rows = WarningDAO.get_all_warnings()
        return jsonify([r for r in rows])

    @staticmethod
    def get_warning(warning_id):
        row = WarningDAO.get_warning_by_id(warning_id)
        if row:
            return jsonify(row)
        return jsonify({'message': 'Warning not found'}), 404


class AlertController:
    @staticmethod
    def get_all_alerts():
        rows = AlertDAO.get_all_alerts()
        return jsonify([r for r in rows])

    @staticmethod
    def get_alert(alert_id):
        row = AlertDAO.get_alert_by_id(alert_id)
        if row:
            return jsonify(row)
        return jsonify({'message': 'Alert not found'}), 404
# ...existing code...