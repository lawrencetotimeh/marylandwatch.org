#!/usr/bin/env python3
"""Maryland Watch static site generator. Data comes from the v1 case file (cases.py)."""
import sys, os, shutil, html, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cases as D
import council as K
import offices as O
import flows as F
import recon as RC
import plain as PL
import csv
import textwrap
import hashlib
VER = hashlib.md5(open(os.path.join(HERE,'site.css'),'rb').read()+open(os.path.join(HERE,'site.js'),'rb').read()).hexdigest()[:8]

OUT = os.path.join(HERE, '..', 'docs')
FORM_URL = ''   # Google Form link. Empty = download button points straight at the PDF.
PDF_NAME = 'Maryland-Watch-PG-County-Case-Files-v1.pdf'
PDF_SRC = os.path.join(HERE, PDF_NAME)
SITE = 'https://marylandwatch.org'

E = lambda s: html.escape(str(s), quote=True)

LAB = {'V': ('Verified', 'v', 'A government record, filing or official statement shows it.'),
       'N': ('News', 'n', 'A news outlet reported it. Confirm it before relying on it.'),
       'M': ('Our math', 'm', 'Our arithmetic from the records shown. Check it.'),
       'W': ('Their words', 'w', "An official's or organization's own statement."),
       'A': ('Assumption', 'a', 'Our working assumption, stated so you can test it.')}
TITLE = {'council': 'County Council', 'law': 'County Executive / Office of Law', 'finance': 'Office of Finance',
         'omb': 'Office of Management and Budget', 'health': 'Health Department', 'housing': 'Housing and Community Development',
         'ethics': 'Office of Ethics and Accountability', 'mncppc': 'M-NCPPC (Parks and Planning)', 'portal': 'County records portal',
         'ola': 'Maryland Office of Legislative Audits', 'osp': 'Office of the State Prosecutor'}
SINCE = {'PG-01': 'Jan 2026', 'PG-02': 'Feb 24, 2026', 'PG-03': 'FY2024', 'PG-04': 'FY2025', 'PG-05': 'May 29, 2026',
         'PG-06': 'FY2026', 'PG-07': 'FY2026', 'PG-08': 'FY2024', 'PG-09': 'FY2024', 'PG-10': 'Dec 2024', 'PG-11': 'Oct 2025'}
CASE_DISTRICT = {'PG-03': 8, 'PG-04': 8, 'PG-05': 8, 'PG-07': 8}
POT = {'PG-01': 'Council grants', 'PG-02': 'Parks money', 'PG-03': 'Council grants', 'PG-04': 'Casino money',
       'PG-05': 'Casino money', 'PG-06': 'Casino money', 'PG-07': 'Council grants', 'PG-08': 'Council grants',
       'PG-09': 'Audits', 'PG-10': 'Federal relief', 'PG-11': 'Parks money'}

COUNTIES = [('pg-county', "Prince George's County", True)] + [(re.sub(r'[^a-z]+', '-', n.lower()).strip('-'), n, False) for n in [
    'Allegany', 'Anne Arundel', 'Baltimore City', 'Baltimore County', 'Calvert', 'Caroline', 'Carroll', 'Cecil', 'Charles',
    'Dorchester', 'Frederick', 'Garrett', 'Harford', 'Howard', 'Kent', 'Montgomery', "Queen Anne's", "St. Mary's",
    'Somerset', 'Talbot', 'Washington', 'Wicomico', 'Worcester']]

VOTES = [('CR-005-2025', 'Local impact plan FY2025-27', 'Feb 18, 2025', '7 yes, 3 absent', 'Dernoga / Blegay'),
         ('CR-001-2026', 'Moved parks money to a Council line', 'Feb 24, 2026', '8 yes, 1 no, 2 absent', 'Burroughs / Fisher'),
         ('CR-019-2026', 'Local impact plan FY2026-28', 'Apr 14, 2026', '9 yes, 2 absent', 'Fisher / Hunter'),
         ('CR-060-2026', '$4.05M supplemental plan', 'Jun 29, 2026', '7 yes, 3 absent, 1 abstain', 'Burroughs / Olson'),
         ('CR-103-2026', 'Local impact plan FY2028-30', 'Oct 27, 2026', '10 yes, 1 abstain', 'Adams / Burroughs')]
POTS = [('Casino money (Local Impact Grants)', 'The state shares gaming tax revenue from MGM National Harbor with the county. State law says it is spent under a multiyear plan made with the Local Development Council (a citizen board), primarily for communities near the casino, with a yearly report to the state by Dec. 31. The County Council approves each plan by resolution after a public hearing.'),
        ('Council grants', 'The Council awards grants from the county budget (Non-Departmental, community action and discretionary grants). Award lists are posted after the fiscal year. Applications, scopes of work and reports are not posted.'),
        ('Parks money (M-NCPPC project charges)', 'The Council directs part of the parks budget to named organizations as "project charges," which work as reimbursements for approved projects. The Council can move these lines by resolution.'),
        ('Federal relief (ARPA)', 'The county received $176.6 million from the U.S. Treasury. It had to commit the money by Dec. 31, 2024 and spend it by Dec. 31, 2026, and it reports projects to Treasury every quarter.')]
LAW = [('Maryland State Government Article Sec. 9-1A-31', 'Local impact grants: multiyear plan with the Local Development Council; spend primarily near the facility; yearly report by Dec. 31.', 'law_lig'),
       ("Prince George's County Code Sec. 10-309.02 (CB-88-2015)", 'Local impact plan: Local Development Council reviews and comments; Council approves by resolution after a public hearing; amendments follow the same steps.', 'cb88'),
       ('County Charter Sec. 313', 'The County Auditor may audit any agency receiving funds appropriated or approved by the Council.', 'charter'),
       ('County Charter Secs. 814 and 815', "Transfers of appropriations and supplemental appropriations, on the County Executive's recommendation.", 'charter'),
       ('Council Resolution CR-51-1991', 'Directs the audit office to audit grants and transfer payments.', None),
       ('Maryland Land Use Article, Title 18', 'The M-NCPPC budget may be amended by County Council resolution after public hearing and notice.', None),
       ('Maryland Public Information Act, General Provisions Article Sec. 4-101 and following', 'Anyone may request public records. Answer due within 30 days. Fee waivers under Sec. 4-206(e). Disputes go to the Public Access Ombudsman, free.', 'mpia_page'),
       ('Federal State and Local Fiscal Recovery Funds rules (U.S. Treasury)', 'ARPA money obligated by Dec. 31, 2024, spent by Dec. 31, 2026, reported quarterly.', 'arpa_treas')]
REPORT = [('County Office of Audits and Investigations / County Auditor', 'Audits of Council-approved funds', 'Through the County Council, 301-952-3700'),
          ('Office of Ethics and Accountability', 'Financial disclosures, conflicts of interest', D.C['ethics'][1]),
          ('Maryland Office of Legislative Audits', 'Fraud hotline for misuse of state money', '1-877-FRAUD-11'),
          ('Office of the State Prosecutor', 'Misconduct by public officials', D.L.get('osp', ''))]


def money(v):
    return '${:,.2f}'.format(v) if v % 1 else '${:,.0f}'.format(v)

def short_money(v):
    if v >= 1e6: return '${:.1f}M'.format(v / 1e6).replace('.0M', 'M')
    if v >= 1e3: return '${:.0f}K'.format(v / 1e3)
    return money(v)

def tag(l):
    n, c, t = LAB[l]
    return '<span class="tag tag-%s" title="%s">%s</span>' % (c, E(t), n)

def src(ref):
    url = D.L.get(ref)
    if not url: return ''
    label = D.LABEL.get(ref, ref)
    return '<a class="src" href="%s" target="_blank" rel="noopener noreferrer">%s<span class="vh"> (opens source)</span></a>' % (E(url), E(label))

def contact(k):
    c = D.C.get(k)
    return c[1] if c else ''

def first_contact(k):
    return contact(k).split(';')[0].split(',')[0].strip()

def email_of(k):
    m = re.search(r'[\w.+-]+@[\w.-]+', contact(k))
    return m.group(0) if m else ''


# ------------------------------------------------------------------ council helpers
VCLS = {'Aye': 'aye', 'Nay': 'nay', 'Abstain': 'abs', 'Absent': 'out'}
def face(key, size='sm'):
    m = K.MEM.get(key)
    if not m: return ''
    if key in K.PHOTO:
        return '<img class="face face-%s" src="/assets/council/%s.jpg" alt="%s" loading="lazy" width="96" height="120">' % (size, key, E(m[1]))
    ini = ''.join(w[0] for w in m[1].replace('.', '').split()[:3:2])
    return '<span class="face face-%s face-ph" role="img" aria-label="%s">%s</span>' % (size, E(m[1]), E(ini))

def who(key):
    m = K.MEM.get(key)
    if not m: return E(key or 'Not recorded')
    return '<a class="who-link" href="/pg-county/council/#%s">%s<span>%s<small>%s%s</small></span></a>' % (key, face(key), E(m[1]), E(m[2]), ', former' if m[4] == 'former' else '')

