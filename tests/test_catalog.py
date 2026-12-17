import sqlite3
import unittest
from scripts import catalog


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.db = catalog.connect(catalog.DB)
        self.addCleanup(self.db.close)

    def query(self, sql):
        return self.db.execute(sql).fetchall()

    def test_round_trip(self):
        catalog.check()

    def test_controls(self):
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        catalog.schema(db)
        db.execute("insert into organizations values('agency')")
        for stmt in [
            "insert into datasets values(1,'agency','test','P9')",
            "insert into datasets values(1,'missing','test','P0')",
            "insert into evidence values(1,'bad','2026-12-17')",
        ]:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(stmt)

    def test_regional_inventory(self):
        self.assertEqual(self.query('select region,count(*) from region_jurisdictions group by 1 order by 1'),
                         [('Lowcountry',11),('Midlands',12),('Pee Dee',12),('Upstate',11)])
        self.assertFalse(self.query('select area from research_status group by area having count(*)<>14'))
        self.assertFalse(self.query("""select county from region_jurisdictions
          except select county from county_parcel_acquisition_options where area=county"""))
        for topic in ('parcels','deeds','plats'):
            self.assertEqual(self.db.execute("""select count(distinct county) from county_data_availability
                where region in ('Upstate','Midlands') and topic=? and method is not null""",(topic,)).fetchone()[0],23)
        self.assertEqual(self.query('select count(distinct county) from county_vendor_pricing'),[(46,)])

    def test_review_findings(self):
        self.assertFalse(self.query("""select * from county_data_availability where
            (topic='roads' and title like '%railroad%') or
            (topic='addresses' and title like '%ranges%') or
            (topic='imagery' and title like '%grid%')"""))
        self.assertEqual(self.query("select access,feasibility from inventory where title='SC_2023_RGB' order by access"),
                         [('UNAVAILABLE','NOT_PERMITTED'),('VIEW_ONLY','DISPLAY_ONLY')])
        self.assertFalse(self.query("""select dataset from inventory where area in
            (select county from region_jurisdictions) and (access glob 'PAID_*' or access in ('UNAVAILABLE','RESTRICTED'))
            except select original from alternatives"""))
        self.assertEqual(self.query("select page_limit,pagination,access from inventory where area='Oconee' and title='Parcels'"),[(1000,'yes','UNKNOWN')])
        self.assertEqual(self.query("select count(*) from evidence where accessed is null"),[(0,)])
        for name, in self.query("select name from sqlite_master where type='view'"):
            self.db.execute(f'select * from "{name}" limit 1')

    def test_review_documents(self):
        for report in ('review-state','review-federal','review-midlands','review-upstate','review-catalog','first-round'):
            self.assertTrue((catalog.ROOT/'reports'/(report+'.md')).is_file())

    def test_followup(self):
        self.assertEqual(self.query("""select region,count(*) from
            (select distinct area,topic,region from topic_followup) group by region order by region"""),
            [('Lowcountry',102),('Midlands',96),('Pee Dee',122),('Upstate',68)])
        self.assertFalse(self.query("""select id from investigations except select investigation from
            method_investigations except select investigation from topic_investigations"""))
        self.assertFalse(self.query("""select method from access_followup where original_access<>current_access
          except select method from verification_history where id>504"""))
        self.assertFalse(self.query("""select 1 from method_investigations x join investigations j on j.id=x.investigation
          join inventory i using(method) where i.area<>j.area"""))
        self.assertFalse(self.query("""select method from inventory where protocol='Interactive ZIP'
          and (pagination is not null or page_limit is not null)"""))
        self.assertFalse(self.query("""select 1 from access_methods group by dataset,provider,lower(trim(endpoint)),access
          having count(*)>1"""))
        self.assertEqual(self.query("select automation,redistribution from rights_matrix where method=352"),
                         [('PROHIBITED','PROHIBITED')])
        self.assertEqual(self.query("select database_storage,attribution from rights_matrix where method=347"),
                         [('PERMITTED','REQUIRED')])
        self.assertFalse(self.query("""select * from scoped_retrieval where method=352 or access in
            ('RESTRICTED','UNKNOWN','VIEW_ONLY','UNAVAILABLE')"""))
        self.assertFalse(self.query("""select 1 from county_reference_routes r join lidar_indexes l
          on l.method=r.method where not exists (select 1 from lidar_indexes s where
          s.method=r.method and s.county=r.county)"""))
        self.assertFalse(self.query("""select 1 from intake_methods m join access_methods a on a.id=m.method
          join verification_history h on h.id=m.last_observation where h.method<>m.method"""))

    def test_upgrade_preserves_history(self):
        import hashlib
        import json
        fingerprints = json.loads((catalog.ROOT/'tests'/'baseline.json').read_text())
        for statement, expected in fingerprints.items():
            rows = self.query(statement)
            self.assertEqual(hashlib.sha256(json.dumps(rows).encode()).hexdigest(),expected,statement)
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        for migration in sorted((catalog.ROOT/'migrations').glob('*.sql')):
            db.executescript(migration.read_text())
        self.assertEqual(db.execute('pragma user_version').fetchone()[0],3)

    def test_state_extensions(self):
        for state,count in self.query('select state,expected_localities from state_rounds'):
            self.assertEqual(self.db.execute('select count(*) from local_checklist where state=?',(state,)).fetchone()[0],count*14)
            self.assertTrue((catalog.ROOT/'reports'/('review-'+state.lower()+'.md')).exists())
        self.assertFalse(self.query("select * from jurisdiction_routes where endpoint like '%continuation-token=%'"))
        self.assertEqual(self.query("""select count(distinct geoid) from jurisdiction_routes
           where state='NC' and topic='parcels' and result like 'LISTED%'"""),[(100,)])

    def test_local_route_evidence(self):
        for state, topic, expected in [('TN', 'parcels', 86), ('GA', 'assessor', 159),
                                       ('GA', 'plats', 159), ('FL', 'parcels', 67), ('VA', 'parcels', 132)]:
            count = self.db.execute("""select count(distinct geoid) from jurisdiction_routes
                where state=? and topic=? and result like 'LISTED%'""", (state, topic)).fetchone()[0]
            self.assertEqual(count, expected)
        self.assertFalse(self.query("""select 1 from jurisdiction_routes
            where length(trim(url))=0 or length(trim(endpoint))=0 or bytes<0"""))
