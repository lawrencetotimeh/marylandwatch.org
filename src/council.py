"""Council members, district coverage and key votes. Votes: Prince George's County Legistar
(final adoption/enactment roll call). Communities: each member's page on pgccouncil.us (Dec 2026)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
_V = json.load(open(os.path.join(HERE, 'key-votes.json')))

COUNCIL_SRC = 'https://pgccouncil.us/27/The-Council'
LEGISTAR = 'https://princegeorgescountymd.legistar.com/Legislation.aspx'

# key, name, seat, district number (None = at-large), status, note, member page, communities
MEMBERS = [
 ('garcia', 'Michelle J. García', 'District 1', 1, 'current', 'Took office December 2026.', 'https://pgccouncil.us/1186/District-1---Garca',
  ['Adelphi', 'Beltsville', 'Calverton', 'North College Park', 'Laurel', 'Montpelier', 'South Laurel', 'West Laurel', 'Vansville']),
 ('ramirez', 'Victor Ramirez', 'District 2', 2, 'current', 'Took office December 2026.', 'https://pgccouncil.us/1185/District-2---Ramirez',
  ['Adelphi', 'Avondale', 'Brentwood', 'Carole Highlands', 'Chillum', 'Green Meadows', 'Hyattsville', 'Langley Park', 'Lewisdale', 'Mount Rainier', 'North Brentwood']),
 ('olson', 'Eric C. Olson', 'District 3', 3, 'current', 'Council Chair for 2027 (Council elected its chair Dec. 8, 2026).', 'https://pgccouncil.us/161/District-3---Olson',
  ['Beacon Heights', 'Berwyn Heights', 'College Park Estates', 'College Park', 'East Pines', 'Glenridge', 'Landover Hills', 'Lanham', 'New Carrollton', 'Riverdale Heights and Hills', 'Riverdale Park', 'Seabrook', 'Templeton Knolls', 'University Park', 'West Lanham Hills', 'Woodlawn']),
 ('adams', 'Timothy J. Adams', 'District 4', 4, 'current', '', 'https://pgccouncil.us/254/District-4---Adams',
  ['Bowie', 'Glenn Dale', 'Greenbelt', 'Westchester Park', 'parts of Lanham-Seabrook', 'parts of Upper Marlboro']),
 ('adams-stafford', 'Shayla D. Adams-Stafford', 'District 5', 5, 'current', '', 'https://pgccouncil.us/602/District-5---Adams-Stafford',
  ['Bladensburg', 'Cheverly', 'Edmonston', 'Fairmount Heights', 'Glenarden', 'Landover', 'Colmar Manor', 'Cottage City', 'Springdale', 'parts of Mitchellville, Bowie, Lanham, Hyattsville and Landover Hills']),
 ('hunter', 'Danielle I. Hunter', 'District 6', 6, 'current', '', 'https://pgccouncil.us/603/District-6---Hunter', []),
 ('oriadha', 'Krystal Oriadha', 'District 7', 7, 'current', 'Council Chair during 2026.', 'https://pgccouncil.us/243/District-7---Oriadha',
  ['Capitol Heights', 'District Heights', 'Hillcrest Heights', 'Marlow Heights', 'Morningside', 'Seat Pleasant', 'Suitland', 'Temple Hills', 'parts of Forestville', 'parts of Oxon Hill']),
 ('burroughs', 'Edward P. Burroughs III', 'District 8', 8, 'current', '', 'https://pgccouncil.us/272/District-8---Burroughs',
  ['Joint Base Andrews', 'Camp Springs', 'Forest Heights', 'Fort Washington', 'National Harbor', 'Oxon Hill', 'Temple Hills']),
 ('davis-brown', 'Tamara Davis Brown', 'District 9', 9, 'current', 'Took office December 2026.', 'https://pgccouncil.us/1184/District-9---Davis-Brown',
  ['Accokeek', 'Aquasco', 'Baden', 'Brandywine', 'Cheltenham', 'Clinton', 'Croom', 'Eagle Harbor', 'Fort Washington', 'Joint Base Andrews', 'Piscataway', 'Upper Marlboro']),
 ('ivey', 'Jolene Ivey', 'At-large', None, 'current', '', 'https://pgccouncil.us/319/At-Large-Member-Ivey', ['Countywide']),
 ('harrison', 'Sydney J. Harrison', 'At-large', None, 'current', 'Previously represented District 9.', 'https://pgccouncil.us/291/At-Large-Harrison', ['Countywide']),
 ('dernoga', 'Thomas E. Dernoga', 'District 1', 1, 'former', 'Left office December 2026 (term-limited).', None, []),
 ('fisher', 'Wanika Fisher', 'District 2', 2, 'former', 'Left office December 2026.', None, []),
 ('watson', 'Ingrid S. Watson', 'District 4', 4, 'former', 'Resigned Jan. 16, 2026.', None, []),
 ('blegay', 'Wala Blegay', 'District 6, then at-large', 6, 'former', 'Left office December 2026.', None, []),
 ('hawkins', 'Calvin S. Hawkins', 'At-large', None, 'former', 'Former at-large member.', None, []),
]
MEM = {m[0]: m for m in MEMBERS}
PHOTO = {m[0] for m in MEMBERS}
NAME2KEY = {'Calvin S. Hawkins': 'hawkins', 'Edward P. Burroughs': 'burroughs', 'Eric C. Olson': 'olson', 'Ingrid S. Watson': 'watson',
            'Jolene Ivey': 'ivey', 'Krystal Oriadha': 'oriadha', 'Sydney J. Harrison': 'harrison', 'Thomas E. Dernoga': 'dernoga',
            'Wala Blegay': 'blegay', 'Wanika Fisher': 'fisher', 'Shayla Adams-Stafford': 'adams-stafford', 'Danielle I. Hunter': 'hunter',
            'Timothy J. Adams': 'adams'}

# file: (short label, what it did, district the money is aimed at or None, cases)
WHAT = {
 'CR-101-2025': ('$20M to Temple Hills Community Center', 'Moved $20M of Park Fund balance to the Temple Hills Community Center capital project mid-year.', None, ['PG-11']),
 'CR-102-2025': ('$1M planning money to County Executive', 'Cut the Planning Department by $1M to fund a project charge to the County Executive\'s economic development deputy.', None, ['PG-11']),
 'CB-098-2025': ('$6.4M parks money to county offices', 'Added $10.86M to the FY2026 General Fund, including $6.425M in M-NCPPC special grants ($925K of it to the County Council).', None, ['PG-11', 'PG-01']),
 'CR-130-2025': ('$500K shuffled between nonprofits', 'Moved parks project-charge money: three groups raised (including Community on the Frontline), three cut.', None, ['PG-11', 'PG-01', 'PG-02']),
 'CR-005-2025': ('Casino money plan FY2025-27', 'Local impact (casino) money plan for FY2025 to FY2027. Listed Second District CDC at $4.25M a year and Joan\'s House at $2M a year.', 8, ['PG-03', 'PG-04']),
 'CB-022-2025': ('ARPA spending authority', 'Moved about $44.8M in spending authority to county agencies to finish federal relief (ARPA) projects with General Fund money.', None, ['PG-10']),
 'CR-001-2026': ('Parks money to a Council line', 'Moved $12.06M in recreation money and $925K in park money into a new Council-controlled line and zeroed out named groups.', None, ['PG-01', 'PG-02', 'PG-03', 'PG-04', 'PG-06']),
 'CR-019-2026': ('Casino money plan FY2026-28', 'Local impact plan for FY2026 to FY2028. Listed Second District CDC at $3,287,150 a year, Adullam at $2.5M a year and two Community on the Frontline lines.', 8, ['PG-01', 'PG-03', 'PG-04', 'PG-06']),
 'CR-060-2026': ('$4.05M to three District 8 groups', 'Supplemental casino money plan: $1.6M to Victory Church / Greater Works, $1.6M to Adullam, $853,700 to Second District CDC.', 8, ['PG-04', 'PG-05', 'PG-06']),
 'CB-049-2026': ('FY2026 spending, after FY2026', 'Supplementary appropriation that funded CR-060-2026, enacted July 14, 2026, after FY2026 ended June 30.', None, ['PG-05']),
 'CR-103-2026': ('Casino money plan FY2028-30', 'Local impact plan for FY2028 to FY2030. Adds $200K a year for Victory Church.', 8, ['PG-05']),
 'CR-122-2026': ('Grantmaking task force', 'Created a Council grantmaking transparency and accountability task force.', None, ['PG-01']),
}
ORDER = ['CR-005-2025', 'CB-022-2025', 'CR-101-2025', 'CR-102-2025', 'CR-130-2025', 'CB-098-2025', 'CR-001-2026', 'CR-019-2026', 'CR-060-2026', 'CB-049-2026', 'CR-103-2026', 'CR-122-2026']

def k(name):
    return NAME2KEY.get(name)

def vote(file):
    v = _V[file]
    return dict(file=file, date=v['date'], action=v['action'], mover=k(v['mover']), seconder=k(v['seconder']),
                requester=k(v['requester']) or v['requester'], label=WHAT[file][0], what=WHAT[file][1], district=WHAT[file][2],
                cases=WHAT[file][3], roll={k(p): r for p, r in v['votes'] if k(p)})

VOTES = [vote(f) for f in ORDER]
VBY = {v['file']: v for v in VOTES}

def case_votes(cid):
    return [v for v in VOTES if cid in v['cases']]

def tally(v):
    t = {}
    for r in v['roll'].values(): t[r] = t.get(r, 0) + 1
    return t

def member_record(key):
    rec = {'Aye': 0, 'Nay': 0, 'Abstain': 0, 'Absent': 0}
    led = []
    for v in VOTES:
        r = v['roll'].get(key)
        if r: rec[r] = rec.get(r, 0) + 1
        roles = [n for n, who in (('requested', v['requester']), ('moved', v['mover']), ('seconded', v['seconder'])) if who == key]
        if roles: led.append((v, roles))
    return rec, led