def district_chip(n):
    if not n: return ''
    rep = [m for m in K.MEMBERS if m[3] == n and m[4] == 'current']
    r = (' &middot; represented by <a href="/pg-county/council/#%s">%s</a>' % (rep[0][0], E(rep[0][1]))) if rep else ''
    return '<p class="dchip"><span>Money aimed at</span> <b>District %d</b>%s</p>' % (n, r)

def vote_block(v):
    t = K.tally(v)
    tl = ', '.join('%d %s' % (t[x], x.lower()) for x in ('Aye', 'Nay', 'Abstain', 'Absent') if t.get(x))
    home = ''
    md = K.MEM.get(v['mover'])
    if v['district'] and md and md[3] == v['district']:
        home = '<p class="flagline">Moved by the council member who represents District %d, where this money was aimed.</p>' % v['district']
    roll = ''.join('<li class="rc rc-%s">%s<a class="rn" href="/pg-county/council/#%s">%s</a><span class="rv">%s</span></li>' % (VCLS[r], face(key), key, E(K.MEM[key][1]), r)
                   for key, r in sorted(v['roll'].items(), key=lambda kv: ('Aye', 'Nay', 'Abstain', 'Absent').index(kv[1])))
    req = who(v['requester']) if v['requester'] in K.MEM else E(v['requester'])
    return """<div class="vote"><div class="vhead"><a class="vfile" href="%s" target="_blank" rel="noopener noreferrer">%s</a><span class="vdate">%s %s</span></div>
<h3>%s</h3><p>%s</p>%s
<div class="leads"><div><small>Requested by</small>%s</div><div><small>Moved by</small>%s</div><div><small>Seconded by</small>%s</div></div>
<p class="tl"><b>Final vote:</b> %s</p><ul class="roll">%s</ul>
<p class="small">Source: <a href="%s" target="_blank" rel="noopener noreferrer">Prince George's County Legistar</a>, %s roll call.</p></div>""" % (
        K.LEGISTAR, v['file'], E(v['action'].capitalize()), E(v['date']), E(v['label']), E(v['what']), home, req, who(v['mover']), who(v['seconder']), tl, roll, K.LEGISTAR, E(v['action']))

DL_HREF = FORM_URL or '/files/' + PDF_NAME

# ------------------------------------------------------------------ layout
def page(path, title, body, desc='', crumbs=None, active='', og='default'):
    depth = path.strip('/').count('/') + (1 if path.strip('/') else 0)
    crumb = ''
    if crumbs:
        crumb = '<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>' + ''.join(
            ('<li><a href="%s">%s</a></li>' % (E(h), E(t))) if h else '<li aria-current="page">%s</li>' % E(t) for t, h in crumbs) + '</ol></nav>'
    nav = [('/pg-county/', 'Counties'), ('/pg-county/schools/', 'PGCPS'), ('/pg-county/council/', 'Council'), ('/pg-county/offices/', 'Offices'), ('/learn/', 'Learn'), ('/act/', 'Take action'), ('/about/', 'About')]
    navh = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if active == h else '', t) for h, t in nav)
    full_title = (title + ' | Maryland Watch') if title != 'Maryland Watch' else 'Maryland Watch: follow the money in Maryland counties'
    return '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://cloudflareinsights.com; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s">
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website">
<meta property="og:url" content="%s%s"><meta property="og:image" content="%s/assets/og/%s.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#111111">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css?v=%s">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="flagbar" aria-hidden="true"><span></span><span></span><span></span><span></span></div>
<header class="top"><div class="wrap topin">
<a class="brand" href="/"><span class="mark" aria-hidden="true"></span><span><b>MARYLAND WATCH</b><small>Follow the money, county by county</small></span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" class="nav" aria-label="Main">%s<a class="btn btn-gold navdl" href="%s">Get the case file</a></nav>
</div></header>
%s
<main id="main">%s</main>
<footer class="foot"><div class="wrap">
<p class="fbig">Questions, not accusations.</p>
<p>A red flag is a reason to ask, not a finding. No court, prosecutor, auditor or ethics board has made a finding on any case here unless the case says so. Records as of %s.</p>
<p>Maryland Watch is a public oversight project. It does not endorse candidates. Send corrections or records: <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a></p>
<p class="small">The power of the people is greater than the people in power.</p>
</div></footer>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "09c1b9fe3046455db3f0231fdd0e24f7"}'></script><script src="/assets/site.js?v=%s" defer></script>
</body></html>''' % (E(full_title), E(desc), E(full_title), E(desc), SITE, path, SITE, og, VER, navh, DL_HREF, crumb, body, E(D.AS_OF), VER)


def write(path, doc):
    fp = os.path.join(OUT, path.strip('/'), 'index.html') if not path.endswith('.html') else os.path.join(OUT, path.strip('/'))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w').write(doc)


def dl_block(note=True):
    return '''<section class="dlbox"><div><p class="kick">Free download</p><h2>The full case file, version 1</h2>
<p>%d cases, every record linked, the laws that apply and the questions that still need answers. Download it, keep a copy and share it.</p></div>
<a class="btn btn-gold btn-lg" href="%s">Download the case file (PDF)</a></section>''' % (len(D.CASES), DL_HREF)

# ------------------------------------------------------------------ home
def home():
    live = [c for c in COUNTIES if c[2]]
    soon = [c for c in COUNTIES if not c[2]]
    biggest = sorted(D.CASES, key=lambda c: -c['dollars'])
    cards = ''.join('''<a class="ccard" href="/pg-county/%s/"><span class="cid">%s</span><span class="cnum">%s</span><span class="ctit">%s</span></a>''' % (c['slug'], c['id'], short_money(c['dollars']), E(c['title'])) for c in biggest[:6])
    body = '''
<section class="hero"><div class="wrap">
<p class="kick">Public oversight for every county in Maryland</p>
<h1>Your tax dollars leave a paper trail. We follow it.</h1>
<p class="lead">Maryland Watch collects what public records show about how county money is awarded, paid and reported. Every case links to the original document, labels what is verified, and tells you exactly who can answer the open questions.</p>
<div class="herobtns"><a class="btn btn-gold btn-lg" href="/pg-county/">Start with Prince George's County</a><a class="btn btn-ghost btn-lg" href="%s">Download the case file</a></div>
</div></section>

<section class="wrap"><a class="kidsban" href="/pg-county/kids-money/"><span class="kick">New &middot; Schools</span><b>What happened to the kids\' money for school?</b><span>The casino is paying. The law says that money is extra. The county\'s books count it inside the minimum.</span></a></section>
<section class="wrap counties" aria-labelledby="ch"><h2 id="ch">Pick a county and follow the money</h2>
<div class="tabs" role="list">%s%s</div>
<p class="small">Prince George's County is live. The other 23 jurisdictions are next. Want to help build your county's file? <a href="/act/#volunteer">Here's how.</a></p>
</section>

<section class="wrap"><h2>Prince George's County: the largest dollar figures</h2>
<p class="small">Each case is built on its own figure. Cases overlap, so do not add them together.</p>
<div class="cgrid">%s</div>
<p><a class="more" href="/pg-county/">See all %d cases and the dashboard</a></p></section>

<section class="band"><div class="wrap three">
<div><p class="step">1</p><h3>Read the receipts</h3><p>Every claim carries a label: verified, news, our math, their words or assumption. Click through to the record itself.</p></div>
<div><p class="step">2</p><h3>Ask the question</h3><p>Each case lists the open questions and the office that can answer them, with contact information.</p></div>
<div><p class="step">3</p><h3>Request the records</h3><p>Anyone can file a Maryland Public Information Act request. We give you the letter, the deadlines and where to send it.</p></div>
</div></section>
<div class="wrap">%s</div>
''' % (DL_HREF,
       ''.join('<a role="listitem" class="tab tab-live" href="/%s/"><b>%s</b><span>%d cases</span></a>' % (s, E(n), len(D.CASES)) for s, n, _ in live),
       ''.join('<span role="listitem" class="tab tab-soon"><b>%s</b><span>Coming</span></span>' % E(n) for s, n, _ in soon),
       cards, len(D.CASES), dl_block())
    write('/', page('/', 'Maryland Watch', body, 'Public oversight of county money in Maryland. Case files with every record linked, starting with Prince George\'s County.'))

# ------------------------------------------------------------------ county dashboard
def county():
    pots = sorted(set(POT.values()))
    rows = ''
    for c in D.CASES:
        who = ', '.join(sorted({TITLE[r[1]] for r in c['records'] if r[1] in TITLE}))
        rows += '''<article class="case" data-pot="%s" data-text="%s" data-dollars="%s">
