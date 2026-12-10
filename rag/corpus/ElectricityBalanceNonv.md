# Electricity Balance Non-Validated (Discontinued, please read description) (ElectricityBalanceNonv)

Source: https://www.energidataservice.dk/tso-electricity/ElectricityBalanceNonv

Resolution: 1 hour (PT1H). Data from: 2017-01-01T00:00:00. Update frequency: N/A.

## Description

This dataset is replaced by the new dataset [Generation per Production Type and Exchange](https://www.energidataservice.dk/tso-electricity/GenerationProdTypeExchange) and has been discontinued on January 6, 2026. It will be deleted in 2027. Updates will be published on this page and on [NEWS](https://www.energidataservice.dk/news).

## Comment

Data represents the overall balance of consumption, production, import and export of electricity in an area. Production is divided into main production types.

Note that data is expressed in MWh/h, or average load, not MWh.

Data are based on upscaled real-time power measurements from the SCADA system. More precisely, the values are averages of power measurements every 4th second. **Errors will occur, and will generally not be corrected**. For statistical purposes, see [Production and Consumption - Settlement](https://www.energidataservice.dk/tso-electricity/ProductionConsumptionSettlement).

Gross consumption = sum of production + sum of exchange to connected areas. A positive exchange is import of electricity, while a negative is export. 

The total production is the sum of all production types.

## Caution

All values in the dataset are in 15-minute resolution since 2025-04-23 12.45 CET instead of hour resolution as required by ENTSO-E. Between 2025-04-07 23.45 CET and 2025-04-23 12.45 CET and between 2025-11-21 13.30 CET and 2025-11-26 23.00 CET values are missing sporadically in connection with the transition to 15-minute resolution. The missing data will not be added to the dataset, why data in the period must be used with caution.

This dataset will not be restored to hour resolution, as the dataflow is completely integrated to the ENTSO-E data transfer.

## Columns

- **HourUTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day interval  00:00 - 00:59 and 01:00 covers the second hour (interval) of the day and so forth. Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **HourDK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day, interval 00:00 - 00:59, and 01:00 covers the second hour period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **TotalLoad** (MWh per hour): Total consumption incl. transmission loss.

- **Biomass** (MWh per hour): Average power production from power plants with biomass as main fuel.

- **FossilGas** (MWh per hour): Average power production from power plants with fossil gas as main fuel.

- **FossilHardCoal** (MWh per hour): Average power production from power plants with Fossil Hard Coal as main fuel.

- **FossilOil** (MWh per hour): Average power production from power plants with fossil oil as main fuel.

- **HydroPower** (MWh per hour): Average power production from hydro power plants.

- **OtherRenewable** (MWh per hour): Average power production from power plant with other fuels as main fuel.

- **SolarPower** (MWh per hour): Electricity production from Solar power.

- **Waste** (MWh per hour): Average power production from power plant with waste as main fuel.

- **OnshoreWindPower** (MWh per hour): Average power production from onshore wind power.

- **OffshoreWindPower** (MWh per hour): Electricity production from offshore wind power.

- **ExchangeContinent** (MWh per hour): Exchange of electricity towards continental Europe.

- **ExchangeGreatBelt** (MWh per hour): Exchange of electricity over the Great Belt connection between the price areas DK1 and DK2.

- **ExchangeNordicCountries** (MWh per hour): Exchange of electricity towards Norway and Sweden.

- **ExchangeGreatBritain** (MWh): Exchange to Great Britain.
