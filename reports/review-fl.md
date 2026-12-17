# Florida independent review · December 17, 2026

## State route and coverage

The [Department of Revenue](https://floridarevenue.com/property/Pages/DataPortal_RequestAssessmentRollGISData.aspx) provides current tax rolls, multiple years of map data and referral to statewide parcel services. Prior rolls require a request so exempt information can be protected. Its use statement for public records is subject to Chapter 119. Do not infer blanket rights to publish personal information, recover suppressed records, automate service downloads or redistribute third-party products.

[The state readme](https://floridarevenue.com/property/dataportal/Documents/PTO%20Data%20Portal/Map%20Data/Parcel%20Shapefiles%20Readme.pdf) distinguishes PIN geometry and PAR geometry joined to the current-year Name, Address, Legal roll. Join PARCELNO to PARCEL_ID as strings within a county and year. Prefer DBF when CSV conversion may lose formatting. The April geometry date and July roll date can differ, along with exclusions for redaction, rights of way, multipart parcels and condominiums. The state expects GIS updates around August. Do not assume every polygon has exactly one owner record.

I inspected the supplied directory metadata for 67 distinct 2026 final NAL files and 69 entries in each of four PIN and PAR directories for 2025 and 2026. The matching Miami-Dade and St. Johns condo files are separate supplements in each directory. Preserve actual names since punctuation, suffixes and capitalization vary. The 2026F PAR directory includes names with 2026Ppar, so verify the joined roll vintage before describing the attributes as final. No ZIP content was reviewed.

## Technical and local checks

[FloridaGIO polygons](https://www.arcgis.com/sharing/rest/content/items/efa909d6b1c841d298b0a649e7f71cf2?f=json) and [centroids](https://www.arcgis.com/sharing/rest/content/items/0307355f1818412fa97fbde39b30f640?f=json) describe August 2026 exports. The 67 property appraisers own and maintain the sources. State aggregation leaves county edges unadjusted. Neither layer can replace a property survey.

[Polygon metadata](https://services9.arcgis.com/Gh9awoU677aKree0/arcgis/rest/services/Florida_Statewide_Cadastral/FeatureServer/0?f=json) and [centroid metadata](https://services9.arcgis.com/Gh9awoU677aKree0/arcgis/rest/services/Florida_Statewide_Parcel_Centroid_Version/FeatureServer/0?f=json) independently returned Query and Extract capabilities, WKID 6439, pagination and 2,000 records per request. Technical access is established for metadata. Prefer published files when possible. No guaranteed throughput or express recurring acquisition permission was found.

I confirmed [Orange County benchmark layer 5](https://ocgis4.ocfl.net/arcgis/rest/services/AGOL_Open_Data/MapServer/5?f=json) has WKID 2236, pagination and a 2,000-record cap. Confirm vertical metadata and recovery separately. [Miami-Dade](https://www.miamidade.gov/global/service.page?Mduid_service=ser1468850841882434) distinguishes general open downloads from fee-based raw orthophotography, countywide MrSID and LAS/DEM requests. The local candidate records correctly separate those methods.

## Vendor alternative

All 67 [ReportAll county listings](https://reportallusa.com/store/florida) sum to 11,415,036 parcels and USD 13,400. The statewide option is USD 4,000 including six months of updates. No county was listed as contact-only. Compare field availability with public PAR files before budgeting. [Service terms](https://reportallusa.com/terms-of-service) permit commercial account use and bar automated access, shared credentials and redistribution. Confirm storage, employee copying, client deliverables and attribution separately.

## Catalog coverage

Prefer DOR parcel packages and released NAL rolls. All 67 counties have directory and 2026 NAL links plus 2025 and 2026 PAR and PIN packages. Each map folder lists 69 files with separate condominium supplements. Dade 23 maps to Miami-Dade. Preserve character identifiers. The public listing supplied sizes and modification dates. Package contents and cross-release alignment remain unchecked. Of 86 methods, 20 have unknown access.
