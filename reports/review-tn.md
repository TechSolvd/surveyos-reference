# Tennessee independent access review · December 17, 2026

## State route

[Tennessee Geographic Services](https://www.comptroller.tn.gov/office-functions/pa/gisredistricting/parcel-data-stewardship.html) maintains or supports parcel mapping with local assessors. The [state CAMA explanation](https://comptroller.tn.gov/news/2022/12/15/comptroller-s-office-launches-redesigned-property-assessment-data-webpage.html) and the [current download instructions](https://comptroller.tn.gov/office-functions/pa/gisredistricting/redistricting-and-land-use-maps/parcel-data.html) agree on 86 counties in the state system. Route Chester, Davidson, Hamilton, Hickman, Knox, Montgomery, Rutherford, Shelby and Williamson directly to their custodians.

* For covered counties, budget staff time for manual single-county requests. The Comptroller describes typical Monday refreshes, holiday exceptions and changing links. No recurring extracts, automated requests, historical archive service or statewide download. No form submitted.
* Join Assessment_Data_##.dbf to the supplied geometry using GISLINK. Check the included dictionary and test key cardinality before assuming one row per polygon. Preserve a dated local snapshot when historical comparison matters.
* The provider permits organizations to use, store and maintain shapefiles and assessment data, including for commercial applications and historical reference. Internal application use and storage are supported. Keep employee file distribution, raw redistribution and embedded source copies in client work under review. No mandatory credit was found. The suggested accuracy notice should accompany displays. Tax shapes cannot establish property boundaries. These permissions do not automatically govern local exceptions.

## Local checks

[Hamilton's dated fee sheet](https://gis.hamiltontn.gov/downloads/pricelist.pdf) lists USD 2,500 for county parcel shapefiles with assessor data. USD 50 covers yearly PDF maps. The generic USD 50 county shapefile excludes roads and parcels. The street layer costs USD 100 and the update line lists USD 50 with a maximum of three updates in a year. Confirm billing and current rates with [Hamilton GIS](https://gis.hamiltontn.gov/index.html) before ordering. The April 2023 sheet lists county six-inch MrSID imagery at USD 250, individual three-inch TIFFs at USD 70, and 2022 contour sheets at USD 20 or 40 by scale.

[OpenGov parcel layer 9](https://gis.hamiltontn.gov/server/rest/services/OpenGov_HamiltonTN/MapServer/9?f=json) returned public metadata showing GISLINK, owner fields, WKID 6576, pagination, maximum 2,000 records and JSON, GeoJSON and PBF. This confirms technical capability only. The county describes an integration service. No feature extraction or pricing bypass is warranted.

[Metro Nashville Planning](https://www.nashville.gov/departments/planning/mapping-and-gis) identifies the local cadastral maintenance office. [Rutherford GIS](https://rutherfordcountytn.gov/gis) explicitly separates parcel and CAMA questions from general GIS inquiries. [Knox KGIS](https://www.kgis.org/portal/Products/DigitalData/PurchaseInformation.aspx?portalid=0) indexed purchasing guidance requires a signed license. Its published project service rates cannot be taken as parcel pricing. The KGIS page could not be reopened in the review browser.

## Commercial comparison

[ReportAll Tennessee](https://reportallusa.com/store/tennessee) lists USD 7,000 statewide with six months of access and updates. The offer identifies 93 counties and 3,551,476 parcels. I summed 95 displayed county counts to 3,581,034. Removing the two contact-sales rows, Chester (10,261) and Hickman (19,297), reproduces the advertised count exactly. Treat their inclusion as unconfirmed and obtain separate terms before budgeting. The 93 individually priced offers total USD 23,300. Confirm field completeness and vintage even when totals reconcile.

[Vendor terms](https://reportallusa.com/terms-of-service) permit account-based commercial use and prohibit automated access, credential sharing and redistribution. Confirm database copies, employee file delivery, client products and attribution separately. Use the state channel first where coverage and terms suffice.

## Integration checks

I compared the 32 state and 47 local candidate rows against the observations above. All nine exceptions have local assessment referrals. The two state products correctly separate user-initiated access from the ban on automated acquisition. Hamilton's property file and annual tax map rates agree with the dated fee sheet. Confirm the ambiguous scale for the USD 25 property bundle before ordering. Keep the Rutherford public hub separate from assessment delivery. The Knox rates remain provisional pending a current signed schedule.

## Catalog coverage

All 95 counties have register and county directory leads. Prioritize manual parcel and GISLINK assessment retrieval for the 86 covered counties. Check local terms for the nine exclusions. The 82 methods include 19 unresolved access classifications. Directory entries do not establish digital record availability.
