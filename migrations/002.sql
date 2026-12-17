-- Additive follow-up. Keep all prior keys and observations.
PRAGMA foreign_keys=ON;
CREATE TABLE intake_methods(
 method INTEGER PRIMARY KEY REFERENCES access_methods,
 access TEXT NOT NULL, feasibility TEXT NOT NULL, license INTEGER NOT NULL REFERENCES licenses,
 endpoint TEXT NOT NULL, last_observation INTEGER NOT NULL REFERENCES verification_history);
CREATE TABLE intake_topics(
 area TEXT NOT NULL, topic TEXT NOT NULL, status TEXT NOT NULL,
 PRIMARY KEY(area,topic),FOREIGN KEY(area,topic) REFERENCES research_status);
CREATE TABLE investigations(
 id INTEGER PRIMARY KEY, area TEXT NOT NULL REFERENCES jurisdictions,
 source INTEGER NOT NULL REFERENCES evidence, checked TEXT NOT NULL, finding TEXT NOT NULL CHECK(length(finding)>10),
 UNIQUE(area,source,checked,finding));
CREATE TABLE method_investigations(
 method INTEGER REFERENCES access_methods, investigation INTEGER REFERENCES investigations,
 PRIMARY KEY(method,investigation));
CREATE TABLE topic_investigations(
 area TEXT, topic TEXT, investigation INTEGER REFERENCES investigations,
 PRIMARY KEY(area,topic,investigation), FOREIGN KEY(area,topic) REFERENCES research_status);
CREATE TABLE endpoint_checks(
 id INTEGER PRIMARY KEY, method INTEGER NOT NULL REFERENCES access_methods,
 source INTEGER NOT NULL REFERENCES evidence, checked TEXT NOT NULL,
 result TEXT NOT NULL CHECK(result IN ('directory','sample','inconclusive')),
 layer_name TEXT, cap INTEGER, pagination TEXT CHECK(pagination IN ('true','false')), wkid TEXT,
 formats TEXT, last_edit TEXT, credit TEXT, note TEXT NOT NULL,
 UNIQUE(method,source,checked,result));
CREATE TABLE policy(
 id INTEGER PRIMARY KEY, source INTEGER NOT NULL REFERENCES evidence, checked TEXT NOT NULL,
 rationale TEXT NOT NULL, UNIQUE(source,checked,rationale));
CREATE TABLE permissions(
 policy INTEGER NOT NULL REFERENCES policy,
 dimension TEXT NOT NULL CHECK(dimension IN ('internal_commercial','automation','database_storage','employees','client_work','redistribution','attribution')),
 decision TEXT NOT NULL CHECK(decision IN ('UNKNOWN','PERMITTED','CONDITIONAL','PROHIBITED','REQUIRED','REQUESTED','NOT_REQUIRED')),
 PRIMARY KEY(policy,dimension),
 CHECK(dimension='attribution' OR decision NOT IN ('REQUIRED','REQUESTED','NOT_REQUIRED')));
CREATE TABLE method_policy(
 id INTEGER PRIMARY KEY, method INTEGER NOT NULL REFERENCES access_methods, policy INTEGER NOT NULL REFERENCES policy, UNIQUE(method,policy));
CREATE VIEW rights_matrix AS
 SELECT a.id method, d.owner,d.title,
 max(CASE WHEN dimension='internal_commercial' THEN decision END) internal_commercial,
 max(CASE WHEN dimension='automation' THEN decision END) automation,
 max(CASE WHEN dimension='database_storage' THEN decision END) database_storage,
 max(CASE WHEN dimension='employees' THEN decision END) employees,
 max(CASE WHEN dimension='client_work' THEN decision END) client_work,
 max(CASE WHEN dimension='redistribution' THEN decision END) redistribution,
 max(CASE WHEN dimension='attribution' THEN decision END) attribution,
 p.rationale,e.url,p.checked
 FROM access_methods a JOIN datasets d ON d.id=a.dataset
 JOIN method_policy mp ON mp.id=(SELECT max(id) FROM method_policy WHERE method=a.id)
 JOIN policy p ON p.id=mp.policy JOIN evidence e ON e.id=p.source
 JOIN permissions r ON r.policy=p.id GROUP BY a.id;
CREATE VIEW access_followup AS
 SELECT im.method,i.area,i.title,im.access original_access,i.access current_access,
 im.feasibility original_feasibility,i.feasibility,r.automation,j.checked,e.url,j.finding
 FROM intake_methods im JOIN inventory i USING(method) JOIN rights_matrix r USING(method)
 LEFT JOIN method_investigations x USING(method) LEFT JOIN investigations j ON j.id=x.investigation
 LEFT JOIN evidence e ON e.id=j.source WHERE im.access='UNKNOWN';
