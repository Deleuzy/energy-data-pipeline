# Auction of Capacities, PTR DK1-Germany (Discontinued, please read description) (CapacityauctionDK1)

Source: https://www.energidataservice.dk/tso-electricity/CapacityauctionDK1

Resolution: 1 hour (PT1H). Data from: 1999-07-01T00:00:00. Update frequency: N/A.

## Description

The dataset is no longer updated. For data after December 2021, please find data here [Auction of Capacities, PTR Germany](https://www.energidataservice.dk/tso-electricity/CapacityAuction). 

Physical Transmission Rights (PTR) is explicit auction of transfer capacity on a connection between two price areas.

## Comment

Please note that the dataset (CapacityAuction) is no longer updated from september, 2022. Data can be accessed at [JAO](https://www.jao.eu/auctions#/).

## Columns

- **HourUTC**: A date and time (interval), shown in _UTC time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day interval  00:00 - 00:59 and 01:00 covers the second hour (interval) of the day and so forth. Please note: The naming is based on the length of the interval of the finest grain of the resolution.

- **HourDK**: A date and time (interval), shown in _Danish time zone_, where the values are valid. 00:00 o’clock is the first hour of a given day, interval 00:00 - 00:59, and 01:00 covers the second hour period (interval) of the day and so forth.

- **MonthlyAuctionConRentDKK** (DKK per MWh/h): Total amount of congestion rent at the interconnection to Germany based on the monthly auction of the transmission capacity in DKK per hour

- **MonthlyAuctionConRentEUR** (EUR per MWh/h): Total amount of congestion rent at the interconnection to Germany based on the monthly auction of the transmission capacity in EUR per hour

- **YearlyAuctionConRentDKK** (DKK per MWh/h): Total amount of congestion rent at the interconnection to Germany based on the monthly auction of the transmission capacity

- **YearlyAuctionConRentEUR** (EUR per MWh/h): Total amount of congestion rent at the interconnection to Germany based on the monthly auction of the transmission capacity

- **SoldExportCapacity** (MWh per hour): Capacity sold from Eastern Denmark to Germany in MWh per hour - sum of annual and monthly reservation. Generally, within the month the amount will be fixed unless periods of constraints occur.

- **SoldImportCapacity** (MWh per hour): Capacity sold from Germany to Eastern Denmark in MWh per hour - sum of annual and monthly reservation. Generally, within the month the amount will be fixed unless periods of constraints occur.

- **UtilizedExportCapacity** (MWh per hour): Utilized capacity from Denmark to Germany in MWh per hour - sum of annual and monthly reservations.

- **UtilizedImportCapacity** (MWh per hour): Utilized capacity from Germany to Denmark in MWh per hour - sum of annual and monthly reservations.
