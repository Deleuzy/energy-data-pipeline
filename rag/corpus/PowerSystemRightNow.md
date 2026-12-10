# Power System Right Now (PowerSystemRightNow)

Source: https://www.energidataservice.dk/tso-electricity/PowerSystemRightNow

Resolution: 1 minute (PT1M). Data from: 2018-10-31T00:00:00. Update frequency: PT1M.

## Description

Production, flow, and balance on interconnectors right now in one-minute resolution.

## Comment

**NOTE:** Data are based on upscaled realtime power measurements from the SCADA system. **Errors will occur, and will generally not be corrected.** For statistical purposes, see [Production and Consumption - Settlement](https://www.energidataservice.dk/tso-electricity/ProductionConsumptionSettlement).

---
**API Request Frequency** \
To get the most up-to-date data, calling the API with a dynamic timestamp such as [start=now&startOffset=-PT10M](https://api.energidataservice.dk/dataset/PowerSystemRightNow?start=now&startOffset=-PT10M) is a good approach. Making a request every minute or so is sufficient to ensure getting the latest data.

## Caution

The dataset currently contains errors, with solar power production incorrectly reported during nighttime hours.

Due to technical issues the switch from Daylight Saving Time (DST) has caused missing values between 2026-10-25 00.00 and 01.00 UTC. The values will not be added.

The following 4 columns have been deleted, as the data may be inaccurate due to new sources: 
* Imbalance DK1/DK2
* mFRR activated DK1/DK2. See instead [Realtime Electricity Market Data](https://www.energidataservice.dk/datasets/realtime-electricity-market).

## Columns

- **Minutes1UTC**: UTC timestamp at which the values are valid.

- **Minutes1DK**: Timestamp (in the _Danish time zone_) at which the values are valid.

- **CO2Emission** (g/kWh): The estimated value for the emission in g/kWh for the relevant 5 minutes period.

- **ProductionGe100MW** (MW): Production on plants with a capacity greater than or equal to 100MW. Data based on energy measurements.

- **ProductionLt100MW** (MW): Production on plants with a capacity lower than 100MW.

- **SolarPower** (MW): Electricity production from Solar power.

- **OffshoreWindPower** (MW): Electricity production from offshore wind power.

- **OnshoreWindPower** (MW): Average power production from onshore wind power.

- **Exchange_Sum** (MW): Total exchange of electricity.

- **Exchange_DK1_DE** (MW): Exchange between DK1 and Germany.

- **Exchange_DK1_NL** (MW): Exchange between DK1 and the Nederlands.

- **Exchange_DK1_GB** (MW): Exchange between DK1 and Great Britain.

- **Exchange_DK1_NO** (MW): Exchange between DK1 and Norway.

- **Exchange_DK1_SE** (MW): Exchange between DK1 and Sweden.

- **Exchange_DK1_DK2** (MW): Exchange between DK1 (Jutland) and DK2 (Zealand).

- **Exchange_DK2_DE** (MW): Exchange between DK2 and Germany.

- **Exchange_DK2_SE** (MW): Exchange between DK2 and Sweden.

- **Exchange_Bornholm_SE** (MW): Exchange between Bornholm and Sweden.

- **aFRR_ActivatedDK1** (MW): Activated aFRR regulation in MW for price area DK1. 
Positive value indicates upward regulation need.
Negative value indicates downward regulation need.

- **aFRR_ActivatedDK2** (MW): Activated aFRR regulation in MW for price area DK2. 
Positive value indicates upward regulation need.
Negative value indicates downward regulation need.