CREATE VIEW topic_followup AS
 SELECT r.region,b.area,b.topic,b.status original_status,s.status current_status,j.checked,e.url,j.finding
 FROM intake_topics b JOIN region_jurisdictions r ON r.county=b.area
 JOIN research_status s USING(area,topic) LEFT JOIN topic_investigations x USING(area,topic)
 LEFT JOIN investigations j ON j.id=x.investigation LEFT JOIN evidence e ON e.id=j.source WHERE b.status='open';
CREATE VIEW technical_checks AS SELECT c.*,e.url FROM endpoint_checks c JOIN evidence e ON e.id=c.source;
CREATE VIEW acquisition_decisions AS
 SELECT i.method,i.area,i.title,i.access,i.endpoint,i.protocol,i.feasibility,r.automation,
 CASE WHEN r.automation='PROHIBITED' OR i.feasibility='NOT_PERMITTED' THEN 'BLOCK'
 WHEN i.feasibility NOT IN ('AUTOMATED','AUTOMATED_WITH_AUTH') THEN 'MANUAL_OR_UNVERIFIED'
 WHEN r.automation IN ('PERMITTED','CONDITIONAL') THEN 'SCOPED_RETRIEVAL'
 ELSE 'VERIFY_PERMISSION' END disposition,
 r.internal_commercial,r.database_storage,r.rationale,r.url,i.strategy,i.observation
 FROM inventory i JOIN rights_matrix r USING(method);
CREATE VIEW scoped_retrieval AS SELECT * FROM acquisition_decisions WHERE disposition='SCOPED_RETRIEVAL';
CREATE INDEX investigation_method_idx ON method_investigations(investigation);
CREATE INDEX observations_method_idx ON verification_history(method,id);
PRAGMA user_version=2;
CREATE TABLE lidar_indexes(
 county TEXT, year TEXT, method INTEGER NOT NULL REFERENCES access_methods,
 PRIMARY KEY(county,year), FOREIGN KEY(county,year) REFERENCES flights);
CREATE VIEW lidar_access AS
 SELECT f.county,f.year,f.quality,f.dem_ft,f.contour_ft,v.method,i.provider,i.endpoint,
 i.feasibility,r.automation,i.observation,c.result,e.url project_source
 FROM flights f JOIN lidar_indexes v USING(county,year)
 JOIN inventory i ON i.method=v.method JOIN rights_matrix r ON r.method=v.method
 JOIN endpoint_checks c ON c.method=v.method JOIN evidence e ON e.id=f.source;
-- County-specific object indexes are assigned by project, not statewide availability.
DROP VIEW county_reference_routes;
CREATE VIEW county_reference_routes AS
 SELECT r.county,r.region,t.topic,i.dataset,i.title,i.owner,i.access,i.method,i.url
 FROM region_jurisdictions r CROSS JOIN inventory i JOIN topics t ON t.dataset=i.dataset
 WHERE (i.title IN ('County Contours','LiDAR LAS','SC_2023_RGB','SC_2020_RGB','Survey Marks and Datasheets','TIGER/Line Places 2025','TIGER/Line All Roads 2025','MUNICIPAL AREAS','South Carolina Parcel Data','South Carolina parcel data','State Maintained Roads')
 OR (i.title='National Address Database' AND r.county IN ('York','Oconee')))
 AND i.access<>'UNAVAILABLE' AND (i.title<>'LiDAR LAS' OR i.method=331 OR EXISTS
 (SELECT 1 FROM lidar_indexes x WHERE x.method=i.method AND x.county=r.county));
CREATE TABLE baseline_providers(method INTEGER PRIMARY KEY REFERENCES intake_methods,provider TEXT NOT NULL REFERENCES organizations);
CREATE VIEW method_changes AS
 SELECT a.id method,i.access previous_access,a.access current_access,
 p.provider previous_provider,a.provider current_provider,i.feasibility previous_feasibility,b.feasibility current_feasibility,
 i.license previous_license,a.license current_license,i.last_observation
 FROM intake_methods i JOIN baseline_providers p USING(method)
 JOIN access_methods a ON a.id=i.method JOIN loader_assessments b USING(method)
 WHERE i.access<>a.access OR p.provider<>a.provider OR i.feasibility<>b.feasibility OR i.license<>a.license;
CREATE VIEW rights_history AS
 SELECT m.method,p.id policy,p.checked,r.dimension,r.decision,e.url,p.rationale
 FROM method_policy m JOIN policy p ON p.id=m.policy JOIN evidence e ON e.id=p.source JOIN permissions r ON r.policy=p.id;
