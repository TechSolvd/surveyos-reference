# Independent regional checks · 2026-12-17

Reviewed the candidate database read-only against public directories, county fee sheets and county GIS metadata. No point clouds or feature sets were transferred. Results concern individual routes.

## Elevation

The 56 county flight rows link to project indexes. A shared index must not be counted as multiple distinct downloads. [NOAA 4982](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/4982/index.html) explicitly groups Anderson, Oconee and Pickens. The [state index](https://www.dnr.sc.gov/GIS/lidar.html) lists Anderson 2006 where [NOAA 4823](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/4823/index.html) names 2007. Keep both labels pending acquisition metadata. Similarly, a single project year cannot establish both portions of Dorchester's 2007/2009 coverage.

The candidate omitted some horizontal realizations. I reopened the indexes below, confirmed vertical heights in NAVD88 metres with GEOID18 and found explicit download-manager guidance. The guidance concerns these public files only. It does not confer redistribution rights.

- [Lee](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/4804/index.html), [Horry 2009](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/3656/index.html), [Allendale](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/4801/index.html) and [Berkeley 2009](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/3654/index.html) specify NAD83(NSRS2007) / UTM zone 17N. Berkeley's directory also identifies urllist_sc2009_scdnr_berkeley_m3654.txt.
- [Williamsburg 2008](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/516/index.html) specifies NAD83(HARN) / UTM zone 17N.
- Research browser access failed for indexes 4822, 5103, 513, 502 and 507. This does not establish withdrawal of data.

## Commercial and technical checks

[Pickens dissemination schedule](https://cms5.revize.com/revize/pickenscountysc/document_center/Departments/Gis/Pickensdatadissemination%281%29.pdf#page=3) supports historical countywide parcel, planimetric and terrain fees of $60, $25 and $100 respectively. The acknowledgement on page nine allows internal reproduction and requires written permission for reproduction for commercial use. Check business-specific uses separately from purchase eligibility. [Chesterfield](https://www.chesterfieldcountysc.com/register-of-deeds) supports $0.25 per self-copy page plus $5 for certification, or a $5 staff-made copy including certification.

[Sumter layer 0](https://gis.sumter-sc.com/server/rest/services/BaseMaps/Sumter_City_County/MapServer/0) advertises pagination, a 2,000-record maximum, WKID 3857 and JSON, GeoJSON and PBF. Keep automated acquisition rights unresolved. Independent attempts to open [Florence addresses](https://arcportal.florenceco.org/arcgis/rest/services/GISViewer/MapServer/0) and [Georgetown parcels](https://gis1.georgetowncountysc.org/portal/rest/services/GCGIS_OpenData/FeatureServer/2) failed in the research browser. Retain those links as discovery leads.
