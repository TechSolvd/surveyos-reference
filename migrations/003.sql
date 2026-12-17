PRAGMA foreign_keys=ON;
CREATE TABLE state_rounds(state TEXT PRIMARY KEY REFERENCES jurisdictions,expected_localities INTEGER NOT NULL CHECK(expected_localities>0),source INTEGER NOT NULL REFERENCES evidence,checked TEXT NOT NULL);
CREATE TABLE localities(area TEXT PRIMARY KEY REFERENCES jurisdictions,state TEXT NOT NULL REFERENCES state_rounds,geoid TEXT UNIQUE NOT NULL CHECK(length(geoid)=5),name TEXT NOT NULL);
CREATE TABLE local_routes(id INTEGER PRIMARY KEY,area TEXT NOT NULL REFERENCES localities,method INTEGER NOT NULL REFERENCES access_methods,topic TEXT NOT NULL,endpoint TEXT NOT NULL,bytes INTEGER,modified TEXT,result TEXT NOT NULL,source INTEGER NOT NULL REFERENCES evidence,checked TEXT NOT NULL,UNIQUE(area,method,endpoint));
CREATE INDEX local_routes_by_method ON local_routes(method,area);
CREATE VIEW jurisdiction_routes AS SELECT l.state,l.geoid,l.name,r.topic,r.method,d.title,a.access,r.endpoint,r.bytes,r.modified,r.result,e.url,r.checked FROM local_routes r JOIN localities l USING(area) JOIN access_methods a ON a.id=r.method JOIN datasets d ON d.id=a.dataset JOIN evidence e ON e.id=r.source;
CREATE VIEW state_inventory AS SELECT coalesce(l.state,i.area) state,i.* FROM inventory i LEFT JOIN localities l USING(area) WHERE i.area IN (SELECT state FROM state_rounds) OR l.state IS NOT NULL;
CREATE VIEW local_checklist AS SELECT l.state,l.geoid,l.name,s.topic,s.status,s.question,
 (SELECT group_concat(method) FROM (SELECT DISTINCT method FROM local_routes r WHERE r.area=l.area AND r.topic=s.topic ORDER BY method)) AS route_methods
 FROM research_status s JOIN localities l ON l.area=s.area;
PRAGMA user_version=3;