<div class="casehead"><span class="cid">%s</span><span class="pot">%s</span></div>
<h3><a href="/pg-county/%s/">%s</a></h3>
<p class="big">%s %s</p>
<p class="hit">%s</p>
<p class="statusline">Status: OPEN. Not cleared.</p>
<dl class="meta"><div><dt>Open since</dt><dd>%s</dd></div><div><dt>Red flags</dt><dd>%d</dd></div><div><dt>Money aimed at</dt><dd>%s</dd></div><div><dt>Council votes</dt><dd>%s</dd></div><div><dt>Who can answer</dt><dd>%s</dd></div></dl>
<a class="btn btn-dark" href="/pg-county/%s/">Open the case</a></article>''' % (
            E(POT[c['id']]), E((c['title'] + ' ' + c['who'] + ' ' + c['hit']).lower()), c['dollars'], c['id'], E(POT[c['id']]),
            c['slug'], E(c['title']), money(c['dollars']), tag(c['dollars_label']), E(c['hit']), SINCE[c['id']], len(c['flags']), ('District %d' % CASE_DISTRICT[c['id']]) if c['id'] in CASE_DISTRICT else 'Not district-specific', (', '.join(v['file'] for v in K.case_votes(c['id'])) or 'None found'), E(who), c['slug'])
    flags = sum(len(c['flags']) for c in D.CASES)
    qs = sum(len(c['questions']) for c in D.CASES)
    recs = sum(len(c['records']) for c in D.CASES)
    votes = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(E(x) for x in v) for v in VOTES)
    pot_html = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (E(t), E(d)) for t, d in POTS)
    sysg = ''.join('<li><b>%s.</b> %s %s</li>' % (E(t), E(d), src(k)) for t, d, k in D.SYSTEM)
    body = '''
<section class="hero hero-sm"><div class="wrap">
<p class="kick">County file</p><h1>Prince George's County</h1>
<p class="lead">%d cases about how grant, casino, parks and federal relief money was awarded and paid. Records as of %s.</p>
</div></section>
<section class="wrap stats" aria-label="At a glance">
<div class="stat"><span class="n" data-count="%d">%d</span><span>cases</span></div>
<div class="stat"><span class="n" data-count="%d">%d</span><span>red flags</span></div>
<div class="stat"><span class="n" data-count="%d">%d</span><span>records that would settle them</span></div>
<div class="stat"><span class="n" data-count="%d">%d</span><span>open questions</span></div>
</section>
<section class="wrap"><a class="kidsban" href="/pg-county/kids-money/"><span class="kick">New &middot; Schools</span><b>What happened to the kids\' money for school?</b><span>The casino is paying. The law says that money is extra. The county\'s books count it inside the minimum.</span></a></section>
<section class="wrap"><p class="dlrow"><a class="btn btn-dark" href="/files/pg-county-payments-cited.csv" download>Download every payment we cite (CSV)</a> <span class="small">For auditors and reporters: one row per county payment, with the case, fiscal year, payee, agency, amount, description and the county dataset it came from. Each case page also has a year-by-year money table.</span></p></section>
<section class="wrap" aria-labelledby="cl"><h2 id="cl">All cases</h2>
<div class="filters"><label for="q">Search cases</label><input id="q" type="search" placeholder="Name, group or topic" autocomplete="off">
<div class="chips" role="group" aria-label="Filter by type of money"><button class="chip on" data-pot="all" aria-pressed="true">All</button>%s</div>
<label for="sort">Sort</label><select id="sort"><option value="id">Case number</option><option value="dollars">Largest dollars first</option></select></div>
<p class="small">Dollars are the figure each case is built on. Cases overlap, so do not add them together.</p>
<p id="count" class="small" aria-live="polite"></p>
<div class="cases" id="cases">%s</div></section>
<section class="band"><div class="wrap"><h2>How this hits residents</h2><ul class="hits">%s</ul></div></section>
<section class="wrap"><h2>Four pots of money, explained</h2>%s</section>
<section class="wrap"><h2>Key votes</h2><p class="small">From the Council's own Agenda Item Summaries. A yes vote is not wrongdoing. Full roll calls are on %s.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Resolution</th><th scope="col">What it did</th><th scope="col">Adopted</th><th scope="col">Vote</th><th scope="col">Moved / seconded</th></tr></thead><tbody>%s</tbody></table></div></section>
<section class="wrap"><h2>System gaps</h2><p>These are not about one group. They are why the public has to file records requests to learn basic facts.</p><ul class="list">%s</ul></section>
<div class="wrap">%s</div>''' % (len(D.CASES), E(D.AS_OF), len(D.CASES), len(D.CASES), flags, flags, recs, recs, qs, qs,
       ''.join('<button class="chip" data-pot="%s" aria-pressed="false">%s</button>' % (E(p), E(p)) for p in pots), rows,
       ''.join('<li><a href="/pg-county/%s/"><b>%s</b></a> %s</li>' % (c['slug'], c['id'], E(c['hit'])) for c in D.CASES),
       pot_html, src('legistar') or 'Legistar', votes, sysg, dl_block())
    write('/pg-county/', page('/pg-county/', "Prince George's County", body, "Every Prince George's County case: dollars, red flags, records and who can answer.",
                              [('Home', '/'), ("Prince George's County", None)], '/pg-county/'))

# ------------------------------------------------------------------ case pages
STAT = {'paid': ('Paid', 'County data or an official statement shows this money moved.'),
        'plan': ('Approved or budgeted', 'Approved or budgeted. Not proof it was paid.'),
        'returned': ('Returned', 'Money sent back.'),
        'held': ('Still held', 'Money still with the group.'),
        'cut': ('Cut', 'Removed from a budget line.'),
        'unknown': ('No public record', 'No public record shows what happened. This is the gap.')}

def plain_html(cid):
    if cid not in PL.PLAIN: return ''
    a, b = PL.PLAIN[cid]
    return ('<section class="plainbox" aria-label="In plain words"><p class="kick">In plain words</p><p class="pw">%s</p>'
            '<p class="pw"><b>Why it got flagged:</b> %s</p></section>\n') % (E(a), E(b))

def timeline_html(cid):
    ev = F.TL.get(cid)
    if not ev: return ''
    dated = sorted([e for e in ev if e[0]], key=lambda e: e[0]); open_ = [e for e in ev if not e[0]]
    li = ''
    for iso, shown, text, lab, refs in dated + open_:
        li += '<li class="%s"><span class="tdate">%s</span><div>%s %s <span class="srcs">%s</span></div></li>' % (
            'topen' if not iso else '', E(shown), tag(lab), E(text), ' '.join(src(r) for r in refs))
    c = next(x for x in D.CASES if x['id'] == cid)
    need = '; '.join(r[0] for r in c['records'][:3])
    li += ('<li class="topen tnow"><span class="tdate">Now: open</span><div><b>This timeline is not complete.</b> '
           'Still waiting on: %s. Until a spending audit, grant report or other paperwork shows how the money was used, '
           'this case is not cleared. <a href="#records">Records that would settle it</a></div></li>') % E(need)
    return ('<section id="timeline"><h2>Timeline</h2><p class="small">Every timeline stays open until the paperwork is public.</p>'
            '<ol class="tline">%s</ol></section>') % li

def wrap(t, n=24):
    return textwrap.wrap(t, n) or ['']

def map_html(cid):
    m = F.MAP.get(cid)
    if not m: return ''
    nodes, edges = m['nodes'], m['edges']
    W_, NW, colx = 1000, 182, [5, 278, 551, 815]
    cols = {}
    for k, (lab, col, kind) in nodes.items(): cols.setdefault(col, []).append(k)
    pos, hmax = {}, 0
    for col, ks in cols.items():
        y = 20 + m.get('yoff', {}).get(col, 0)
        for k in ks:
            lines = wrap(nodes[k][0], 17); h = 24 + 20 * len(lines)
            pos[k] = (colx[col], y, h, lines); y += h + 34
        hmax = max(hmax, y)
    H = max(hmax, 200)
    info = []
    svg_e, svg_n = '', ''
    for i, (a, b, amt, st, note, refs, anchor) in enumerate(edges):
        xa, ya, ha, _ = pos[a]; xb, yb, hb, _ = pos[b]
        x1, y1, x2, y2 = xa + NW, ya + ha / 2, xb, yb + hb / 2
        same = xb <= xa
        if same:  # same column: route below
            x1, y1, x2 = xa + NW / 2, ya + ha, xb + NW / 2
        cx = (x1 + x2) / 2
        d = 'M%.0f,%.0f C%.0f,%.0f %.0f,%.0f %.0f,%.0f' % (x1, y1, cx, y1, cx, y2, x2, y2)
        nin = sum(1 for e in edges if e[1] == b); nout = sum(1 for e in edges if e[0] == a)
        t_ = 0.3 if nin > 1 and nout <= 1 else (0.7 if nout > 1 else 0.5); u_ = 1 - t_
        mx = u_**3*x1 + 3*u_*u_*t_*cx + 3*u_*t_*t_*cx + t_**3*x2; my = u_**3*y1 + 3*u_*u_*t_*y1 + 3*u_*t_*t_*y2 + t_**3*y2
        info.append({'t': '%s → %s' % (nodes[a][0], nodes[b][0]), 'amt': amt, 'st': STAT[st][0], 'sd': STAT[st][1], 'note': note,
                     'src': [[D.LABEL.get(r, r), D.L[r]] for r in refs], 'go': anchor})
        lab = ('<g class="elab"><rect x="%.0f" y="%.0f" width="%d" height="22" rx="11"/><text x="%.0f" y="%.0f">%s</text></g>' % (
            mx - (len(amt) * 4.6 + 10), my - 11, int(len(amt) * 9.2 + 20), mx, my + 5, E(amt))) if (amt and not same) else ''
        svg_e += '<g class="edge e-%s" tabindex="0" role="button" data-i="%d" aria-label="%s"><path class="hit" d="%s"/><path d="%s" marker-end="url(#ah-%s)"/>%s</g>' % (
            st, i, E('%s to %s, %s, %s' % (nodes[a][0], nodes[b][0], amt or '', STAT[st][0])), d, d, st, lab)
    for k, (lab, col, kind) in nodes.items():
        x, y, h, lines = pos[k]
        ins = [(i, e) for i, e in enumerate(edges) if e[1] == k or e[0] == k]
        inc = [e for e in edges if e[1] == k] or [e for e in edges if e[0] == k]
        rs = []
        for e in inc:
            for r in e[5]:
                if r not in rs: rs.append(r)
        info.append({'t': lab, 'amt': '', 'st': {'src': 'Where the money came from', 'plan': 'Decision or plan', 'org': 'Who got it', 'out': 'What happened'}[kind], 'sd': '',
                     'note': ' '.join(e[4] for e in inc), 'src': [[D.LABEL.get(r, r), D.L[r]] for r in rs], 'go': inc[0][6] if inc else 'show'})
        tx = ''.join('<tspan x="%d" dy="%d">%s</tspan>' % (x + 12, 20 if j else 0, E(l)) for j, l in enumerate(lines))
        svg_n += '<g class="node n-%s" tabindex="0" role="button" data-i="%d" aria-label="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="10"/><text x="%d" y="%d">%s</text></g>' % (
            kind, len(info) - 1, E(lab), x, y, NW, h, x + 12, y + 27, tx)
    defs = ''.join('<marker id="ah-%s" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="mk-%s"/></marker>' % (k, k) for k in STAT)
    heads = ''.join('<text class="colh" x="%d" y="14">%s</text>' % (colx[i] + 2, t) for i, t in enumerate(['WHERE IT CAME FROM', 'DECISION OR PLAN', 'WHO GOT IT', 'WHAT HAPPENED']) if i in cols)
    legend = ''.join('<span class="lg lg-%s"><i></i>%s</span>' % (k, v[0]) for k, v in STAT.items())
    return """<section id="map"><h2>Follow the money</h2>
<p class="small">Where the money was supposed to go, and where the records show it went. Tap any box or line for the details and the source.</p>
<div class="legend">%s</div>
<div class="mapwrap"><svg class="mmap" viewBox="0 -10 %d %d" role="group" aria-label="Money map"><defs>%s</defs>%s%s%s</svg></div>
<div class="mapinfo" id="mapinfo" aria-live="polite"><p class="small">Tap a box or a line on the map.</p></div>
<script type="application/json" class="mapdata">%s</script></section>""" % (legend, W_, H + 20, defs, heads, svg_e, svg_n, json.dumps(info).replace('</', '<\\/'))


def case_page(i, c):
    prev = D.CASES[i - 1] if i > 0 else None
    nxt = D.CASES[i + 1] if i + 1 < len(D.CASES) else None
    ver = ''.join('<li>%s %s <span class="srcs">%s</span></li>' % (tag(l), E(t), ' '.join(src(r) for r in refs)) for t, l, refs in c['verified'])
    extra = ''
    if c.get('table'):
        extra += '<div class="tablewrap"><table><thead><tr><th scope="col">Grantee</th><th scope="col">Audit</th><th scope="col">County grants reviewed</th><th scope="col">Report</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join(
            '<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(a), E(b), E(m), src(k)) for a, b, m, k in c['table'])
    if c.get('table2'):
        ttl, hd, rows = c['table2']
        extra += '<p class="small"><b>%s</b></p><div class="tablewrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
            E(ttl), ''.join('<th scope="col">%s</th>' % E(h) for h in hd), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % E(x) for x in r) for r in rows))
    flags = ''.join('<div class="flag"><h3>%s</h3><p><b>What the record shows:</b> %s</p><p><b>Why it matters:</b> %s</p></div>' % (E(a), E(b), E(w)) for a, b, w in c['flags'])
    rules = ''.join('<li><b>%s.</b> %s %s</li>' % (E(a), E(b), src(k) if k else '') for a, b, k in c['rules'])
    right = ''.join('<li>%s</li>' % E(x) for x in c['right'])
    wrong = ''.join('<li>%s</li>' % E(x) for x in c['wrong'])
    recs = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(a), E(TITLE.get(k, k)), E(first_contact(k))) for a, k in c['records'])
    qs = ''.join('<li><span class="q">%s</span><span class="who">Ask: %s, %s</span></li>' % (E(q), E(TITLE.get(k, k)), E(first_contact(k))) for q, k in c['questions'])
    their = ''.join('<li>%s</li>' % E(x) for x in c['their_side'])
    more = ''.join('<li>%s</li>' % src(k) for k in c['links'] if k in D.L)
    # records request letter, prefilled
    by = {}
    for a, k in c['records']: by.setdefault(k, []).append(a)
    letters = ''
    for k, items in by.items():
        to = email_of(k)
        subj = 'Maryland Public Information Act request: records about %s' % re.sub(r'\s*\(.*?\)','',c['who']).split(';')[0].replace('Payee: ','').strip()
        bodytxt = ('Dear Custodian of Records,\n\nUnder the Maryland Public Information Act, General Provisions Article Section 4-101 and following, I request copies of these public records:\n'
                   + ''.join('%d. %s\n' % (n, x) for n, x in enumerate(items, 1))
                   + '\nTime period: July 1, 2023 to the present.\n\nI request a fee waiver under Section 4-206(e). These records concern how public money was awarded and spent, and I will share them with the public at no charge. If fees will exceed $50, please tell me first.\n\n'
                   'If you withhold any record or part of one, please identify it, cite the exemption, and release every part that can be separated. If your office does not hold a record, please tell me which agency does. Electronic copies by email are preferred.\n\nThank you,\n[Your name]')
        mailto = 'mailto:%s?subject=%s&body=%s' % (to, quote(subj), quote(bodytxt)) if to else ''
        letters += '''<div class="letter"><h4>To: %s</h4><p class="small">%s</p><pre id="L-%s-%s">%s</pre>
