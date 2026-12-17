# SurveyOS reference research

Independent, offline research for small survey practices. Start with the [round-one report](reports/first-round.md) and [research rules](research/methodology.md). Scope ends at federal sources and South Carolina. This repository contains no downloaded geospatial holdings or production acquisition code.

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

## Publication status

This is a local branch prepared for a consolidated research pull request. GitHub was unreachable from the shell. The GitHub connector returned 404 for the target and provides no repository creation operation. No GitHub state is confirmed. Python scripts/github.py in preview mode prints ten milestones with one issue per milestone. Its explicit `--apply --create` mode requests a new private repository, and `--apply` alone checks an existing private target before creating missing issues and milestones. No helper pushes branches. Publish bootstrap main first, verify main as default, then publish the research branch. Reference actual issue numbers with closing keywords for delivered scope only. Future states remain deferred.

Local commits use a separate short-lived research SSH key because the configured 1Password signing agent was unavailable. The public key is in .github/research-signers. This documents continuity within this workspace and carries no GitHub account identity. Verify locally with

```sh
git -c gpg.ssh.program=/usr/bin/ssh-keygen -c gpg.ssh.allowedSignersFile="$PWD/.github/research-signers" verify-commit HEAD
```
