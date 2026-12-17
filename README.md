# SurveyOS reference research

Independent, offline research for small survey practices. Start with the [verification report](reports/verification.md) and [research rules](research/methodology.md). Scope ends at federal sources and South Carolina. This repository contains no downloaded geospatial holdings or production acquisition code.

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

## Publication

The accepted bundle contains the original research signatures. Keep it separately. The staged follow-up and [host instructions](reports/publication.md) prepare a newly signed history on the authorized host. No temporary signing key is needed. The public research key retained as provenance cannot sign the publication.