<div class="lbtns"><button class="btn btn-dark copy" data-target="L-%s-%s">Copy the letter</button>%s</div></div>''' % (
            E(TITLE.get(k, k)), E(contact(k)), c['id'], k, E('Subject: ' + subj + '\n\n' + bodytxt), c['id'], k,
            ('<a class="btn btn-ghost-dark" href="%s">Open in my email</a>' % E(mailto)) if mailto else '')
    cv = K.case_votes(c['id'])
    vsec = ('<section id="votes"><h2>The votes</h2><p class="small">Who asked for it, who moved it and how every member voted. A yes vote is not wrongdoing.</p>%s</section>' % ''.join(vote_block(v) for v in cv)) if cv else '<section id="votes"><h2>The votes</h2><p>We found no separate Council vote on these specific payments. They came out of grant budgets the Council approves each year.</p></section>'
    toc = ([('map', 'Follow the money')] if c['id'] in F.MAP else []) + [('show', 'What the records show')] + ([('timeline', 'Timeline')] if c['id'] in F.TL else []) + ([('recon', 'The money, year by year')] if c['id'] in RC.R else []) + [('votes', 'The votes'), ('flags', 'Red flags'), ('rules', 'Rules that apply'), ('know', 'How we would know'),
           ('records', 'Records that would settle it'), ('questions', 'Open questions'), ('theirs', 'Their side'), ('act', 'What you can do')]
    tochtml = ''.join('<li><a href="#%s">%s</a></li>' % (a, t) for a, t in toc)
    body = '''
