# Virginia independent review · December 17, 2026

## Geography and primary sources

I issued a [public attribute-only distinct query](https://vginmaps.vdem.virginia.gov/arcgis/rest/services/VA_Base_Layers/VA_Parcels/FeatureServer/0/query?where=1%3D1&outFields=FIPS%2CLOCALITY&returnGeometry=false&returnDistinctValues=true&f=json) for locality names and codes. Of 136 distinct pairs, 132 had five-digit codes matching the supplied Census county-equivalent list of 133. The four additional identifiers represented Bedford, Culpeper, Farmville and Colonial Beach towns. Keep them separate from county equivalents. A [count-only check for 51157](https://vginmaps.vdem.virginia.gov/arcgis/rest/services/VA_Base_Layers/VA_Parcels/FeatureServer/0/query?where=FIPS%3D%2751157%27&returnCountOnly=true&f=json) returned zero for Rappahannock County. This is a service gap. No conclusion about local GIS availability follows from the count.

[VGIN source metadata](https://www.arcgis.com/sharing/rest/content/items/29627d7c051a47dc8ce71b4484531ab3/info/metadata/metadata.xml?format=default&output=html) describes a quarterly aggregate with twice-yearly local submissions encouraged. Source dates vary. Tax boundaries are not edge matched and cannot establish title. The [layer metadata](https://vginmaps.vdem.virginia.gov/arcgis/rest/services/VA_Base_Layers/VA_Parcels/FeatureServer/0?f=json) confirmed Query, 2,000 records, pagination and WKID 3857. FIPS and local parcel identifiers are available with LASTUPDATE. VGIN_QPID is a processing identifier. Obtain ownership from the assessor separately.

The [VGIN geodatabase item](https://www.arcgis.com/sharing/rest/content/items/29627d7c051a47dc8ce71b4484531ab3?f=json) identifies CC0 and a 991,292,611-byte file. This supports internal commercial use, storage, employee use, client work and redistribution of this release within the rights waived. Preserve attribution for traceability. It does not establish rate limits or authorization for unlimited service replication. [VDOT's catalog reference](https://www.arcgis.com/sharing/rest/content/items/52bbb5cd6d494817af989f33290db899?f=json) includes department-specific use language. Prefer the original owner's licensed file and retain source-specific caveats.

## Local and vendor checks

[Fairfax County GIS](https://www.fairfaxcounty.gov/maps/gis-faq) distinguishes county imagery displays from state downloads. Its [county disclaimer](https://www.fairfaxcounty.gov/maps/disclaimer) allows internal or personal reproduction. Do not extend that automatically to external deliverables. Keep Fairfax County distinct from Fairfax city.

[ReportAll](https://reportallusa.com/store/virginia) advertises USD 5,000 for 131 geographies with six months of access and updates. I summed 134 displayed counts to 4,380,740. Removing contact-sales rows for Bath County (6,521), Fairfax County (369,686) and Rappahannock County (6,046) reconciles exactly to the advertised 3,998,487 parcels. Confirm these exclusions before ordering. Individual prices total USD 27,150 for the 131 priced listings. One is the legacy Bedford city listing of 5,007 parcels at USD 250. [The Bedford charter](https://law.lis.virginia.gov/charters/bedford/) records the 2013 transition to town status. Verify overlap with Bedford County before counting or pricing current coverage.

[Regrid's Rappahannock listing](https://app.regrid.com/store/us/va/rappahannock) reports 6,465 parcels refreshed October 10, 2024. Its October 2026 address date does not date the parcel geometry. Only the limited sample is an identified free file. Verify terms under the [Regrid checkout agreement](https://app.regrid.com/orders/cart) and [ReportAll terms](https://reportallusa.com/terms-of-service) separately. The latter prohibit automated access, credential sharing and redistribution. Neither aggregate can resolve title or current parcel changes.

## Candidate checks

I reviewed the submitted state and local findings against this sample. [Virginia Beach parcel layer 12](https://geo.vbgov.com/mapservices/rest/services/Basemaps/Property_Information/MapServer/12?f=json) confirms the local row's 2,000-record cap, pagination and WKID 3857. The later independent VGIN count and distinct queries above supplement the original metadata-only assessment. They did not return parcel geometry or owner records.

## Catalog coverage

Prefer owner-published VGIN files with the separate local schema tables. Confirm coverage and matching vintages before joining. The judicial directory yields 123 locality name matches. For ten more cities the catalog gives circuit numbers only. Verify the clerk handling each recording. Of 88 methods, 26 have unknown access.
