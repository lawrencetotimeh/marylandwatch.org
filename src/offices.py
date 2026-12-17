"""County offices connected to each case. Record holders and question owners come from cases.py.
Offices named in the records (not asked for records) are listed here with the case and the role the records show."""
import cases as D

ROLE_NAMES = {'council': 'County Council', 'law': 'Office of Law / County Executive branch', 'finance': 'Office of Finance',
              'omb': 'Office of Management and Budget', 'health': 'Health Department', 'housing': 'Housing and Community Development',
              'mncppc': 'M-NCPPC (Parks and Planning)', 'ethics': 'Office of Ethics and Accountability'}

# key: (name, contact text, [(case, what the records show about this office)])
NAMED = {
 'oai': ('Office of Audits and Investigations / County Auditor', 'Through the County Council, 301-952-3700', [
     ('PG-01', 'News reports describe its Dec. 11, 2026 compliance review. The County Auditor\'s review of the spending has no public due date.'),
     ('PG-08', 'Its 2023 audit recommended pausing county grants to Damascus House.'),
     ('PG-09', 'At least 17 of its grant audits since 2013 recommended stopping or not approving more funding.')]),
 'ldc': ('Local Development Council (casino money citizen board)', 'Through the County Executive\'s Local Development Council page', [
     ('PG-04', 'Reviews the local impact plans that funded Second District CDC.'),
     ('PG-05', 'Council staff said it reviewed the CR-060-2026 plan May 26, 2026; no posted minutes for that date found.'),
     ('PG-06', 'Reviews the local impact plans that funded Adullam.')]),
 'cex': ('Office of the County Executive', 'County Executive, 1301 McCormick Dr, Largo', [
     ('PG-01', 'Ordered a review in October 2026; says its independent financial examination is under way.'),
     ('PG-10', 'Says ARPA money was moved to salaries to meet the federal deadline.'),
     ('PG-11', 'Received $3,350,000 for positions and a new $1,000,000 economic development project charge.')]),
 'planning': ('M-NCPPC Planning Department', 'M-NCPPC, Prince George\'s', [
     ('PG-11', 'Cut by $1,000,000 to fund the County Executive\'s economic development project charge (CR-102-2025).')]),
 'ocs': ('Office of Central Services', 'County government', [
     ('PG-11', 'Received $5,000,000 in M-NCPPC special grant money for a capital project (CB-098-2025).')]),
 'dpie': ('Permitting, Inspections and Enforcement (DPIE)', 'County government', [
     ('PG-11', 'Received $500,000 in M-NCPPC special grant money and part of the Strike Force 311 transfer (CB-098-2025).')]),
}

def offices():
    out = {}
    for c in D.CASES:
        for r, k in c['records']:
            o = out.setdefault(k, {'name': ROLE_NAMES.get(k, D.C[k][0]), 'contact': D.C[k][1], 'cases': {}, 'records': [], 'questions': []})
            o['records'].append((c['id'], r)); o['cases'][c['id']] = c
        for q, k in c['questions']:
            o = out.setdefault(k, {'name': ROLE_NAMES.get(k, D.C[k][0]), 'contact': D.C[k][1], 'cases': {}, 'records': [], 'questions': []})
            o['questions'].append((c['id'], q)); o['cases'][c['id']] = c
    byid = {c['id']: c for c in D.CASES}
    for k, (name, contact, rows) in NAMED.items():
        o = out.setdefault(k, {'name': name, 'contact': contact, 'cases': {}, 'records': [], 'questions': []})
        o['named'] = rows
        for cid, _ in rows:
            if cid in byid: o['cases'][cid] = byid[cid]
    return out

def case_offices(cid):
    return [(k, o['name']) for k, o in offices().items() if cid in o['cases']]
