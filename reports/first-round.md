# Federal and South Carolina reference research
**Evidence reviewed December 17, 2026 · Initial inventory delivered · Full verification remains open**

A small firm can begin with local records research, public control files, project-specific elevation data and official map viewers. Buying statewide parcel coverage immediately would leave the firm with an unresolved client-delivery license and much of the local records work still to do. A Greenville project is a practical pilot for testing the economics of a limited export.

## What the catalog covers

The snapshot has 470 logical products, 495 access methods, 205 evidence URLs and 504 observation rows. It covers 54 federal methods, 41 state or statewide methods, 378 county methods and 22 municipal methods across eight municipalities. There are 19 technical automation candidates. No production integration was attempted.

| [State region](https://sc.gov/government/getting-know-your-government/local-government) | Counties | Local methods | Local topics with no matched method |
|---|---:|---:|---:|
| Upstate | 11 | 158 | 68 of 154 |
| Midlands | 12 | 98 | 96 of 168 |
| Pee Dee | 12 | 44 | 122 of 168 |
| Lowcountry | 11 | 78 | 102 of 154 |

All counties have parcel research paths. All 23 priority counties have a deed and plat lead, including custodian referrals. A lead can be a vendor, index or office. Check [county evidence](../exports/county-availability.csv) for the distinction. Each county has a flight record in the [56-project extract](../exports/lidar-projects.csv). State and federal substitutes are listed separately so they cannot inflate the local counts. [SC research notes](../research/south-carolina/README.md) explain the geographic convention.

## Recommended acquisition order

1. **P0, site and title research.** Begin with the local parcel identifier, assessor record, recorded deed, plat and referenced instruments. [Greenville](https://www.gcgis.org/ExportableLayers.html) offers project-scale exports of parcels with ownership, addresses, subdivisions, geodetic monuments and other visible layers, limited to 5,000 features per layer. Use the normal export tool. Do not tile around the cap. [Colleton](https://colletoncounty.org/faq/does-office-provide-data-exports) documents request-based exports. Verify commercial use and client delivery before incorporating files into firm products.
2. **P0, control and terrain.** Start with the [SC NGS archive](https://www.ngs.noaa.gov/pub/DS_ARCHIVE/ShapeFiles/), then confirm selected marks against their current datasheets. Pair CORS observations with equipment logs. Compare [SCDNR project years](https://www.dnr.sc.gov/GIS/lidar.html) and USGS work units before obtaining LAS or a DEM. A five-foot contour interval cannot establish stakeout accuracy.
3. **P0, constraints.** Resolve effective FEMA products and map changes before relying on a flood overlay. Use wetland, soil and habitat layers for preliminary review. Check recorded rights of way, easements, road plans and utility owner records separately. A mapped centerline establishes no property interest. See [federal workflow](../research/federal/README.md).
4. **P1, imagery and jurisdiction.** Use the [2020 and 2023 RFA services](https://rfa.sc.gov/resources/mapping/statewide-aerial-imagery) for display. Select properly licensed historic or local files where archival use matters. A city map may cover only part of a county. Confirm current municipal limits and zoning, especially in annexed areas. Treat commercial zoning matches as screening.
5. **P2 and P3, optional research.** Reserve archive imagery, custom regional maps and specialized corridor research for projects with a concrete need. Retain original source dates, feature identifiers, CRS and restrictions with every future acquisition.

## Cost decisions in USD

| Need | Evidence and decision |
|---|---|
| Greenville deployment | [County pricing](https://www.gcgis.org/AccessDistribution.html) lists $500 for the shared countywide vector package and $500 separately for 2026 half-foot aerials. Earlier listed flights cost $250 each. Avoid counting a bundle for every component. |
| Upstate comparison | [Anderson](https://www.andersoncountysc.org/wp-content/uploads/2021/02/GIS-Data-Fee-Structure.pdf) lists $200 for Type B parcels and $2,000 for A. Repackaging changes the license question. [Spartanburg](https://www.spartanburgcounty.org/DocumentCenter/View/13245/GISDIGITALDATAINFORMATION_201912051151#page=1) historically listed $107 for the shared CD and $53.50 quarterly for three layers. Reconfirm both schedules. |
| Midlands comparison | [Lexington](https://www.lex-co.sc.gov/sites/lexco/files/Documents/Lexington%20County/Departments/Planning%20GIS/Data%20Price%20List.pdf#page=2) historically listed $600 for parcels and $300 for address points. [Aiken](https://www.aikencountysc.gov/DocumentCenter/View/2186/GIS-Map-and-Data-Price-Schedule#page=2) lists $110 per parcel tile or $1,500 for countywide geometry with parcel numbers only. Check required fields first. |
| Road research | [SCDOT](https://falcon.scdot.org/falconwebv4/default.aspx?cmd=logon&hiddenLogon=1) lists $60 annually for online plans and $2 for a monochrome sheet by request. These are different services. Bridge release is restricted. |
| Field corrections | [SC RTN agreement](https://rfa.sc.gov/media/9059) lists $600 per annual subscription. Validate the renewal rate. Fund this separately from reference ingestion. |
| Multi-county coverage | [ReportAll](https://reportallusa.com/store/south-carolina) lists $200 or $250 per county. The 23 priority counties total $5,200 and all 46 total $10,350 against $5,000 statewide, including six months of updates. A few counties are cheaper individually. Its [terms](https://reportallusa.com/terms-of-service) prohibit redistribution. [Regrid](https://app.regrid.com/store/us/sc) lists all 46, with 3,000,491 parcels compared with ReportAll's 2,993,668. The counts cannot establish accuracy. [Regrid terms](https://app.regrid.com/orders/cart) specify a one-time export, one-year use, credit and third-party limits. Price remains unresolved. |

[Price records](../exports/pricing.csv) include 161 observations and geographic options, including shared bundles. Check [county vintages](../exports/vendor-coverage.csv) and [provisional fees](review-catalog.md) before budgeting. Do not total the price column across methods.

## Remaining work and review

Of 644 local topic checks, 256 have at least one lead and 388 remain open. The priority regions still have 164 unmatched local topics, including 23 county-specific lidar routes and 22 county-specific control routes. Broader alternatives exist. Municipal sampling is incomplete. No later state was started.

Across all methods, 160 have unknown access, 438 have unresolved license text and 333 lack a separate endpoint. These groups overlap. A service URL can also denote a directory or template. The catalog does not certify live operation, access to a particular record, complete coverage or client delivery rights. Prioritize permission and price checks for frequently used counties, Union's ambiguous fee mapping, Dorchester's order form, local zoning and parcel exports. Obtain authorization before any provider contact.

Independent reviews covered [federal feasibility](review-federal.md), [state terms](review-state.md), [Upstate endpoints](review-upstate.md), [Midlands prices](review-midlands.md), [additional fees](review-prices.md) and [catalog quality](review-catalog.md). The integrated snapshot excludes railroads from roads, street ranges from address points and imagery grids from photography. Pricing and license URL pairs are preserved. The offline checks cover integrity, foreign keys, migration replay, coverage, source links, reviewed regressions and export reproduction. They do not close outstanding research gaps.

Remote repository provisioning, hosted CI, milestones, issues and pull request delivery remain blocked. The [local workflow](../README.md) describes the prepared branch and publication plan.
