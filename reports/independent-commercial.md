# Independent commercial and source review

Reviewed 2026-12-17 against the intermediate catalog with a read-only connection. Used public documentation and vendor listings, without accounts, purchases or payload retrieval.

## Commercial comparison

I extracted the county, price, parcel count, update quarter and attribute count from the [ReportAll store](https://reportallusa.com/store/south-carolina) and matched all 46 combinations to county_vendor_pricing. Counts sum to 2,993,668, consistent with the statewide total. Buying every county separately totals USD 10,350 versus USD 5,000 for the state. Six months of updates are included. Anderson's listed 2025-Q4 vintage illustrates the need to check individual quarters before purchase.

[Regrid's state page](https://app.regrid.com/store/us/sc) reports 46 counties and 3,000,491 parcels. Its 2,736,313 zoning matches leave 264,178 parcels outside that matched count. Neither vendor's totals establish survey accuracy, feature completeness or current ownership. I could not verify a one-time Regrid South Carolina price. The [older bulk sales link](https://app.regrid.com/pages/parcels) redirected to a general product page. Do not substitute indexed annual price ranges for a store purchase.

| Decision | [ReportAll store terms](https://reportallusa.com/terms-of-service) | [Regrid checkout license](https://app.regrid.com/orders/cart) |
|---|---|---|
| Commercial use inside firm | Allowed subject to account terms | Conditional licensee use, no competing products |
| Automated acquisition | Prohibited by Service Terms (h) | Store permission unverified |
| Internal database | Additional copying rights unclear under (k) | Internal tool ingestion allowed during term |
| Employee distribution | No shared credentials, do not issue copies without permission | Internal display supported, employee file copies unverified |
| Client work | No data distribution, derivative report rights unresolved | Customer maps with substantial-copy prevention. Confirm transferable reports separately |
| External redistribution | Prohibited | No transfer, sublicense, resale or third-party data access outside exceptions |
| Attribution | Unverified | Credit LOVELAND Technologies and link regrid.com, including private writings and password-protected pages |

Regrid's written agreement requires credit despite the informal summary's softer wording. Stop use or delete after a year. The purchase includes no ongoing refresh. [Separate API terms](https://regrid.com/terms/api) address authorized staff, API cache destruction and written consent for offline storage or derivatives. Resolve these together in the applicable order before deployment. Store rights cannot establish API permissions. The Allendale sample has no demonstrated production entitlement.

## Local, federal and state checks

* [Anderson's fee sheet](https://www.andersoncountysc.org/wp-content/uploads/2021/02/GIS-Data-Fee-Structure.pdf) supports USD 200 for Type B project reference versus USD 2,000 Type A for parcels. A typical upload fee is USD 15. The cheaper license excludes repackaging. Type C includes some government contractors. Confirm eligibility before budgeting. Neither commercial aggregate replaces recorded instruments.
* [Greenville County](https://www.gcgis.org/ExportableLayers.html) describes a visible-extent ZIP export capped at 5,000 per layer. It does not establish API pagination or rights for scheduled harvests. [SC RFA](https://rfa.sc.gov/resources/mapping/statewide-aerial-imagery) explicitly excludes downloads from its imagery links.
* [NGS](https://www.ngs.noaa.gov/pub/DS_ARCHIVE/ShapeFiles/) lists both uppercase and lowercase South Carolina ZIP filenames at 2.4M on December 13. Treat them as one discovery route pending checksum comparison. This verifies the directory only. [USGS](https://www.usgs.gov/faqs/are-there-any-costs-or-restrictions-usage-data-downloaded-national-map) confirms public domain for National Map downloads and requests credit. It supplies no universal authorization for high-volume automated service access.
