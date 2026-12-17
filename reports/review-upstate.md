# Upstate sample review, 2026-12-17

I independently opened the [Oconee directory](https://arcserver2.oconeesc.com/arcgis/rest/services/PARCELDATA/MapServer) and [parcel layer](https://arcserver2.oconeesc.com/arcgis/rest/services/PARCELDATA/MapServer/1). Parcels and History Lines correspond to layers 1 and 3. The service lists WKID 2273 and vertical 5703. Layer 1 supports pagination and JSON or GeoJSON with a 1,000-record cap. No feature queries were made. Retain UNKNOWN for automated extraction because metadata establishes capabilities alone. Layer 3 pagination remains untested.

The [Anderson schedule](https://www.andersoncountysc.org/wp-content/uploads/2021/02/GIS-Data-Fee-Structure.pdf) confirms the parcel and road amounts entered for Types A and B. Type B covers incidental or project use with limits on repackaging and sale. The lower fee cannot safely be budgeted for distribution in a client-facing GIS product. Treat the published figures as historical licensing charges pending confirmation of the applicable tier and update terms.

These checks support the sampled classifications. They do not establish current pricing or rights across other counties.