<section class="hero hero-sm hero-case"><div class="wrap">
<p class="kick">Case %s &middot; %s</p><h1>%s</h1>
<p class="who"><b>Who:</b> %s</p>%s
<div class="bignum"><span class="n">%s</span> %s<p class="small">%s</p></div>
<p class="lead"><b>Why it matters to residents:</b> %s</p>
<div class="herobtns"><a class="btn btn-gold" href="#act">What can I do?</a><button class="btn btn-ghost share" data-title="%s">Share this case</button></div>
</div></section>
<div class="wrap">%s</div>
<div class="wrap casegrid">
<aside class="toc" aria-label="On this page"><p class="kick">On this page</p><ol>%s</ol>
<p class="small">Open since: <b>%s</b></p></aside>
<div class="casebody">
<div class="openbox" role="note"><p class="obh">Status: OPEN. Not cleared.</p><p>Nothing here is treated as fine until paperwork proves it: a spending audit, a grant report, a court, an auditor or a news report that settles it. This is public now. Residents, reporters, Council members and the County Auditor can all ask for these records. <a href="#act">What you can do</a></p></div>
<section id="show"><h2>What the records show</h2><ul class="ver">%s</ul>%s</section>
%s%s
<section id="flags"><h2>Red flags</h2><p class="small">A red flag is a reason to ask, not a finding.</p>%s</section>
<section id="rules"><h2>The rules that apply</h2><ul class="list">%s</ul><p class="small">General information, not legal advice. Read the source.</p></section>
<section id="know"><h2>How we would know</h2><div class="know"><div class="ok"><h3>If the money was handled right, these records exist</h3><ul>%s</ul></div>
<div class="bad"><h3>Signs of waste, mismanagement or fraud</h3><ul>%s</ul></div></div>
<p class="small">Who decides: an auditor, prosecutor, court or ethics board. This site does not.</p></section>
<section id="records"><h2>Records that would settle it</h2><div class="tablewrap"><table><thead><tr><th scope="col">Record</th><th scope="col">Who holds it</th><th scope="col">Contact</th></tr></thead><tbody>%s</tbody></table></div></section>
<section id="questions"><h2>Questions that need answers</h2><ol class="qs">%s</ol></section>
<section id="theirs"><h2>Their side</h2><ul class="list">%s</ul></section>
<section id="act" class="act"><h2>What you can do</h2>
<ol class="actsteps"><li><b>Read one source yourself.</b> Open any linked record above and check the number.</li>
<li><b>Ask one question.</b> Pick a question above and send it to the office listed. Reporters: that first call is yours.</li>
<li><b>Request the records.</b> Use the ready letter below, in your own name. Save the date you sent it. The answer is due in 30 days.</li>
<li><b>Share this case</b> with someone in Prince George's County.</li></ol>
%s
<p class="small">Day 10 (working days): the agency should tell you if it needs more time. Day 30: the answer is due. Day 45 with no answer: contact Maryland's Public Access Ombudsman, free, 410-576-6560.</p>
</section>
%s
<nav class="pn" aria-label="Other cases">%s%s</nav>
</div></div>''' % (c['id'], E(POT[c['id']]), E(c['title']), E(c['who']), district_chip(CASE_DISTRICT.get(c['id'])) + ('<p class="ochips"><span>Offices involved:</span> %s</p>' % ' '.join('<a href="/pg-county/offices/#%s">%s</a>' % (k, E(n)) for k, n in O.case_offices(c['id']))), money(c['dollars']), tag(c['dollars_label']), E(c['dollars_note']), E(c['hit']), E(c['title']),
                    map_html(c['id']), tochtml, SINCE[c['id']], ver, extra, timeline_html(c['id']) + recon_html(c['id']), vsec, flags, rules, right, wrong, recs, qs, their, letters,
                    ('<section><h2>More documents for this case</h2><ul class="list">%s</ul></section>' % more) if more else '',
                    ('<a href="/pg-county/%s/"><small>Previous</small>%s %s</a>' % (prev['slug'], prev['id'], E(prev['title']))) if prev else '<span></span>',
                    ('<a class="nx" href="/pg-county/%s/"><small>Next</small>%s %s</a>' % (nxt['slug'], nxt['id'], E(nxt['title']))) if nxt else '<span></span>')
    path = '/pg-county/%s/' % c['slug']
    write(path, page(path, c['id'] + ': ' + c['title'], body, c['hit'], [('Home', '/'), ("Prince George's County", '/pg-county/'), (c['id'], None)], '/pg-county/'))


def payrows(cid):
    return [r for r in csv.DictReader(open(os.path.join(HERE, 'data', 'payments.csv'))) if r['case'] == cid]

def recon_html(cid):
    rc = RC.R.get(cid)
    if not rc: return ''
    def cell(j, x):
        if x: return '<td>%s</td>' % E(x)
        return '<td><span class="dim">none found</span></td>' if j in (1, 2) else '<td></td>'
    rows = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (E(r[0]), ''.join(cell(j, x) for j, x in enumerate(r[1:], 1))) for r in rc['rows'])
    pr = payrows(cid)
    dl = ''
    if pr:
        tot = sum(float(r['amount']) for r in pr)
        dl = ('<p class="dlrow"><a class="btn btn-dark" href="/files/payments-%s.csv" download>Download the %d payment rows (CSV)</a> '
              '<span class="small">Rows add up to %s %s. Each row is copied from county payment data and names the dataset it came from.</span></p>') % (cid, len(pr), E('${:,.2f}'.format(tot)), tag('M'))
    head = ''.join('<th scope="col">%s</th>' % E(h) for h in RC.COLS)
    return ('<section id="recon"><h2>The money, year by year</h2>'
            '<p class="small">Planned is not paid. Paid is not proven spent. "None found" means we found no public record for that box. Totals and differences are our math.</p>'
            '<div class="tablewrap"><table class="recon"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>%s'
            '<p class="small">Sources: %s</p></section>') % (head, rows, dl, ' '.join(src(r) for r in rc['refs']))

from urllib.parse import quote

# ------------------------------------------------------------------ learn / act / about / download
def learn():
    labs = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (tag(k), E(v[2])) for k, v in LAB.items())
    law = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (E(a), E(b), src(k) if k else 'Maryland Code / Council records') for a, b, k in LAW)
    rep = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in REPORT)
    pots = ''.join('<h3>%s</h3><p>%s</p>' % (E(t), E(d)) for t, d in POTS)
    body = '''<section class="hero hero-sm"><div class="wrap"><p class="kick">Learn</p><h1>How to read a case, and how county money moves</h1>
<p class="lead">You do not need to be an auditor. You need the records, a calculator and the right question.</p></div></section>
<div class="wrap prose">
<h2 id="labels">What the labels mean</h2><div class="tablewrap"><table><tbody>%s</tbody></table></div>
<h2>Four rules for using this site</h2><ul class="list">
<li><b>Questions, not accusations.</b> A red flag is a reason to ask, not a finding.</li>
<li><b>Cite the document, not this site.</b> Every source links to the original record. Open it and quote it.</li>
<li><b>Check the date.</b> Facts are current as of %s. Records change.</li>
<li><b>Ask the people named.</b> Each case lists who to ask and how to reach them.</li></ul>
<h2 id="money">How county money moves</h2>%s
<h2 id="law">Law library</h2><p class="small">General information, not legal advice. Read the source.</p><div class="tablewrap"><table><thead><tr><th scope="col">Law</th><th scope="col">What it says</th><th scope="col">Source</th></tr></thead><tbody>%s</tbody></table></div>
<h2 id="report">Where to report</h2><div class="tablewrap"><table><thead><tr><th scope="col">Office</th><th scope="col">What it handles</th><th scope="col">Contact</th></tr></thead><tbody>%s</tbody></table></div>
</div>''' % (labs, E(D.AS_OF), pots, law, rep)
    write('/learn/', page('/learn/', 'Learn', body, 'How to read a Maryland Watch case, how county money moves, and the laws that apply.', [('Home', '/'), ('Learn', None)], '/learn/'))


def act():
    offices = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (E(TITLE.get(k, D.C[k][0])), E(D.C[k][1])) for k in ['council', 'law', 'finance', 'omb', 'health', 'housing', 'mncppc', 'ethics', 'portal'])
    tpl = ('Subject: Maryland Public Information Act request: [records], [time period]\n\nDear Custodian of Records,\n\n'
           'Under the Maryland Public Information Act, General Provisions Article Section 4-101 and following, I request copies of these public records:\n'
           '1. [Record from the case page]\n2. [Record]\n\nTime period: [start date] to the present.\n\n'
           'I request a fee waiver under Section 4-206(e). These records concern how public money was awarded and spent, and I will share them with the public at no charge. If fees will exceed $50, please tell me first.\n\n'
           'If you withhold any record or part of one, please identify it, cite the exemption, and release every part that can be separated. If your office does not hold a record, please tell me which agency does. Electronic copies by email are preferred.\n\nThank you,\n[Your name]\n[Email]')
    body = '''<section class="hero hero-sm"><div class="wrap"><p class="kick">Take action</p><h1>You don't need permission to ask for public records.</h1>
<p class="lead">Every case page has a ready letter for its records. Here is the general version, the deadlines and where to send it.</p></div></section>
<div class="wrap prose">
<h2>1. Request the records</h2><p>Anyone can send this. Use your own name. Keep a copy and note the date you sent it.</p>
<div class="letter"><pre id="L-gen">%s</pre><div class="lbtns"><button class="btn btn-dark copy" data-target="L-gen">Copy the letter</button></div></div>
<h2>2. Track the clock</h2><ol class="timeline"><li><b>Day 10 (working days)</b> The agency should tell you if it needs more time.</li>
<li><b>Day 30</b> The answer is due. No answer? Send a short follow-up citing your original date.</li>
<li><b>Day 45</b> Still nothing? Contact Maryland's Public Access Ombudsman, free: 410-576-6560, <a href="https://piaombuds.maryland.gov/" target="_blank" rel="noopener noreferrer">piaombuds.maryland.gov</a>.</li></ol>
<h2>3. Where to send it</h2><div class="tablewrap"><table><thead><tr><th scope="col">Office</th><th scope="col">Contact</th></tr></thead><tbody>%s</tbody></table></div>
<h2 id="volunteer">4. Help build your county's file</h2>
<p>Maryland Watch grows one county at a time. If you live in Maryland and want to help track your county's money, email <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a> with your ZIP code.</p>
<h2>5. Send us what you get</h2><p>Got records back? Send them to <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a> so the next version of the case file can include them.</p>
</div>''' % (E(tpl), offices)
    write('/act/', page('/act/', 'Take action', body, 'Request public records about county money in Maryland: the letter, the deadlines and where to send it.', [('Home', '/'), ('Take action', None)], '/act/'))


def about():
    body = '''<section class="hero hero-sm"><div class="wrap"><p class="kick">About</p><h1>Our job is public oversight.</h1></div></section>
