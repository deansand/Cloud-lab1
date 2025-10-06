SET FOREIGN_KEY_CHECKS=0;

CREATE DATABASE IF NOT EXISTS AccuWeather;

USE AccuWeather;

-- Table for countries
DROP TABLE IF EXISTS countries;
CREATE TABLE countries (
    country_id INT AUTO_INCREMENT PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL,
    country_code VARCHAR(10) NOT NULL UNIQUE
);

-- Table for cities
DROP TABLE IF EXISTS cities;
CREATE TABLE cities (
    city_id INT AUTO_INCREMENT PRIMARY KEY,
    city_name VARCHAR(100) NOT NULL,
    country_id INT,
    FOREIGN KEY (country_id) REFERENCES countries(country_id) ON DELETE CASCADE
);

-- Table for weather conditions
DROP TABLE IF EXISTS weather_conditions;
CREATE TABLE weather_conditions (
    condition_id INT AUTO_INCREMENT PRIMARY KEY,
    condition_label VARCHAR(50) NOT NULL,
    water_temperature DECIMAL(5,2) DEFAULT NULL
);

-- Table for hourly weather
DROP TABLE IF EXISTS hourly_weather;
CREATE TABLE hourly_weather (
    hourly_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    condition_id INT,
    temperature DECIMAL(5,2) NOT NULL,
    humidity DECIMAL(5,2) NOT NULL,
    wind_speed DECIMAL(5,2) NOT NULL,
    timestamp DATETIME NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE CASCADE,
    FOREIGN KEY (condition_id) REFERENCES weather_conditions(condition_id) ON DELETE SET NULL
);

-- Table for daily weather
DROP TABLE IF EXISTS daily_weather;
CREATE TABLE daily_weather (
    daily_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    condition_id INT,
    date DATE NOT NULL,
    high_temperature DECIMAL(5,2) NOT NULL,
    low_temperature DECIMAL(5,2) NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE CASCADE,
    FOREIGN KEY (condition_id) REFERENCES weather_conditions(condition_id) ON DELETE SET NULL
);

-- Table for weather forecasts
DROP TABLE IF EXISTS weather_forecasts;
CREATE TABLE weather_forecasts (
    forecast_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    forecast_type ENUM('1_day', '2_days', '7_days', '14_days') NOT NULL,
    forecast_date DATE NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE CASCADE
);

-- Table for weather warnings
DROP TABLE IF EXISTS weather_warnings;
CREATE TABLE weather_warnings (
    warning_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    warning_type VARCHAR(100) NOT NULL,
    warning_message TEXT NOT NULL,
    warning_date DATE NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE CASCADE
);

-- Table for user preferences (optional)
DROP TABLE IF EXISTS user_preferences;
CREATE TABLE user_preferences (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    preferred_units ENUM('metric', 'imperial') NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE SET NULL
);

-- Table for historical weather data
DROP TABLE IF EXISTS historical_weather;
CREATE TABLE historical_weather (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    condition_id INT,
    date DATE NOT NULL,
    temperature DECIMAL(5,2) NOT NULL,
    humidity DECIMAL(5,2) NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE CASCADE,
    FOREIGN KEY (condition_id) REFERENCES weather_conditions(condition_id) ON DELETE SET NULL
);

-- Table for alerts
DROP TABLE IF EXISTS alerts;
CREATE TABLE alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT,
    alert_type VARCHAR(100) NOT NULL,
    alert_message TEXT NOT NULL,
    alert_date DATE NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id) ON DELETE CASCADE
);

SET FOREIGN_KEY_CHECKS=1;

INSERT INTO countries (country_name, country_code) VALUES
  ('Ukraine', 'UA'),
  ('United States', 'US'),
  ('Poland', 'PL'),
  ('Germany', 'DE'),
  ('France', 'FR'),
  ('Japan', 'JP'),
  ('Canada', 'CA'),
  ('Australia', 'AU'),
  ('Brazil', 'BR'),
  ('India', 'IN');