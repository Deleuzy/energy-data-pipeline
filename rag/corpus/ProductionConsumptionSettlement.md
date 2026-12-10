# Production and Consumption - Settlement (ProductionConsumptionSettlement)

Source: https://www.energidataservice.dk/tso-electricity/ProductionConsumptionSettlement

Resolution: 1 hour (PT1H). Data from: 2005-01-01T00:00:00. Update frequency: P1D.

## Description

Production and consumption based on settlement data from Datahub. Data from 2005, but please note additional info in comments.

## Comment

Data is updated with a 9-15 day delay.

Measurement data may be updated up to 2 years after the specific date, however data is normally 99% correct after 15 days, and will gradually be improved with the last update after 3 months. After 3 months, data will normally be 99,9% correct.

Data from 2005, but not in all rows:
* Commercial power self consumption terminated as of 1/9 2026 duo to unreliable source. Energinet does not have reliable data on self consumption.
* Commercial power separated from local power from 2021.
* Solar power divided into the four columns from 2020. Before 2020 all solar power is placed in SolarPowerSelfConMWh.
* Transmission grid loss from 1/10 2008. Zero is actually a null.
* GridLossDistributionMWh and GridLossInterconnectorsMWh from 1/1 2021.
* In some cases, zero should actually be a null.

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=now&startOffset=-P15D](https://api.energidataservice.dk/dataset/ProductionConsumptionSettlement?start=now&startOffset=-P15D) is a good approach. Making a request once daily after 8:30 CET is sufficient to ensure getting the latest data.\
Since data may be updated up to 6 months retrospectively, it is recommended to request a larger volume of data once each month to ensure accurate results.

## Caution

The dataset has changed as part of the [transition to DataHub 3.0](https://www.energidataservice.dk/news#154).\
The URL/endpoint will remain unchanged. However, the values will be calculated using a different method for dates from 2026-09-01 and forward. Values in the "Commercial power self-consumption" column will be unavailable for an extended period of time. **Implemented on October 7.**

## Columns

- **HourUTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day interval  00:00 - 00:59 and 01:00 covers the second hour (interval) of the day and so forth. Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **HourDK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day, interval 00:00 - 00:59, and 01:00 covers the second hour period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **CentralPowerMWh** (MWh): Electricity production from central thermal power plants.

- **LocalPowerMWh** (MWh): Sum of production from local Combined Heat and Power units (CHP).

- **CommercialPowerMWh** (MWh): Commercial power plant not only operates to deliver power to grid, but mainly serve other purposes. This could be waste incineration or any other process, where the electricity production could be considered as a bi-product.

- **LocalPowerSelfConMWh** (MWh per hour): Production from commercial power plants, that is not delivered to the grid. Named before commercial power was separated from Local power, therefor the confusing DB name.  NOTE: Has gradually become less reliable, and is terminated from 1/9 2026. Energinet does not have reliable measurements of self consumption.

- **OffshoreWindLt100MW_MWh** (MWh): Production from Offshore wind power plants with an installed capacity under 100 MW.

- **OffshoreWindGe100MW_MWh** (MWh): Production from Offshore wind power plants with an installed capacity greater or equal to 100 MW.

- **OnshoreWindLt50kW_MWh** (MWh): Production from onshore wind power generators with an installed capacity under 50 kW.

- **OnshoreWindGe50kW_MWh** (MWh): Production from onshore wind power generators with an installed capacity greater or equal to 50 kW.

- **HydroPowerMWh** (MWh): Production from Hydro power.

- **SolarPowerLt10kW_MWh** (MWh): Production from solar panels with an installed capacity below 10 kW.

- **SolarPowerGe10Lt40kW_MWh** (MWh): Production from solar panels with an installed capacity between 10 and 40 kW (10 kW included).

- **SolarPowerGe40kW_MWh** (MWh): Production from solar panels with an installed capacity greater than, or equal to 40 kW.

- **SolarPowerSelfConMWh** (MWh): The estimated production from solar panels, which has been consumed rather than released to the grid. The value is the difference between the modelled (expected) production and the actual production from solar panels. When the modelled value is smaller than the actual value, the local power self-consumption is set to zero.

- **UnknownProdMWh** (MWh): Production without technology information.

- **ExchangeNO_MWh** (MWh): Exchange of Energy to Norway. Negative values are Export, positive values are import.

- **ExchangeSE_MWh** (MWh): Exchange of Energy to Sweden. Negative values are export, positive values are import.

- **ExchangeGE_MWh** (MWh): Exchange of Energy to Germany. Negative values are Export, positive values are import.

- **ExchangeNL_MWh** (MWh): Exchange of Energy to the Netherlands. Negative values are Export, positive values are import.

- **ExchangeGB_MWh** (MWh): Exchange of Energy to Great Britain. Negative values are Export, positive values are import.

- **ExchangeGreatBelt_MWh** (MWh): Exchange of Energy over the Great Belt connection. Negative values are Export, positive values are import.

- **GrossConsumptionMWh** (MWh): The total Gross consumption including losses in the electricity grid. Calculated as sum of all production including self-consumption plus sum of exchange. 

**Note**: Includes "*Commercial power self-consumption*", and therefor higher than in the dataset "Generation per Production Type and Exchange". However, "*Commercial power self-consumption*" is very uncertain, and overlaps *"Solar Power Self Consumption"*, and therefor to be excluded i the total consumption.

- **GridLossTransmissionMWh** (MWh): Internal Losses in the transmission grid.

- **GridLossInterconnectorsMWh** (MWh): Grid losses on interconnectors.

- **GridLossDistributionMWh** (MWh): Losses in the distribution grid.

- **PowerToHeatMWh** (MWh): Conversion of Electricity to heat, often in district heating systems. Please read comments
