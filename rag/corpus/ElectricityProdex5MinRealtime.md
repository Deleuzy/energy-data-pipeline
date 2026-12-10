# Electricity Production and Exchange 5 min Realtime (ElectricityProdex5MinRealtime)

Source: https://www.energidataservice.dk/tso-electricity/ElectricityProdex5MinRealtime

Resolution: 5 minutes (PT5M). Data from: 2015-01-01T00:00:00. Update frequency: PT5M.

## Description

The electricity production and exchange in MW in 5 minutes intervals and updated every 5 minutes.

## Comment

**NOTE:** Data are based on upscaled real-time power measurements from the SCADA system. **Errors will occur, and will generally not be corrected.** For statistical purposes, see [Production and Consumption - Settlement](https://www.energidataservice.dk/tso-electricity/ProductionConsumptionSettlement).

The total load, including loses, is calculated as the sum of production from power plants, solar and wind power plus the exchange to Germany, Sweden, Norway, and The Netherlands. The exchange between Bornholm and Price area SE4 is included in the exchange DK2 to Sweden, and should not be taken into account.

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=now&startOffset=-PT15M](https://api.energidataservice.dk/dataset/ElectricityProdex5MinRealtime?start=now&startOffset=-PT15M) is a good approach. Making a request every few minutes or so is sufficient to ensure getting the latest data.

## Caution

The dataset currently contains errors, with solar power production incorrectly reported during nighttime hours.

Due to technical issues the switch from Daylight Saving Time (DST) has caused missing values between 2026-10-25 00.00 and 01.00 UTC. The values will not be added.

## Columns

- **Minutes5UTC**: UTC timestamp at which the values are valid.

- **Minutes5DK**: Timestamp (in the _Danish time zone_) at which the values are valid.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **ProductionLt100MW** (MW): Production on plants with a capacity lower than 100MW.

- **ProductionGe100MW** (MW): Production on plants with a capacity greater than or equal to 100MW. Data based on energy measurements.

- **OffshoreWindPower** (MW): Electricity production from offshore wind power.

- **OnshoreWindPower** (MW): Electricity production from onshore wind power.

- **SolarPower** (MW): Electricity production from Solar power.

- **ExchangeGreatBelt** (MW): Exchange of electricity over the Great Belt connection between DK1 and DK2.

- **ExchangeGermany** (MW): Power exchange to Germany from Price Area.

- **ExchangeNetherlands** (MW): Exchange of electricity between Denmark and the Netherlands.

- **ExchangeGreatBritain** (MWh per hour): Exchange to Great Britain.

- **ExchangeNorway** (MW): Power exchange to Norway from Price Area.

- **ExchangeSweden** (MW): Power exchange to Sweden from Price Area.

- **BornholmSE4** (MW): Exchange of electricity between Bornholm and the price area SE4 (Sweden).
