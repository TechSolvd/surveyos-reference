# Read-only catalog review · 2026-12-17

Reviewed the working SQLite snapshot using Python sqlite3 with URI mode=ro. Findings describe the pre-correction snapshot. This is a sample review, not certification of outstanding county gaps.

* Integrity returned ok, foreign_key_check returned no rows. The availability view covered 46 distinct counties and 14 topic names. Every paid method linked to at least one pricing row through verification history. Missing amounts still require follow-up.
* [SCDOT](https://falcon.scdot.org/falconwebv4/default.aspx?cmd=logon&hiddenLogon=1) confirms both the USD 60 annual plan subscription and USD 2 per monochrome sheet in either size. Prefer the current FAQ for printing over the [older instructions](https://falcon.scdot.org/falconwebv4/documents/SCDOT_Plans_Online_instructions.pdf#page=2). Never add the two fees automatically.
* [Berkeley](https://gis.berkeleycountysc.gov/pages/prices/) explicitly tells buyers to contact GIS for rates. [Dorchester](https://www.dorchestercountysc.gov/government/planning-development/maps-gis/gis-data-layers) documents purchase, a limited use agreement and an order form. The indexed text does not show whether that form has fixed prices. Treat PAID_ON_REQUEST there as provisional pending the form, or use UNKNOWN with a purchase warning. Direct re-open failed during review. The separate parcel MapServer gives no basis for free extraction.
* The initial topic matching counted railroad layers as roads in five counties, road address ranges as addresses in Berkeley and Union, and Aiken's aerial photo grid as imagery. Exclude these matches from operational coverage. Also inspect the distinction between records searches and mapped parcel geometry before assessing gaps.
* The inventory selects a single observation. When store and terms links differ, join verification_history to evidence by source for every method before evaluating pricing. For example, compare the [Regrid store](https://app.regrid.com/store/us/sc) with [checkout terms](https://app.regrid.com/orders/cart). Pricing strings for Anderson combine fees for different uses and delivery charges. Do not sum all numbers in amount_text.

Suggested repeat checks after each rebuild

```sql
PRAGMA integrity_check;
PRAGMA foreign_key_check;
SELECT county,topic,title FROM county_data_availability
WHERE (topic='roads' AND lower(title) LIKE '%railroad%')
   OR (topic='addresses' AND lower(title) LIKE '%address range%')
   OR (topic='imagery' AND lower(title) LIKE '%photo grid%');
SELECT a.id FROM access_methods a WHERE a.access LIKE 'PAID%'
AND NOT EXISTS (SELECT 1 FROM pricing p JOIN verification_history h
ON p.verification=h.id WHERE h.method=a.id);
```
