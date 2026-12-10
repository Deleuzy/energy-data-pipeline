# Elspot Prices (Discontinued – see description) (Elspotprices)

Source: https://www.energidataservice.dk/tso-electricity/Elspotprices

Resolution: 1 hour (PT1H). Data from: 1999-07-01T00:00:00. Update frequency: N/A.

## Description

This dataset is no longer updated. For data after 2025-09-30 see [Day-Ahead Prices](https://energidataservice.dk/tso-electricity/DayAheadPrices).

---

Day ahead spotprices in Denmark (DK) and neighbouring countries.

## Comment

From February 1st, 2025, the Spot Price (DKK) is calculated based on the Spot Price (EUR) and the Euro exchange rate from Danmarks Nationalbank. It may therefore deviate from Danish spot prices seen elsewhere.

From February 7th, 2025, the SYSTEM price is no longer available.

In Nord Pool Spot market players can buy and sell electricity for delivery the following day in their own area - Norway, Sweden, Finland, Denmark or Germany. The day-ahead prices indicate the balance between supply and demand.

## Columns

- **HourUTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day interval  00:00 - 00:59 and 01:00 covers the second hour (interval) of the day and so forth. Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **HourDK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day, interval 00:00 - 00:59, and 01:00 covers the second hour period (interval) of the day and so forth.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **SpotPriceDKK** (DKK per MWh): Day ahead spot price in the price area.

- **SpotPriceEUR** (EUR per MWh): Day ahead spot price in the price area.