<div class="wrap prose">
<p class="lead">We help the County Council, the County Executive and county agencies strengthen how public money is awarded, tracked and reported. We do it by asking for the records and sharing what we find.</p>
<h2>How we work</h2><ul class="list">
<li>Every claim is tied to a public record and labeled.</li>
<li>Allegations stay allegations. We never call a named person corrupt or criminal unless a court, prosecutor, auditor or ethics board found it.</li>
<li>Every case includes their side.</li>
<li>Nothing is closed until paperwork proves it. A promise is not a fix.</li>
<li>Every claim comes from a public record, a named news report or our own math, and links to its source.</li>
<li>Maryland Watch does not endorse candidates.</li></ul>
<h2>Versions</h2><p>The downloadable case file is fixed once released. Corrections and new records go into the next version, with a list of what changed.</p>
<h2>Who we are</h2><p>Maryland Watch was started by Lawrence Totimeh (Agent Kodak), a U.S. Army combat veteran and civic educator in Prince George's County. The PG County Watch Division is its first county team.</p>
<h2>Contact</h2><p>Corrections, records and questions: <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a></p>
</div>'''
    write('/about/', page('/about/', 'About', body, 'Maryland Watch is a public oversight project tracking county money across Maryland.', [('Home', '/'), ('About', None)], '/about/'))


def offices_page():
    allo = O.offices()
    order = sorted(allo.items(), key=lambda kv: (-len(kv[1]['cases']), kv[1]['name']))
    cards = ''
    for k, o in order:
        cl = ''.join('<li><a href="/pg-county/%s/">%s</a> %s</li>' % (c['slug'], c['id'], E(c['title'])) for c in sorted(o['cases'].values(), key=lambda c: c['id']))
        named = ''.join('<li><b>%s:</b> %s</li>' % (cid, E(t)) for cid, t in o.get('named', []))
        recs = ''.join('<li><b>%s:</b> %s</li>' % (cid, E(r)) for cid, r in o['records'])
        qs = ''.join('<li><b>%s:</b> %s</li>' % (cid, E(q)) for cid, q in o['questions'])
        cards += """<article class="ocard" id="%s" data-text="%s"><h3>%s</h3>
<p class="onums"><span><b>%d</b> cases</span><span><b>%d</b> records it holds</span><span><b>%d</b> open questions</span></p>
<h4>Connected cases</h4><ul>%s</ul>%s%s%s
<p class="small"><b>Contact:</b> %s</p></article>""" % (k, E((o['name'] + ' ' + ' '.join(c['title'] for c in o['cases'].values())).lower()), E(o['name']),
            len(o['cases']), len(o['records']), len(o['questions']), cl,
            ('<h4>What the records show about this office</h4><ul>%s</ul>' % named) if named else '',
            ('<details><summary>Records this office holds (%d)</summary><ul>%s</ul></details>' % (len(o['records']), recs)) if recs else '',
            ('<details><summary>Questions for this office (%d)</summary><ul>%s</ul></details>' % (len(o['questions']), qs)) if qs else '',
            E(o['contact']))
    jump = ''.join('<a class="chip" href="#%s">%s</a>' % (k, E(o['name'])) for k, o in order)
    body = """<section class="hero hero-sm"><div class="wrap"><p class="kick">For public employees and residents</p><h1>County offices in these cases</h1>
<p class="lead">Every county office tied to a case: the cases it touches, the records it holds that would settle them, and the questions waiting on it. If you work in one of these offices, this is what the public is asking your office for.</p></div></section>
<div class="wrap">
<div class="filters"><label for="oq">Find an office or case</label><input id="oq" type="search" placeholder="Office name or topic" autocomplete="off"></div>
<div class="chips ojump">%s</div>
<div class="ogrid">%s</div>
<p class="small">Being listed here is not a finding against an office. It means a public record ties the office to the money, or the office holds records that would answer the open questions.</p>
</div>""" % (jump, cards)
    write('/pg-county/offices/', page('/pg-county/offices/', "County offices in these cases", body, "Every Prince George's County office connected to these cases: records it holds and questions waiting on it.",
                                      [('Home', '/'), ("Prince George's County", '/pg-county/'), ('Offices', None)], '/pg-county/offices/'))


def council_page():
    def card(m):
        key, name, seat, dist, status, note, url, comm = m
        rec, led = K.member_record(key)
        voted = sum(rec.values())
        bar = ''.join('<span class="seg seg-%s f%d" title="%s: %d"></span>' % (VCLS[x], min(rec[x], 60), x, rec[x]) for x in ('Aye', 'Nay', 'Abstain', 'Absent') if rec[x])
        nums = ' '.join('<span class="n-%s"><b>%d</b> %s</span>' % (VCLS[x], rec[x], x.lower()) for x in ('Aye', 'Nay', 'Abstain', 'Absent'))
        comm_h = ('<p class="comm"><b>Covers:</b> %s</p>' % E(', '.join(comm))) if comm else ('<p class="comm small">Communities not listed on the Council\'s page for this district.</p>' if status == 'current' else '')
        ledh = ''.join('<li><a href="/pg-county/%s/#votes">%s</a>: %s</li>' % (next(c['slug'] for c in D.CASES if c['id'] == v['cases'][0]), v['file'], ', '.join(r)) for v, r in led)
        votes_h = ('<div class="rec"><p class="small">On the %d key votes in these cases (%d while in office):</p><div class="bar">%s</div><p class="nums">%s</p></div>' % (len(K.VOTES), voted, bar, nums)) if voted else '<p class="small">Not on the Council for these key votes.</p>'
        return """<article class="mcard" id="%s"><div class="mtop">%s<div><p class="seat">%s%s</p><h3>%s</h3>%s</div></div>%s%s%s%s</article>""" % (
            key, face(key, 'lg'), E(seat), ' <span class="former">Former</span>' if status == 'former' else '', ('<a href="%s" target="_blank" rel="noopener noreferrer">%s<span class="vh"> (official Council page)</span></a>' % (url, E(name))) if url else E(name),
            ('<p class="small">%s</p>' % E(note)) if note else '', comm_h, votes_h,
            ('<div class="led"><p><b>Led or moved:</b></p><ul>%s</ul></div>' % ledh) if ledh else '',
            ('<p class="small"><a href="%s" target="_blank" rel="noopener noreferrer">Council page</a> &middot; Photo: pgccouncil.us</p>' % url) if url else ('<p class="small">Photo: pgccouncil.us</p>' if key in K.PHOTO else ''))
    cur = [m for m in K.MEMBERS if m[4] == 'current']
    old = [m for m in K.MEMBERS if m[4] == 'former']
    head = ''.join('<th scope="col"><a href="/pg-county/%s/#votes">%s</a><small>%s</small></th>' % (next(c['slug'] for c in D.CASES if c['id'] == v['cases'][0]), v['file'], E(v['label'])) for v in K.VOTES)
    def row(m):
        cells = ''
        for v in K.VOTES:
            r = v['roll'].get(m[0])
            role = ' lead' if m[0] in (v['mover'], v['requester']) else ''
            cells += ('<td class="c c-%s%s" title="%s">%s%s</td>' % (VCLS[r], role, r, {'Aye': 'Yes', 'Nay': 'No', 'Abstain': 'Abst.', 'Absent': 'Absent'}[r], ' *' if role else '')) if r else '<td class="c c-na">&middot;</td>'
        return '<tr><th scope="row"><a href="#%s">%s</a><small>%s%s</small></th>%s</tr>' % (m[0], E(m[1]), E(m[2]), ', former' if m[4] == 'former' else '', cells)
    body = """<section class="hero hero-sm"><div class="wrap"><p class="kick">Prince George's County</p><h1>The County Council</h1>
<p class="lead">Eleven members: nine districts and two at-large seats. See who represents your area, who asked for the money moves in these cases, who moved them and how every member voted.</p></div></section>
<div class="wrap">
<nav class="jump" aria-label="Members"><p class="small">Jump to a member</p><div class="jumprow">%s</div></nav>
<h2>Current members</h2><div class="mgrid">%s</div>
<h2>Former members</h2><p class="small">Members who voted on the decisions in these cases and have since left the Council.</p><div class="mgrid">%s</div>
<h2 id="matrix">Who voted how</h2>
<p>Every key vote in these cases, final roll call. <b>*</b> means the member requested or moved it. A yes vote is not wrongdoing. A dot means the member was not on the Council for that vote.</p>
<div class="tablewrap matrix"><table><thead><tr><th scope="col">Member</th>%s</tr></thead><tbody>%s%s</tbody></table></div>
<p class="small">Source: <a href="%s" target="_blank" rel="noopener noreferrer">Prince George's County Legistar</a> roll calls (final adoption or enactment). Districts and communities: each member's page on <a href="%s" target="_blank" rel="noopener noreferrer">pgccouncil.us</a>. Photos: pgccouncil.us.</p>
</div>""" % (''.join('<a href="#%s">%s</a>' % (m[0], face(m[0])) for m in K.MEMBERS), ''.join(card(m) for m in cur), ''.join(card(m) for m in old),
             head, ''.join(row(m) for m in cur), ''.join(row(m) for m in old), K.LEGISTAR, K.COUNCIL_SRC)
    write('/pg-county/council/', page('/pg-county/council/', "Prince George's County Council", body, "Every Prince George's County Council member, the communities they represent, and how they voted on the money in these cases.",
                                      [('Home', '/'), ("Prince George's County", '/pg-county/'), ('Council', None)], '/pg-county/council/'))


def kids_money():
    import kids as K
    def ks(k):
        t, u = K.L[k]
        return '<a class="src" href="%s" target="_blank" rel="noopener noreferrer">%s<span class="vh"> (opens source)</span></a>' % (E(u), E(t))
    story = ''.join('<p>%s</p>' % E(p) for p in K.STORY)
    tl = ''.join('<li><span class="tdate">%s</span><div>%s %s <span class="srcs">%s</span></div></li>' % (E(d), tag(l), E(t), ' '.join(ks(r) for r in refs)) for d, t, l, refs in K.TL)
    tl += ('<li class="topen tnow"><span class="tdate">Now: open</span><div><b>This timeline is not complete.</b> Still waiting on the county\'s math, a legal opinion on the 2015 law and the grant paperwork. '
           'Until that paperwork is public, this case is not cleared. <a href="#records">Records that would settle it</a></div></li>')
    money_rows = ''.join('<tr><th scope="row">%s</th><td><b>%s</b></td><td>%s %s <span class="srcs">%s</span></td></tr>' % (E(a), E(b), tag(l), E(n), ' '.join(ks(r) for r in refs)) for a, b, n, l, refs in K.MONEY)
    who = ''.join('<div class="flag"><h3>%s</h3><p><b>%s</b></p><ul class="list">%s</ul><p class="srcs">%s</p></div>' % (E(a), E(b), ''.join('<li>%s</li>' % E(x) for x in items), ' '.join(ks(r) for r in refs)) for a, b, items, refs in K.WHO)
    recs = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (E(a), E(b)) for a, b in K.RECORDS)
    qs = ''.join('<li>%s</li>' % E(q) for q in K.QUESTIONS)
    their = ''.join('<li>%s %s <span class="srcs">%s</span></li>' % (tag(l), E(t), ' '.join(ks(r) for r in refs)) for l, t, refs in K.THEIRS)
    letters = ''
    for k, idx in K.ASK.items():
        to = email_of(k)
        subj = 'Maryland Public Information Act request: casino money and school funding'
        bodytxt = ('Dear Custodian of Records,\n\nUnder the Maryland Public Information Act, General Provisions Article Section 4-101 and following, I request copies of these public records:\n'
                   + ''.join('%d. %s\n' % (n, K.RECORDS[i][0]) for n, i in enumerate(idx, 1))
                   + '\nTime period: July 1, 2023 to the present, unless the item says otherwise.\n\nI request a fee waiver under Section 4-206(e). These records concern how public money for schools was counted and spent, and I will share them with the public at no charge. If fees will exceed $50, please tell me first.\n\n'
                   'If you withhold any record or part of one, please identify it, cite the exemption, and release every part that can be separated. If your office does not hold a record, please tell me which agency does. Electronic copies by email are preferred.\n\nThank you,\n[Your name]')
        mailto = 'mailto:%s?subject=%s&body=%s' % (to, quote(subj), quote(bodytxt)) if to else ''
        letters += '''<div class="letter"><h4>To: %s</h4><p class="small">%s</p><pre id="L-KM-%s">%s</pre>
