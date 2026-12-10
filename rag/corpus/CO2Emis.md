# CO2 Emission (CO2Emis)

Source: https://www.energidataservice.dk/tso-electricity/CO2Emis

Resolution: 5 minutes (PT5M). Data from: 2017-01-01T00:00:00. Update frequency: PT5M.

## Description

The dataset is an updated near up-to-date history for the CO2 emission from electricity consumed in Denmark measured in g/kWh. This is initial data, for more updated emission, please see [Declaration Grid Emission](https://www.energidataservice.dk/tso-electricity/DeclarationGridEmission).

## Comment

The calculations for the CO2 emissions are based on emissions from each power plant above 10MW and where all power plants below 10MW is regarded as one power plant. Furthermore, the calculations are based on production per hour, consumption per hour and exchange per hour.

Please also note:
* To calculate the emission rate from CO2, the 125% method is used, which means that coproduced heat is produced by a given efficiency by 125%. 

For further information, please read [Deklarationer af EL](https://energinet.dk/el/gron-el/eldeklarationer) (Danish). 

Data are based on upscaled real-time power measurements from the SCADA system. **Errors will occur, and will generally not be corrected.** 

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=StartOfDay](https://api.energidataservice.dk/dataset/CO2Emis?start=StartOfDay) is a good approach. Making a request every few minutes or so is sufficient to ensure getting the latest data.

## Caution

Due to technical issues the switch from Daylight Saving Time (DST) has caused missing values between 2026-10-25 00.00 and 01.00 UTC. The values will not be added.

## Columns

- **Minutes5UTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00:00 o’clock is the first 5 minutes of a given day, interval 00:00:00 - 00:04:59, and 00:05:00 covers the second 5 minutes period (interval) of the day and so forth. 

Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **Minutes5DK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00:00 o’clock is the first 5 minutes of a given day, interval 00:00:00 - 00:04:59, and 00:05:00 covers the second 5 minutes period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **CO2Emission** (g/kWh): The estimated value for the emission in g/kWh for the relevant 5 minutes period.
