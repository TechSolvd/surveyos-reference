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