<div class="lbtns"><button class="btn btn-dark copy" data-target="L-KM-%s">Copy the letter</button>%s</div></div>''' % (
            E(TITLE.get(k, k)), E(contact(k)), k, E('Subject: ' + subj + '\n\n' + bodytxt), k,
            ('<a class="btn btn-ghost-dark" href="%s">Open in my email</a>' % E(mailto)) if mailto else '')
    toc = [('story', 'The story'), ('timeline', 'Timeline'), ('money', 'The money'), ('who', 'Who did what'), ('rules', 'The rules that apply'), ('records', 'Records that would settle it'), ('questions', 'Open questions'), ('theirs', 'Their side'), ('fixes', 'Five fixes'), ('act', 'What you can do')]
    tochtml = ''.join('<li><a href="#%s">%s</a></li>' % (a, t) for a, t in toc)
    body = """
<section class="hero hero-sm hero-case"><div class="wrap">
<p class="kick">Prince George's County &middot; Schools</p><h1>What happened to the kids' money for school?</h1>
<p class="who"><b>Who:</b> Board of Education, County Council, County Executive, State of Maryland</p>
<div class="bignum"><span class="n">$292 million</span> %s<p class="small">School system savings spent in two years. Cuts are coming. The casino is still paying.</p></div>
<p class="lead"><b>Why it matters to residents:</b> The county's own law says casino money must add to what schools get. The county's own books count it inside the legal minimum.</p>
<div class="herobtns"><a class="btn btn-gold" href="#act">What can I do?</a><button class="btn btn-ghost share" data-title="What happened to the kids' money for school?">Share this page</button></div>
</div></section>
<div class="wrap"><section id="story" class="storybox"><h2>The story, in plain words</h2>%s</section></div>
<div class="wrap casegrid">
<aside class="toc" aria-label="On this page"><p class="kick">On this page</p><ol>%s</ol>
<p class="small">Open since: <b>Dec. 17, 2026</b></p></aside>
<div class="casebody">
<div class="openbox" role="note"><p class="obh">Status: OPEN. Not cleared.</p><p>Nothing here is treated as fine until paperwork proves it. No court, auditor or ethics board has ruled on how the county counts casino money. Residents, reporters, Council members and the County Auditor can all ask for these records. <a href="#act">What you can do</a></p></div>
<section id="timeline"><h2>Timeline</h2><p class="small">Every timeline stays open until the paperwork is public.</p><ol class="tline">%s</ol></section>
<section id="money"><h2>The money</h2><div class="tablewrap"><table class="moneyt"><thead><tr><th scope="col">What</th><th scope="col">Amount</th><th scope="col">Detail and source</th></tr></thead><tbody>%s</tbody></table></div></section>
<section id="who"><h2>Who did what</h2><p class="small">Each office is listed with what the records show, and nothing more.</p>%s</section>
<section id="rules"><h2>The rules that apply</h2><ul class="list">
<li><b>County law, CB-33-2015, Section 2.</b> Casino money reserved for education "shall be used to supplement, not supplant, other county general fund revenue already allocated" to the schools, the community college and the library. %s</li>
<li><b>County Code Sec. 10-309.01, as amended by CB-032-2024.</b> Half of annual local gaming revenue, up to $25 million, for "education purposes and support for senior citizens." %s</li>
<li><b>Maryland Education Article Sec. 5-235.</b> The county must fund schools at least at the Maintenance of Effort level. The state's report shows the county met it. %s</li>
<li><b>Maryland Constitution, Article XIX, as amended in 2018.</b> State casino money for schools must add to school funding. This applies to the state budget. %s</li>
</ul><p class="small">General information, not legal advice. Read the source. We have not confirmed whether Section 2 of the 2015 law is still in force after later amendments.</p></section>
<section id="records"><h2>Records that would settle it</h2><div class="tablewrap"><table><thead><tr><th scope="col">Record</th><th scope="col">Who holds it</th></tr></thead><tbody>%s</tbody></table></div></section>
<section id="questions"><h2>Questions that need answers</h2><ol class="qs">%s</ol></section>
<section id="theirs"><h2>Their side</h2><ul class="list">%s</ul><p class="small">These are public servants. The answers are theirs to give, on the record, to the people who pay for the schools. When they put one on the record, it goes here.</p></section>
<section id="fixes"><h2>Five fixes</h2><p class="small">These are Maryland Watch recommendations, not findings.</p><ol class="qs">
<li>Casino money on top of the legal minimum, shown in the county budget every year.</li>
<li>No cooperative or sole source school contract without a written price check, posted online.</li>
<li>Papers given to the school board must show the fees, the revenue split and any audit finding.</li>
<li>Every school contract over $100,000 posted online.</li>
<li>Every vote recorded by name in the minutes.</li></ol></section>
<section id="act" class="act"><h2>What you can do</h2>
<ol class="actsteps"><li><b>Read one source yourself.</b> Open any linked record above and check the number.</li>
<li><b>Call the County Council</b> at <a href="tel:+13019523700">301-952-3700</a> and ask one question: is casino money on top of the legal minimum, or inside it?</li>
<li><b>Request the records from the county.</b> Use a ready letter below, in your own name. It goes straight to the county office that holds the records. The answer is due in 30 days.</li>
<li><b>Take it higher.</b><ul class="list">
<li>Maryland Attorney General: <a href="tel:+14105766300">410-576-6300</a>, or toll free <a href="tel:+18887430023">1-888-743-0023</a>.</li>
<li>Governor of Maryland: <a href="tel:+14109743901">410-974-3901</a>, or toll free <a href="tel:+18008118336">800-811-8336</a>.</li>
<li>Misuse of state money: Maryland Office of Legislative Audits fraud hotline, 1-877-FRAUD-11.</li>
<li>Misconduct by public officials: Maryland Office of the State Prosecutor, osp.maryland.gov.</li></ul></li>
<li><b>Share this page</b> with a teacher or a parent in Prince George's County.</li></ol>
%s
<p class="small">Day 10 (working days): the agency should tell you if it needs more time. Day 30: the answer is due. Day 45 with no answer: contact Maryland's Public Access Ombudsman, free, 410-576-6560.</p></section>
<section><h2>Related cases</h2><ul class="list"><li><a href="/pg-county/schools/">PGCPS: what the auditors already found</a></li><li><a href="/pg-county/second-district-cdc/">Second District CDC and casino local impact money</a></li><li><a href="/pg-county/cr-060-victory-church/">CR-060: $4 million in casino money</a></li><li><a href="/pg-county/joans-house/">Joan's House</a></li><li><a href="/pg-county/council/">County Council: seats and key votes</a></li></ul></section>
</div></div>
<div class="actbar" role="region" aria-label="Take action"><a class="btn btn-gold" href="tel:+13019523700">Call the Council</a><button class="btn btn-ghost share" data-title="What happened to the kids' money for school?">Share</button></div>""" % (tag('M'), story, tochtml, tl, money_rows, who, ks('cb33'), ks('cb32'), ks('moe25'), ks('q1'), recs, qs, their, letters)
    path = '/pg-county/kids-money/'
    write(path, page(path, "What happened to the kids' money for school?", body, "The county's own law says casino money must add to what schools get. Its own books count it inside the legal minimum.", [('Home', '/'), ("Prince George's County", '/pg-county/'), ('PGCPS', '/pg-county/schools/'), ("The kids' money", None)], '/pg-county/schools/', og='kids-money'))


def schools_page():
    import schools as S
    def ks(k):
        t, u = S.L[k]
        return '<a class="src" href="%s" target="_blank" rel="noopener noreferrer">%s<span class="vh"> (opens source)</span></a>' % (E(u), E(t))
    secs = ''
    n = 0
    for gid, head, intro, flags in S.GROUPS:
        cards = ''
        for title, amt, lab, shows, theirs, close, refs in flags:
            n += 1
            cards += """<div class="flag"><h3>%s</h3><p class="famt">%s %s</p><ul class="list">%s</ul>
<p><b>Their side:</b> %s</p><p><b>What would close it:</b> %s</p><p class="statusline">Status: OPEN. Not cleared.</p><p class="srcs">%s</p></div>""" % (
                E(title), E(amt), tag(lab), ''.join('<li>%s</li>' % E(x) for x in shows), E(theirs), E(close), ' '.join(ks(r) for r in refs))
        secs += '<section id="%s"><h2>%s</h2><p class="small">%s</p>%s</section>' % (gid, E(head), E(intro), cards)
    toc = [(g[0], g[1]) for g in S.GROUPS] + [('pattern', 'The pattern'), ('act', 'What you can do')]
    tochtml = ''.join('<li><a href="#%s">%s</a></li>' % (a, E(t)) for a, t in toc)
    body = """
<section class="hero hero-sm hero-case"><div class="wrap">
<p class="kick">Prince George's County &middot; Schools</p><h1>PGCPS: what the auditors already found</h1>
<p class="who"><b>Who:</b> Prince George's County Public Schools and the Board of Education</p>
<div class="bignum"><span class="n">%d red flags</span> %s<p class="small">Each one comes from a state audit, an Inspector General report or the school system's own books. Every one is still open.</p></div>
<p class="lead"><b>Why it matters to residents:</b> The school system spent $292 million of its savings in two years and is cutting. The same weak spots in how it buys and checks spending have been written up again and again.</p>
<div class="herobtns"><a class="btn btn-gold" href="#act">What can I do?</a><button class="btn btn-ghost share" data-title="PGCPS: what the auditors already found">Share this page</button></div>
</div></section>
<div class="wrap"><a class="kidsban" href="/pg-county/kids-money/"><span class="kick">Start here</span><b>What happened to the kids' money for school?</b><span>The casino money, the county and the legal minimum, in plain words.</span></a></div>
<div class="wrap casegrid">
<aside class="toc" aria-label="On this page"><p class="kick">On this page</p><ol>%s</ol>
<p class="small">Open since: <b>Dec. 17, 2026</b></p></aside>
<div class="casebody" data-acc-open="View PGCPS red flags" data-acc-close="Hide PGCPS red flags">
<div class="openbox" role="note"><p class="obh">Status: OPEN. Not cleared.</p><p>A finding by an auditor or an Inspector General is their finding. It is not a criminal charge, and nobody named or unnamed here is accused of a crime. Each item stays open until the paperwork that closes it is public.</p></div>
%s
<section id="pattern"><h2>The pattern</h2><p>Three official sources, at three different times, describe the same weak spots.</p><ol class="qs">%s</ol>
<p><b>What we can say:</b> the same control gap shows up in the auditor's findings, the Inspector General's cases and a current Board vote.</p>
<p><b>What we cannot say:</b> that any person acted corruptly, that any contract is void, or that these flags caused the deficit.</p></section>
<section id="act" class="act"><h2>What you can do</h2>
<ol class="actsteps"><li><b>Read one source yourself.</b> Open any linked report above and check the number.</li>
<li><b>Speak at a Board of Education meeting.</b> Ask one question from this page and ask for the answer in writing.</li>
<li><b>Report what you know.</b> Maryland Inspector General for Education: oige.maryland.gov. Maryland Office of Legislative Audits fraud hotline: 1-877-FRAUD-11.</li>
<li><b>Take it higher.</b> Maryland Attorney General: <a href="tel:+14105766300">410-576-6300</a>. Governor of Maryland: <a href="tel:+14109743901">410-974-3901</a>.</li>
<li><b>Share this page</b> with a teacher or a parent in Prince George's County.</li></ol></section>
</div></div>""" % (n, tag('V'), tochtml, secs, ''.join('<li>%s</li>' % E(x) for x in S.PATTERN))
    path = '/pg-county/schools/'
    write(path, page(path, 'PGCPS: what the auditors already found', body, "Red flags in Prince George's County Public Schools spending, each from a state audit, an Inspector General report or the school system's own books.", [('Home', '/'), ("Prince George's County", '/pg-county/'), ('PGCPS', None)], '/pg-county/schools/'))


def notfound():
    body = '<section class="hero hero-sm"><div class="wrap"><h1>Page not found</h1><p class="lead">That page moved or never existed.</p><a class="btn btn-gold" href="/">Go to the home page</a></div></section>'
    write('/404.html', page('/404.html', 'Page not found', body))


def assets():
    os.makedirs(OUT + '/assets', exist_ok=True)
    os.makedirs(OUT + '/files', exist_ok=True)
    os.makedirs(OUT + '/assets/council', exist_ok=True)
    for f in os.listdir(os.path.join(HERE, 'photos')): shutil.copy(os.path.join(HERE, 'photos', f), OUT + '/assets/council/' + f)
    shutil.copytree(os.path.join(HERE, 'og'), OUT + '/assets/og')
    shutil.copy(os.path.join(HERE, 'site.css'), OUT + '/assets/site.css')
    shutil.copy(os.path.join(HERE, 'site.js'), OUT + '/assets/site.js')
    shutil.copy(os.path.join(HERE, 'anton-latin-400-normal.woff'), OUT + '/assets/anton.woff')
    open(OUT + '/assets/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#111"/><rect x="5" y="5" width="11" height="11" fill="#F2B705"/><rect x="16" y="5" width="11" height="11" fill="#C8102E"/><rect x="5" y="16" width="11" height="11" fill="#C8102E"/><rect x="16" y="16" width="11" height="11" fill="#F2B705"/></svg>')
    if os.path.exists(PDF_SRC): shutil.copy(PDF_SRC, OUT + '/files/' + PDF_NAME)
    urls = ['/', '/pg-county/', '/pg-county/schools/', '/pg-county/kids-money/', '/pg-county/council/', '/pg-county/offices/', '/learn/', '/act/', '/about/'] + ['/pg-county/%s/' % c['slug'] for c in D.CASES]
    open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>%s%s</loc></url>' % (SITE, u) for u in urls) + '</urlset>')
    open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    open(OUT + '/CNAME', 'w').write('marylandwatch.org\n')
    open(OUT + '/.nojekyll', 'w').write('')
    os.makedirs(OUT + '/.well-known', exist_ok=True)
    open(OUT + '/.well-known/security.txt', 'w').write('Contact: mailto:MarylandWatch@proton.me\nExpires: 2027-12-31T23:59:00.000Z\nPreferred-Languages: en\nCanonical: https://marylandwatch.org/.well-known/security.txt\n')
    allp = list(csv.DictReader(open(os.path.join(HERE, 'data', 'payments.csv'))))
    shutil.copy(os.path.join(HERE, 'data', 'payments.csv'), OUT + '/files/pg-county-payments-cited.csv')
    for cid in sorted(set(r['case'] for r in allp)):
        with open(OUT + '/files/payments-%s.csv' % cid, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(allp[0].keys())); w.writeheader(); w.writerows([r for r in allp if r['case'] == cid])
    json.dump({'as_of': D.AS_OF, 'county': 'pg-county', 'cases': D.CASES}, open(OUT + '/files/pg-county-cases.json', 'w'), indent=1)


if __name__ == '__main__':
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    assets(); home(); county(); council_page(); offices_page(); learn(); act(); about(); notfound(); kids_money(); schools_page()
    for i, c in enumerate(D.CASES): case_page(i, c)
    print('built', sum(len(f) for _, _, f in os.walk(OUT)), 'files')
