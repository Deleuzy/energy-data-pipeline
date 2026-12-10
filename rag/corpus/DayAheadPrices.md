# Day-Ahead Prices (DayAheadPrices)

Source: https://www.energidataservice.dk/tso-electricity/DayAheadPrices

Resolution: 15 minutes (PT15M). Data from: 2025-10-01T00:00:00. Update frequency: P1D.

## Description

Day-Ahead Prices for Denmark and Neighboring Countries.

This dataset provides day-ahead electricity prices for Denmark (DK1 and DK2) and neighboring countries in the Nord Pool market, including Norway, Sweden, Finland, and Germany. In the day-ahead market, participants buy and sell electricity for delivery the following day within their respective bidding zones.

## Comment

The day-ahead prices reflect the balance between supply and demand and serve as a key indicator of market dynamics across the Nordic and European power systems.

The Day-Ahead Price (DKK) is calculated based on the Day-Ahead Price (EUR) and the Euro exchange rate from Danmarks Nationalbank. It may therefore deviate from Danish Day-Ahead prices seen elsewhere.

For data before 2025-10-01 see [Elspot Prices](https://www.energidataservice.dk/tso-electricity/Elspotprices) (hourly resolution).

---
**API Request Frequency** \
To get the Day-Ahead Prices for tomorrow, calling the API with a dynamic timestamp such as [start=StartOfDay&startOffset=P1D](https://api.energidataservice.dk/dataset/DayAheadPrices?start=StartOfDay&startOffset=P1D) is a good approach. Making a request every five minutes or so between 13:00 and 14:00 CET is sufficient to ensure getting the latest data.

## Columns

- **TimeUTC**: A date and time shown in _UTC time zone_. It is the "from" timestamp for the period in which the values are valid. The dataset resolution sets the length of the interval.

- **TimeDK**: A date and time shown in _DK time zone_. It is the "from" timestamp for the period in which the values are valid. The dataset resolution sets the length of the interval.

- **PriceArea**: Same as bidding zone. Denmark is divided in two price areas (bidding zones) divided by the Great Belt. DK1 is west of the Great Belt and DK2 is east of the Great Belt.

- **DayAheadPriceEUR** (EUR per MWh): Day-Ahead price for the price area in EUR.

- **DayAheadPriceDKK** (DKK per MWh): Day-Ahead price for the price area in DKK.

The Day-Ahead Price (DKK) is calculated based on the Day-Ahead Price (EUR) and the Euro exchange rate from Danmarks Nationalbank. It may therefore deviate from Danish Day-Ahead prices seen elsewhere.
