# ...existing code...
from flask import current_app
from models import User, Course, Module, Test, Question
from datetime import date, datetime

# helper to convert cursor results to list of dicts
def _rows_to_dicts(cursor):
    cols = [d[0] for d in cursor.description] if cursor.description else []
    return [dict(zip(cols, row)) for row in cursor.fetchall()]

# ...existing code...

class CountryDAO:
    @staticmethod
    def get_all_countries():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM countries")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_country_by_id(country_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM countries WHERE country_id = %s", (country_id,))
        row = cur.fetchone()
        cur.close()
        if row:
            cols = [d[0] for d in cur.description] if cur.description else []
            return dict(zip(cols, row))
        return None

    @staticmethod
    def add_country(country_name, country_code):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO countries (country_name, country_code) VALUES (%s, %s)",
            (country_name, country_code)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def update_country(country_id, country_name=None, country_code=None):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "UPDATE countries SET country_name = %s, country_code = %s WHERE country_id = %s",
            (country_name, country_code, country_id)
        )
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0

    @staticmethod
    def delete_country(country_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("DELETE FROM countries WHERE country_id = %s", (country_id,))
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class CityDAO:
    @staticmethod
    def get_all_cities():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM cities")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_city_by_id(city_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM cities WHERE city_id = %s", (city_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def get_cities_by_country(country_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM cities WHERE country_id = %s", (country_id,))
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def add_city(city_name, country_id=None):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO cities (city_name, country_id) VALUES (%s, %s)",
            (city_name, country_id)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def update_city(city_id, city_name=None, country_id=None):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "UPDATE cities SET city_name = %s, country_id = %s WHERE city_id = %s",
            (city_name, country_id, city_id)
        )
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0

    @staticmethod
    def delete_city(city_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("DELETE FROM cities WHERE city_id = %s", (city_id,))
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class WeatherConditionDAO:
    @staticmethod
    def get_all_conditions():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM weather_conditions")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_condition_by_id(condition_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM weather_conditions WHERE condition_id = %s", (condition_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_condition(condition_label, water_temperature=None):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO weather_conditions (condition_label, water_temperature) VALUES (%s, %s)",
            (condition_label, water_temperature)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def update_condition(condition_id, condition_label=None, water_temperature=None):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "UPDATE weather_conditions SET condition_label = %s, water_temperature = %s WHERE condition_id = %s",
            (condition_label, water_temperature, condition_id)
        )
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0

    @staticmethod
    def delete_condition(condition_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("DELETE FROM weather_conditions WHERE condition_id = %s", (condition_id,))
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class HourlyWeatherDAO:
    @staticmethod
    def get_all_hourly():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM hourly_weather")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_hourly_by_id(hourly_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM hourly_weather WHERE hourly_id = %s", (hourly_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_hourly(city_id, condition_id, temperature, humidity, wind_speed, timestamp):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO hourly_weather (city_id, condition_id, temperature, humidity, wind_speed, timestamp) VALUES (%s, %s, %s, %s, %s, %s)",
            (city_id, condition_id, temperature, humidity, wind_speed, timestamp)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def delete_hourly(hourly_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("DELETE FROM hourly_weather WHERE hourly_id = %s", (hourly_id,))
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class DailyWeatherDAO:
    @staticmethod
    def get_all_daily():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM daily_weather")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_daily_by_id(daily_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM daily_weather WHERE daily_id = %s", (daily_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_daily(city_id, condition_id, date_value, high_temperature, low_temperature):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO daily_weather (city_id, condition_id, date, high_temperature, low_temperature) VALUES (%s, %s, %s, %s, %s)",
            (city_id, condition_id, date_value, high_temperature, low_temperature)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def delete_daily(daily_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("DELETE FROM daily_weather WHERE daily_id = %s", (daily_id,))
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class ForecastDAO:
    @staticmethod
    def get_all_forecasts():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM weather_forecasts")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_forecast_by_id(forecast_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM weather_forecasts WHERE forecast_id = %s", (forecast_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_forecast(city_id, forecast_type, forecast_date):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO weather_forecasts (city_id, forecast_type, forecast_date) VALUES (%s, %s, %s)",
            (city_id, forecast_type, forecast_date)
        )
        current_app.mysql.connection.commit()
        cur.close()


class WarningDAO:
    @staticmethod
    def get_all_warnings():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM weather_warnings")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_warning_by_id(warning_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM weather_warnings WHERE warning_id = %s", (warning_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_warning(city_id, warning_type, warning_message, warning_date):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO weather_warnings (city_id, warning_type, warning_message, warning_date) VALUES (%s, %s, %s, %s)",
            (city_id, warning_type, warning_message, warning_date)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def delete_warning(warning_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("DELETE FROM weather_warnings WHERE warning_id = %s", (warning_id,))
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class UserPreferencesDAO:
    @staticmethod
    def get_all_preferences():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM user_preferences")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_preference_by_user(user_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM user_preferences WHERE user_id = %s", (user_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_preference(user_id, city_id, preferred_units):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO user_preferences (user_id, city_id, preferred_units) VALUES (%s, %s, %s)",
            (user_id, city_id, preferred_units)
        )
        current_app.mysql.connection.commit()
        cur.close()

    @staticmethod
    def update_preference(user_id, city_id=None, preferred_units=None):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "UPDATE user_preferences SET city_id = %s, preferred_units = %s WHERE user_id = %s",
            (city_id, preferred_units, user_id)
        )
        current_app.mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0


class HistoricalWeatherDAO:
    @staticmethod
    def get_all_history():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM historical_weather")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_history_by_id(history_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM historical_weather WHERE history_id = %s", (history_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_history(city_id, condition_id, date_value, temperature, humidity):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO historical_weather (city_id, condition_id, date, temperature, humidity) VALUES (%s, %s, %s, %s, %s)",
            (city_id, condition_id, date_value, temperature, humidity)
        )
        current_app.mysql.connection.commit()
        cur.close()


class AlertDAO:
    @staticmethod
    def get_all_alerts():
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM alerts")
        rows = _rows_to_dicts(cur)
        cur.close()
        return rows

    @staticmethod
    def get_alert_by_id(alert_id):
        cur = current_app.mysql.connection.cursor()
        cur.execute("SELECT * FROM alerts WHERE alert_id = %s", (alert_id,))
        row = cur.fetchone()
        if not row:
            cur.close()
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        cur.close()
        return result

    @staticmethod
    def add_alert(city_id, alert_type, alert_message, alert_date):
        cur = current_app.mysql.connection.cursor()
        cur.execute(
            "INSERT INTO alerts (city_id, alert_type, alert_message, alert_date) VALUES (%s, %s, %s, %s)",
            (city_id, alert_type, alert_message, alert_date)
        )
        current_app.mysql.connection.commit()
        cur.close()