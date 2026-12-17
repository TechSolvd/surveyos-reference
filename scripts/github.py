"""Explicit publication setup. Requires authenticated organization permissions."""
import argparse
import json
import subprocess

repo = 'TechSolvd/surveyos-reference'
description = 'Verified geospatial reference data catalog and acquisition research for SurveyOS.'
milestones = [
    ('Research infrastructure and database foundation','Validate catalog integrity, migration replay, evidence and reproducible exports','Offline tests pass and export comparisons are clean.'),
    ('Federal reference data','Review federal provider catalog and acquisition limits','Check all nine categories, primary citations, product identifiers and automation caveats.'),
    ('South Carolina — Upstate','Verify Upstate records, layer access and license tiers','Review all 11 counties including parcel routes, custodian paths, substitutions and remaining local gaps.'),
    ('South Carolina — Midlands','Verify Midlands source availability and ordering terms','Review all 12 counties including plat spans, municipal exceptions and fee evidence.'),
    ('South Carolina — Remaining counties','Review Pee Dee and Lowcountry inventory and statewide alternatives','Check 23 remaining counties and reconcile the 46-county matrix, vendor quotes and independent reviews.'),
] + [(state, 'Plan '+state+' reference inventory after prior round acceptance',
      'Deferred. Begin only after the preceding geographic research is complete. Require primary evidence, per-method costs, alternatives and review.')
     for state in ('North Carolina','Tennessee','Georgia','Florida','Virginia')]


def gh(*args):
    return subprocess.check_output(['gh',*args],text=True).strip()


def api(path,*args):
    return gh('api','repos/'+repo+path,*args)


def listing(path):
    return [item for page in json.loads(api(path+'?state=all&per_page=100','--paginate','--slurp')) for item in page]


def setup(create):
    if create:
        gh('repo','create',repo,'--private','--description',description)
    meta = json.loads(api(''))
    if not meta['private'] or meta['full_name'].lower()!=repo.lower():
        raise RuntimeError('Private target required')
    if meta['size'] and meta['default_branch']!='main':
        raise RuntimeError('Check existing default branch before changing repository')
    existing = {m['title']:m['number'] for m in listing('/milestones')}
    issues = {i['title']:i['number'] for i in listing('/issues') if 'pull_request' not in i}
    for milestone,title,body in milestones:
        if milestone not in existing:
            existing[milestone] = json.loads(api('/milestones','-f','title='+milestone))['number']
        if title not in issues:
            issues[title] = json.loads(api('/issues','-f','title='+title,'-f','body='+body,
                                          '-F','milestone='+str(existing[milestone])))['number']
        print(milestone,issues[title])
    return [issues[title] for _,title,_ in milestones]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--create', action='store_true')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.apply:
        setup(args.create)
    else:
        for title,issue,criteria in milestones:
            print(title, issue, criteria, sep='\n')
