PRAGMA foreign_keys=ON;
CREATE TABLE evidence(id INTEGER PRIMARY KEY,url TEXT NOT NULL UNIQUE CHECK(url LIKE 'http%://%'),accessed TEXT NOT NULL);
CREATE TABLE jurisdictions(id TEXT PRIMARY KEY,kind TEXT NOT NULL CHECK(kind IN ('country','state','county','city')),parent REFERENCES jurisdictions);
CREATE TABLE regions(name TEXT PRIMARY KEY);
CREATE TABLE region_jurisdictions(region REFERENCES regions,county PRIMARY KEY REFERENCES jurisdictions,source NOT NULL REFERENCES evidence);
CREATE TABLE organizations(name TEXT PRIMARY KEY);
CREATE TABLE categories(name TEXT PRIMARY KEY);
CREATE TABLE datasets(id INTEGER PRIMARY KEY,owner TEXT NOT NULL REFERENCES organizations,title TEXT NOT NULL CHECK(length(title)>0),priority TEXT NOT NULL CHECK(priority IN ('P0','P1','P2','P3')),UNIQUE(owner,title));
CREATE TABLE dataset_categories(dataset REFERENCES datasets,category REFERENCES categories,PRIMARY KEY(dataset,category));
CREATE TABLE dataset_coverage(dataset REFERENCES datasets,area REFERENCES jurisdictions,PRIMARY KEY(dataset,area));
CREATE TABLE licenses(id INTEGER PRIMARY KEY,terms TEXT NOT NULL UNIQUE);
CREATE TABLE access_methods(id INTEGER PRIMARY KEY,dataset INTEGER NOT NULL REFERENCES datasets,provider TEXT NOT NULL REFERENCES organizations,access TEXT NOT NULL CHECK(access IN ('FREE_DOWNLOAD','FREE_API','FREE_REGISTRATION','FREE_ON_REQUEST','VIEW_ONLY','PAID_ONE_TIME','PAID_RECURRING','PAID_ON_REQUEST','RESTRICTED','UNAVAILABLE','UNKNOWN')),endpoint TEXT NOT NULL,license NOT NULL REFERENCES licenses,UNIQUE(dataset,provider,endpoint,access));
CREATE TABLE verification_history(id INTEGER PRIMARY KEY,method NOT NULL REFERENCES access_methods,source NOT NULL REFERENCES evidence,checked TEXT NOT NULL,result TEXT NOT NULL CHECK(result IN ('documented','metadata','unresolved','failed')),observation TEXT NOT NULL CHECK(length(observation)>5),UNIQUE(method,source,checked,observation));
CREATE TABLE pricing(id INTEGER PRIMARY KEY,verification NOT NULL REFERENCES verification_history,extent REFERENCES jurisdictions,currency TEXT,amount_text TEXT,basis TEXT NOT NULL,contact TEXT,renewal TEXT);
CREATE TABLE loader_assessments(method PRIMARY KEY REFERENCES access_methods,feasibility TEXT NOT NULL CHECK(feasibility IN ('AUTOMATED','AUTOMATED_WITH_AUTH','SEMI_AUTOMATED','MANUAL','DISPLAY_ONLY','NOT_PERMITTED','UNKNOWN')),protocol TEXT,crs TEXT,page_limit INTEGER,pagination TEXT,authentication TEXT,rate_limit TEXT,strategy TEXT NOT NULL);
CREATE TABLE alternatives(original REFERENCES datasets,substitute REFERENCES datasets,limitations TEXT NOT NULL,PRIMARY KEY(original,substitute),CHECK(original<>substitute));
CREATE TABLE research_status(area REFERENCES jurisdictions,topic TEXT,status TEXT NOT NULL CHECK(status IN ('open','partial','reviewed')),question TEXT NOT NULL,PRIMARY KEY(area,topic));
CREATE TABLE topics(dataset REFERENCES datasets,topic TEXT,PRIMARY KEY(dataset,topic));
CREATE TABLE flights(county REFERENCES jurisdictions,year TEXT,sc_project TEXT,quality TEXT,spacing_m TEXT,density_m2 TEXT,dem_ft TEXT,contour_ft TEXT,source NOT NULL REFERENCES evidence,PRIMARY KEY(county,year));
CREATE VIEW inventory AS SELECT d.id dataset,a.id method,c.area,d.owner,d.title,d.priority,g.category,a.provider,a.access,a.endpoint,l.terms,b.feasibility,b.protocol,b.crs,b.page_limit,b.pagination,b.strategy,(SELECT group_concat(url, char(32)) FROM (SELECT DISTINCT e2.url url FROM evidence e2 JOIN verification_history h2 ON h2.source=e2.id WHERE h2.method=a.id ORDER BY e2.url)) sources,e.url,h.checked,h.result,h.observation FROM datasets d JOIN dataset_coverage c ON c.dataset=d.id JOIN dataset_categories g ON g.dataset=d.id JOIN access_methods a ON a.dataset=d.id JOIN licenses l ON l.id=a.license JOIN loader_assessments b ON b.method=a.id JOIN verification_history h ON h.id=(SELECT max(id) FROM verification_history WHERE method=a.id) JOIN evidence e ON e.id=h.source;
CREATE VIEW free_datasets AS SELECT * FROM inventory WHERE access GLOB 'FREE_*';
CREATE VIEW paid_datasets AS SELECT * FROM inventory WHERE access GLOB 'PAID_*';
CREATE VIEW automated_loader_candidates AS SELECT * FROM inventory WHERE feasibility IN ('AUTOMATED','AUTOMATED_WITH_AUTH');
CREATE VIEW county_data_availability AS SELECT r.region,s.area county,s.topic,s.status,s.question,i.title,i.access,i.feasibility,i.url,i.method FROM research_status s JOIN region_jurisdictions r ON r.county=s.area LEFT JOIN (SELECT i.*,t.topic FROM inventory i JOIN topics t USING(dataset)) i ON i.area=s.area AND i.topic=s.topic;
CREATE VIEW county_parcel_acquisition_options AS SELECT r.county,i.* FROM region_jurisdictions r JOIN inventory i ON i.area IN (r.county,'SC') JOIN topics t USING(dataset) WHERE t.topic='parcels';
CREATE VIEW third_party_alternatives AS SELECT d.owner,d.title,s.owner alternative_owner,s.title alternative_title,a.limitations FROM alternatives a JOIN datasets d ON d.id=a.original JOIN datasets s ON s.id=a.substitute WHERE d.owner<>s.owner;
CREATE VIEW license_restrictions AS SELECT * FROM inventory WHERE terms<>'UNKNOWN' OR access IN ('VIEW_ONLY','RESTRICTED');
CREATE VIEW unverified_sources AS SELECT * FROM inventory WHERE result='unresolved' OR terms='UNKNOWN' OR feasibility='UNKNOWN' OR endpoint='';
CREATE VIEW periodic_reverification AS SELECT *,date(checked,CASE WHEN access GLOB 'PAID_*' OR priority='P0' THEN '+90 days' ELSE '+180 days' END) review_by FROM inventory;
CREATE VIEW dataset_coverage_gaps AS SELECT * FROM research_status WHERE status<>'reviewed';
CREATE VIEW high_priority_surveying_datasets AS SELECT * FROM inventory WHERE priority IN ('P0','P1');
CREATE VIEW cost_detail AS SELECT p.extent area,i.title,i.access,p.currency,p.amount_text,p.basis,p.contact,p.renewal,i.terms,h.observation,e.url,h.checked FROM pricing p JOIN verification_history h ON h.id=p.verification JOIN evidence e ON e.id=h.source JOIN inventory i ON i.method=h.method;
PRAGMA user_version=1;
CREATE TABLE vendor_coverage(price PRIMARY KEY REFERENCES pricing,parcels INTEGER,updated TEXT,attributes INTEGER);
CREATE VIEW source_history AS SELECT h.method,h.checked,h.result,e.url,h.observation FROM verification_history h JOIN evidence e ON e.id=h.source;
CREATE VIEW county_vendor_pricing AS SELECT p.extent county,d.owner,p.amount_text,p.currency,v.updated,v.parcels,v.attributes,p.renewal,p.contact,l.terms,e.url,h.checked FROM vendor_coverage v JOIN pricing p ON p.id=v.price JOIN verification_history h ON h.id=p.verification JOIN evidence e ON e.id=h.source JOIN access_methods a ON a.id=h.method JOIN licenses l ON l.id=a.license JOIN datasets d ON d.id=a.dataset;
CREATE VIEW county_reference_routes AS SELECT r.county,r.region,t.topic,i.dataset,i.title,i.owner,i.access,i.method,i.url FROM region_jurisdictions r CROSS JOIN inventory i JOIN topics t ON t.dataset=i.dataset WHERE i.title IN ('County Contours','LiDAR LAS','SC_2023_RGB','SC_2020_RGB','Survey Marks and Datasheets','TIGER/Line Places 2025','TIGER/Line All Roads 2025','MUNICIPAL AREAS','South Carolina Parcel Data','South Carolina parcel data','State Maintained Roads') OR (i.title='National Address Database' AND r.county IN ('York','Oconee'));
CREATE TABLE alternative_reviews(dataset PRIMARY KEY REFERENCES datasets,source NOT NULL REFERENCES evidence,finding TEXT NOT NULL);
CREATE VIEW parcel_comparison AS SELECT o.county,o.owner,o.title,o.method,o.access,o.terms,o.sources,p.amount_text,p.basis,p.currency,p.contact,p.renewal,v.updated,v.parcels,v.attributes FROM county_parcel_acquisition_options o LEFT JOIN pricing p ON p.verification IN (SELECT id FROM verification_history WHERE method=o.method) AND p.extent IN (o.county,'SC') LEFT JOIN vendor_coverage v ON v.price=p.id;
CREATE VIEW field_inventory AS
SELECT a.*,i.owner,i.endpoint,i.sources,i.terms,i.observation,
 (SELECT group_concat(year, ', ') FROM (SELECT year FROM flights f WHERE f.county=a.county ORDER BY year)) flight_years,
 (SELECT group_concat(method, ', ') FROM (SELECT method FROM county_reference_routes v WHERE v.county=a.county AND v.topic=a.topic ORDER BY method)) regional_candidate_methods
FROM county_data_availability a LEFT JOIN inventory i ON i.method=a.method;
CREATE VIEW review_queue AS SELECT i.method,i.title,i.area,i.access,i.terms,i.result,i.sources,p.review_by FROM inventory i JOIN periodic_reverification p USING(method) WHERE i.access='UNKNOWN' OR i.terms='UNKNOWN' OR i.endpoint='';
