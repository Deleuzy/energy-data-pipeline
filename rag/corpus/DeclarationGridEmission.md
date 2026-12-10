# Declaration Grid Emission (DeclarationGridEmission)

Source: https://www.energidataservice.dk/tso-electricity/DeclarationGridEmission

Resolution: 1 hour (PT1H). Data from: 2017-01-01T01:00:00. Update frequency: PT1H.

## Description

Emissions per hour in the average grid mix per hour for electricity in the grid, both transmission and distribution. It excludes self consumption.

## Comment

* For the average emissions in the transmission, excluding the locally consumed renewables, please see [Declaration, Transmission Emissions](https://www.energidataservice.dk/tso-electricity/DeclarationTransmissionEmission).
* Is part of the environmental declaration per hour per bidding zone (price area), the grid mix is found in [Declaration Grid Mix](https://www.energidataservice.dk/tso-electricity/DeclarationGridmix).

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=now&startOffset=-PT3H](https://api.energidataservice.dk/dataset/DeclarationGridEmission?start=now&startOffset=-PT3H) is a good approach. Making a request every 30 minutes or so is sufficient to ensure getting the latest data.

## Caution

The dataset has changed as part of the [transition to DataHub 3.0](https://www.energidataservice.dk/news#154).\
The URL/endpoint will remain unchanged. However, the values will be calculated using a different method. **Implemented on November 24.**

## Columns

- **HourUTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day interval  00:00 - 00:59 and 01:00 covers the second hour (interval) of the day and so forth. Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **HourDK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day, interval 00:00 - 00:59, and 01:00 covers the second hour period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **FuelAllocationMethod** (text): In Combined Heat and Power plants (CHP), the fuel consumption must be distributed between electricity and heat production for the calculation of emissions per kWh. The following 3 methods are specified here:

* Total: indicates the total emissions and fuel consumption for the total electricity and heat production.
* 125%: Deducts a fuel consumption corresponding to the heat being produced with 125% efficiency, i.e. 0.8 GJ is deducted per 1 GJ of heat produced.
* 200%: Deducts a fuel consumption corresponding to the heat being produced with 200% efficiency, i.e. 0.5 GJ is deducted per 1 GJ of heat produced.

- **Version** (text): The version of the declaration.

- **CO2originPerkWh** (Number): CO2 emission per kWh at incineration.

- **CO2PerkWh** (g/kWh): CO2 emissions per consumed kWh.

- **CH4PerkWh** (mg/kWh): CH4 emissions per consumed kWh using the 125% meth-od. To calculate the emission rate from CH4 the 125% method is used, which means that coproduced heat is produced by a given efficiency by 125%.

- **N2OPerkWh** (mg/kWh): N2O emissions per consumed kWh using the 125% method.

- **TFactor** (Number): The factor emission are multiplied with to consider looses in the transmission system.

- **DFactor** (Number): The factor emission are multiplied with to consider looses in the distribution system.
