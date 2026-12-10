# Forecast Wind and Solar Power, Hour Resolution (Forecasts_Hour)

Source: https://www.energidataservice.dk/tso-electricity/Forecasts_Hour

Resolution: 1 hour (PT1H). Data from: 2019-10-31T00:00:00. Update frequency: PT5M.

## Description

Forecast of wind and solar power with a resolution of one hour.

## Comment

Solar power forecasts are not updated between 6pm and 6am. Therefore, no 5 Hour forecast exists for Solar power between 11pm and 11am.

1 Hour and 5 Hour forecasts are released up to 15 minutes before the start of the forecast and might be updated until 1 minute before the forecast starts. Within this time frame up to 3 updates can take place. 

The hourly forecast values are calculated from the values in [Forecast Wind and Solar power, 5min](https://www.energidataservice.dk/tso-electricity/Forecasts_5Min).

The following illustrates how the value from 14:00 to 15:00 is calculated:
((Value at 14:00) / 2 + (All values from 14:05 to 14:55) + (Value at 15:00) / 2) / 12.

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=now](https://api.energidataservice.dk/dataset/Forecasts_Hour?start=now) is a good approach. Making a request every few minutes or so is sufficient to ensure getting the latest data.

## Caution

Data from the Thor offshore wind farm is not included in this dataset.

Due to a technical issue data is missing in the period April 12th-16th 2024 and will not be available.

## Columns

- **HourUTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day interval  00:00 - 00:59 and 01:00 covers the second hour (interval) of the day and so forth. Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **HourDK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day, interval 00:00 - 00:59, and 01:00 covers the second hour period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **ForecastType** (text): Solar, Offshore Wind or Onshore wind

- **ForecastDayAhead** (MWh per hour): Forecast for the next day is published at 18:00 Danish time zone. The forecast is generated at 17:50 Danish time zone.

- **ForecastIntraday** (MWh per hour): The forecast for the coming day at 6am Danish time zone.  Also published at ENTSO-E tranparency platform.

- **Forecast5Hour** (MWh per hour): The forecast valid 5 hours ahead in time.

- **Forecast1Hour** (MWh per hour): The forecast valid 1 hours ahead in time.

- **ForecastCurrent** (MWh per hour): The forecast valid for the current time.

- **TimestampUTC**: UTC timestamp at which the "current forecast" was done.

- **TimestampDK**: Timestamp (in the _Danish time zone_) at which the "current forecast" was done.
