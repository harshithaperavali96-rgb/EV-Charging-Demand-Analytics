
-- EV Charging Demand Analytics
-- Database: MySQL

CREATE DATABASE IF NOT EXISTS ev_charging;

USE ev_charging;

-- Create charging sessions table

CREATE TABLE IF NOT EXISTS charging_sessions (
    session_id INT PRIMARY KEY,
    station_id VARCHAR(20) NOT NULL,
    date DATE NOT NULL,
    start_hour INT,
    duration_minutes INT,
    energy_kwh DECIMAL(10,2),
    temperature DECIMAL(5,2),
    day_type VARCHAR(20)
);

-- Import dataset.csv into charging_sessions
-- using the MySQL Table Data Import Wizard.

-- 1. Display all charging records

SELECT * FROM charging_sessions;

-- 2. Total number of charging sessions

SELECT COUNT(*) AS total_sessions
FROM charging_sessions;

-- 3. Total energy consumption

SELECT SUM(energy_kwh) AS total_energy_kwh
FROM charging_sessions;

-- 4. Average energy consumption

SELECT ROUND(AVG(energy_kwh), 2) AS average_energy
FROM charging_sessions;

-- 5. Station-wise energy consumption

SELECT station_id,
       SUM(energy_kwh) AS total_energy
FROM charging_sessions
GROUP BY station_id
ORDER BY total_energy DESC;

-- 6. Peak charging start hour

SELECT start_hour,
       SUM(energy_kwh) AS total_demand
FROM charging_sessions
GROUP BY start_hour
ORDER BY total_demand DESC
LIMIT 1;

-- 7. Weekday vs weekend charging demand

SELECT day_type,
       COUNT(*) AS total_sessions,
       ROUND(AVG(energy_kwh), 2) AS average_energy,
       SUM(energy_kwh) AS total_energy
FROM charging_sessions
GROUP BY day_type;

-- 8. Average charging duration by station

SELECT station_id,
       ROUND(AVG(duration_minutes), 2)
       AS average_duration
FROM charging_sessions
GROUP BY station_id;

-- 9. High energy consumption sessions

SELECT session_id,
       station_id,
       energy_kwh
FROM charging_sessions
WHERE energy_kwh > 25
ORDER BY energy_kwh DESC;

-- 10. Daily energy demand

SELECT date,
       SUM(energy_kwh) AS daily_demand
FROM charging_sessions
GROUP BY date
ORDER BY date;

-- 11. Station-wise charging activity

SELECT station_id,
       COUNT(*) AS charging_sessions,
       SUM(duration_minutes) AS total_charging_minutes
FROM charging_sessions
GROUP BY station_id;

-- 12. Average charging power

SELECT session_id,
       station_id,
       ROUND(
           energy_kwh * 60.0 /
           NULLIF(duration_minutes, 0), 2
       ) AS average_power_kw
FROM charging_sessions;

-- 13. Most frequently used charging station

SELECT station_id,
       COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY station_id
ORDER BY total_sessions DESC;

-- 14. Monthly energy consumption

SELECT YEAR(date) AS charging_year,
       MONTH(date) AS charging_month,
       SUM(energy_kwh) AS monthly_energy
FROM charging_sessions
GROUP BY YEAR(date), MONTH(date)
ORDER BY charging_year, charging_month;
