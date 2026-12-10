# CO2 Emission Prognosis (CO2EmisProg)

Source: https://www.energidataservice.dk/tso-electricity/CO2EmisProg

Resolution: 5 minutes (PT5M). Data from: 2017-01-01T00:00:00. Update frequency: PT5M.

## Description

The dataset is an estimated prognosis following the day-ahead market. The forecast is normally released at 15.00 for the following day, and then adjusted during the intraday trade.

## Comment

The forecast is based on the production schedules for each power plant, combined with the CO2 emission per kWh per power plant. The forecast is updated with the production schedules during the day.

Please also note: 
* Depending on the time of the day, an update of the prognosis may include estimates for more than 9 hours, but every update will have at least 9 hours into the future. 
* The resolution of the data is 5 minutes, but the update frequency is a bit slower, which is 15 minutes. 
* To calculate the emission rate from CO2, the 125% method is used, which means that coproduced heat is produced by a given efficiency by 125%. Losses are not included. Average losses are approximately 2.5% in transmission and 4% in distribution.

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=now](https://api.energidataservice.dk/dataset/CO2EmisProg?start=now) is a good approach. Making a request every few minutes or so is sufficient to ensure getting the latest data.

## Columns

- **Minutes5UTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00:00 o’clock is the first 5 minutes of a given day, interval 00:00:00 - 00:04:59, and 00:05:00 covers the second 5 minutes period (interval) of the day and so forth. 

Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **Minutes5DK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00:00 o’clock is the first 5 minutes of a given day, interval 00:00:00 - 00:04:59, and 00:05:00 covers the second 5 minutes period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **CO2Emission** (g/kWh): The estimated value for the emission in g/kWh for the relevant 5 minutes period.
