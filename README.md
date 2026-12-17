# SurveyOS reference research

Independent, offline research for small survey practices. Start with the [verification report](reports/verification.md) and [research rules](research/methodology.md). The federal and South Carolina baseline remains available alongside each subsequent state review. This repository contains no downloaded geospatial holdings or production acquisition code.

The [SQLite catalog](catalog/reference-catalog.sqlite3) is the working record. Use [county availability](exports/county-availability.csv) for local leads, [regional options](exports/regional-options.csv) for broader candidates and [parcel comparisons](exports/parcel-access.csv) for cost and access. Blank values represent unanswered questions. Read the entire price basis and underlying observation before using any amount.

## Offline maintenance

Use Python 3.12 or later with standard SQLite support. From this directory run

```sh
python3 scripts/catalog.py check
python3 -m unittest discover -s tests -v
python3 scripts/catalog.py rebuild --output /tmp/surveyos-rebuilt.sqlite3
python3 scripts/catalog.py export
```

Rebuild refuses to overwrite a file. It applies ordered migrations and the data-only [SQL snapshot](exports/catalog.sql) with deferred constraints inside a transaction. The checker compares schema, ordered SQL and all CSV bytes on the original and a new database. SQLite page layouts may vary. The exporter only reads SQLite. Keep one writer, enable foreign keys on every connection and append verification observations with higher IDs. Preserve old evidence and price observations when adding new ones. For schema changes add a numbered migration, migrate the working catalog in a transaction, update the schema test and re-export. Run offline tests before committing the database and generated files together.

Example queries using the SQLite shell

```sql
.open catalog/reference-catalog.sqlite3
PRAGMA foreign_keys=ON;
SELECT owner,title,access,amount_text,basis FROM parcel_comparison
WHERE county='Greenville';
SELECT topic,question FROM dataset_coverage_gaps WHERE area='Kershaw';
SELECT method,title,endpoint,terms FROM automated_loader_candidates;
SELECT h.* FROM source_history h JOIN inventory i USING(method)
WHERE i.owner='ReportAll';
SELECT county,year,quality,dem_ft,contour_ft FROM flights WHERE county='Aiken';
```

## Verification pass

The first-round inventory in reports/first-round.md is a dated intermediate snapshot. The current report is [verification.md](reports/verification.md). Start with [the rights matrix](exports/rights.csv), [retrieval decisions](exports/acquisition-decisions.csv), [original access questions](exports/access-followup.csv), [local research log](exports/topic-followup.csv) and [county flight links](exports/lidar-access.csv). Join using method IDs. Methods 1–495 retain their identities. A new delivery channel can refer to an existing dataset.

Migration 002 extends the original database. The committed data snapshot includes the intake ledgers taken before integration. Do not apply the current data export over a populated catalog. The rebuild command restores to a new file for comparison. tests/baseline.json fingerprints the accepted data rows and identifiers, independently of the file page layout. The current rights view uses the last policy assignment and rights_history preserves earlier assignments. The [methodology](research/methodology.md) describes review limits.

## State extensions

Use [state inventory](exports/state-inventory.csv) with [locality checklist](exports/local-checklist.csv) and [distribution routes](exports/jurisdiction-routes.csv). State-prefixed jurisdiction IDs and Census GEOIDs avoid county name collisions. Legacy county and regional views remain South Carolina reports. National sources remain under US. Route metadata is evidence about a listing, without a representation that each underlying file is current or licensed for replication. Do not use a failed legacy endpoint when an official alternative exists.

[North Carolina review](reports/review-nc.md) covers the state inventory and sampling limits.

## Publication

Federal and South Carolina work merged in [PR 11](https://github.com/TechSolvd/surveyos-reference/pull/11). The initial bootstrap helpers and publication report are historical. Use signed topic branches and issue-closing PRs for later work. The private organization plan refused native rulesets and branch protection. Verify signatures, Actions results, base revision and resulting tree before integration.

[Tennessee research and review](reports/review-tn.md)

[Georgia research and review](reports/review-ga.md)

[Florida research and review](reports/review-fl.md)

## Acquisition priorities after the six-state inventory

Reuse federal control, elevation and flood sources. For parcel research start with NC OneMap packages, Florida DOR files and Virginia VGIN downloads. Compare local vintages before joining assessment attributes. Use manual county requests for Tennessee and clerk or assessor lookups for Georgia. Review the South Carolina report for regional choices. Check the applicable license, service rules and original records before client work. Treat tax maps as context only.

The five extensions cover 554 county equivalents at inventory depth. Their 14-topic checklists have 6,093 open and 1,663 partial entries. Open means no matched local lead in this inventory. State and federal alternatives may still apply. Partial includes directory and file listings. Local pricing, permitted uses, availability and record currency need separate confirmation. The original South Carolina scope remains in its own county views.

[Virginia research and review](reports/review-va.md)
