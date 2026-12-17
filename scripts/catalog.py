"""Offline catalog maintenance. Run from any directory."""
from pathlib import Path
import argparse
import csv
import io
import sqlite3
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / 'catalog/reference-catalog.sqlite3'
OUT = ROOT / 'exports'
VIEWS = {
    'access-followup': 'access_followup',
    'topic-followup': 'topic_followup',
    'rights': 'rights_matrix',
    'technical-checks': 'technical_checks',
    'acquisition-decisions': 'acquisition_decisions',
    'scoped-retrieval': 'scoped_retrieval',
    'lidar-access': 'lidar_access',
    'method-changes': 'method_changes',
    'jurisdiction-routes': 'jurisdiction_routes',
    'local-checklist': 'local_checklist',
    'state-inventory': 'state_inventory',
    'datasets': 'inventory',
    'county-availability': 'field_inventory',
    'parcel-access': 'parcel_comparison',
    'pricing': 'cost_detail',
    'loader-candidates': 'automated_loader_candidates',
    'coverage-gaps': 'dataset_coverage_gaps',
    'vendor-coverage': 'county_vendor_pricing',
    'evidence': 'source_history',
    'alternatives': 'third_party_alternatives',
    'lidar-projects': 'flights',
    'regional-options': 'county_reference_routes',
}


def connect(path, readonly=True):
    db = sqlite3.connect(path.resolve().as_uri() + ('?mode=ro' if readonly else ''), uri=True)
    db.execute('PRAGMA foreign_keys=ON')
    return db


def schema(db):
    for migration in sorted((ROOT / 'migrations').glob('*.sql')):
        db.executescript(migration.read_text(encoding='utf8'))


def sql_data(db):
    yield 'BEGIN;'
    yield 'PRAGMA defer_foreign_keys=ON;'
    for table, in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"):
        cols = [f'quote("{row[1]}")' for row in db.execute(f'PRAGMA table_info("{table}")')]
        for row in db.execute(f'SELECT {",".join(cols)} FROM "{table}" ORDER BY rowid'):
            yield f'INSERT INTO "{table}" VALUES({",".join(row)});'
    yield 'COMMIT;'


def artifacts(db):
    yield 'catalog.sql', ('\n'.join(sql_data(db))+'\n').encode()
    for name, view in VIEWS.items():
        cur = db.execute(f'SELECT * FROM "{view}"')
        stream = io.StringIO(newline='')
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(col[0] for col in cur.description)
        writer.writerows(sorted(cur, key=lambda r: tuple('' if v is None else str(v) for v in r)))
        yield name+'.csv', stream.getvalue().encode()


def rebuild(path):
    if path.exists():
        raise FileExistsError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    db = connect(path, False)
    try:
        schema(db)
        db.executescript((OUT/'catalog.sql').read_text(encoding='utf8'))
        validate(db)
    finally:
        db.close()


def validate(db):
    def require(condition, message):
        if not condition:
            raise ValueError(message)
    def rows(sql):
        return db.execute(sql).fetchall()
    require(rows('pragma integrity_check') == [('ok',)], 'integrity')
    require(rows('pragma foreign_keys') == [(1,)] and not rows('pragma foreign_key_check'), 'references')
    require(rows('pragma user_version') == [(3,)], 'migration version')
    require(rows('select count(*) from inventory') == rows('select count(*) from access_methods'), 'incomplete joins')
    require(not rows('select id from datasets except select dataset from inventory'), 'unrepresented dataset')
    require(not rows("select * from inventory where trim(title)='' or trim(owner)='' or trim(terms)='' or date(checked) is null or url not like 'http%://%'"), 'metadata')
    require(not rows('select dataset,provider,access,endpoint from access_methods group by 1,2,3,4 having count(*)>1'), 'duplicate method')
    require(not rows('select method from paid_datasets except select method from verification_history join pricing on verification=verification_history.id'), 'pricing')
    require(not rows('select dataset from alternative_reviews except select original from alternatives'), 'alternatives')
    require(not rows("select * from automated_loader_candidates where endpoint='' or access in ('UNKNOWN','VIEW_ONLY','RESTRICTED')"), 'automation')
    require(rows('select count(*) from rights_matrix') == rows('select count(*) from access_methods'), 'permission coverage')
    require(not rows('select policy from permissions group by policy having count(*)<>7'), 'permission dimensions')
    require(not rows("select method from scoped_retrieval where automation not in ('PERMITTED','CONDITIONAL') or endpoint=''"), 'retrieval authorization')
    require(rows('select count(distinct method) from access_followup') == [(160,)], 'baseline access')
    require(not rows('select * from access_followup where finding is null'), 'missing method research')
    require(not rows('select * from topic_followup where finding is null'), 'missing topic research')
    require(rows('select count(*) from lidar_access') == rows('select count(*) from flights'), 'flight links')
    require(not rows('select state from state_rounds s where expected_localities<>(select count(*) from localities l where l.state=s.state)'), 'locality roster')
    require(not rows('select area from localities except select area from research_status group by area having count(*)=14'), 'local topic matrix')
    require(not rows("select r.id from local_routes r join localities l using(area) join dataset_coverage c on c.dataset=(select dataset from access_methods where id=r.method) where c.area not in (l.area,l.state,'US')"), 'cross-state route')
    require(rows('select count(*) from region_jurisdictions') == [(46,)], 'county count')
    require(rows('select count(*) from research_status where area in (select county from region_jurisdictions)') == [(644,)], 'county checklist')
    require(not rows('select county from region_jurisdictions except select county from flights'), 'flight index')
    require(not rows('select county from region_jurisdictions except select area from inventory'), 'county evidence')
    require(not rows("select county from region_jurisdictions where region in ('Midlands','Upstate') except select county from county_data_availability where topic='deeds' and method is not null"), 'recorder path')
    require(rows("select count(distinct category) from inventory where area='US'")==[(9,)], 'federal themes')


def check():
    original = connect(DB)
    validate(original)
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)/DB.name
        rebuild(work)
        replica = connect(work)
        query = "select type,name,sql from sqlite_master order by type,name"
        if original.execute(query).fetchall() != replica.execute(query).fetchall():
            raise ValueError('schema drift')
        for db in (original, replica):
            for name, data in artifacts(db):
                if (OUT/name).read_bytes() != data:
                    raise ValueError('export mismatch '+name)
            db.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['check','export','rebuild'])
    parser.add_argument('--output', type=Path, default=Path('rebuilt.sqlite3'))
    args = parser.parse_args()
    if args.command == 'check':
        check()
    elif args.command == 'rebuild':
        rebuild(args.output)
    else:
        catalog = connect(DB)
        validate(catalog)
        for file, data in artifacts(catalog):
            (OUT/file).write_bytes(data)
    print(args.command, 'OK')
