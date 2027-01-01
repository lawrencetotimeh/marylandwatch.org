#!/usr/bin/env python3
"""Builds the PGCPS "Request the records" pages. Run: python3 src/pgcps_requests.py
Writes docs/pg-county/schools/request/ (hub, one page per record, one "email" page per record).
Does NOT touch any other page. Safe to re-run. Update SENT below when people report in.
"""
import html, json, os, re
from urllib.parse import quote

ROOT = os.path.join(os.path.dirname(__file__), '..', 'docs')
OUT = os.path.join(ROOT, 'pg-county', 'schools', 'request')
BASE = '/pg-county/schools/request/'
GOAL = 5
AS_OF = 'January 1, 2027'
PGCPS = ('ogc.mpia@pgcps.org', 'PGCPS Office of the General Counsel')
OMB = ('BMoore@co.pg.md.us', "Prince George's County Office of Management and Budget")

# How many people told us they sent each letter. Update by hand from the inbox, then re-run.
SENT = {}

S = {
 'ola': ('State audit of PGCPS, March 2025', 'https://dls.maryland.gov/pubs/prod/NoPblTabPDF/PGCPS25.pdf'),
 'roof': ('Inspector General for Education, case 25-0003-I, Oct. 28, 2026', 'https://oige.maryland.gov/wp-content/uploads/sites/18/2026/10/Investigation-Summary-25-0003-I-with-PGCPS-Response-10.28.26.pdf'),
 'ochoa': ('Inspector General for Education, case 22-0013-I, March 4, 2026', 'https://oige.maryland.gov/wp-content/uploads/sites/18/2026/03/OIGE-Case-22-0013-I-PGCPS-Report-03042026-Transmittal-and-Synopsis-FINAL-03042026.pdf'),
 'slides': ('PGCPS budget slides, Dec. 17, 2026', 'https://pgcps.community.diligentoneplatform.com/document/b5d6c16e-c19f-4522-8000-8d16e22111eb/'),
 'prog': ('PGCPS audit progress report, Oct. 1, 2026', 'https://www.pgcps.org/offices/ograc/office-of-legislative-audits-report-progress-updates/quarterly-progress-report--ola-audit-remedial-measures-as-of-october-1-2026'),
 'bus': ('School board item 19.1, June 11, 2026', 'https://pgcps.community.diligentoneplatform.com/document/9e39d443-d82b-4779-ab65-08082de5e251'),
 'piacb': ('State Public Information Act Compliance Board, decision 26-33', 'https://oag.maryland.gov/resources-info/Documents/pdfs/PIA%20Documents/PIACB26_033.pdf'),
 'supt': ('Superintendent contract, school board agenda, June 25, 2026', 'https://pgcps.community.diligentoneplatform.com/document/5bbba6d2-f4b4-455b-9652-92b538ec59f2'),
 'tips': ('School board item 17.5, Dec. 17, 2026', 'https://pgcps.community.diligentoneplatform.com/document/712e1a2a-35dd-4199-b85c-3b32372bc546'),
 'vend': ('Maryland Open Data, school board spending disclosures', 'https://opendata.maryland.gov/d/t6vk-rvwe'),
 'p3law': ('Maryland Education Article 4-126.1', 'https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ged&section=4-126.1&enactments=false'),
 'hb396': ('State analysis of House Bill 396 (2024)', 'https://mgaleg.maryland.gov/2024RS/fnotes/bil_0006/hb0396.pdf'),
 'gnr': ('Greenbelt News Review on the separation agreement', 'https://www.greenbeltnewsreview.com/news-stories/superintendents-total-severance-tops-733992-but-by-how-much/'),
}
NOSTU = 'Please leave out all student names and student records.'

# tier 1 fills first. Each item: slug, tier, title, big line, why, source keys, subject, items, custodian
L = [
 ('roofing-contracts', 1, 'Where are the files for $16.8 million in roofing contracts?', '$16,832,865',
  'The state Inspector General reported four roofing awards to one vendor with no cost analysis on file. PGCPS says the work was done with no workmanship problems and that it changed its procedures.',
  ['roof'], 'four roofing contract awards, June 2023 to September 2024',
  ['The award file for each of the four roofing contract awards made from June 2023 through September 2024 that are described in Inspector General for Education case 25-0003-I, including the purchase order, the cooperative contract that was used and any assignment agreement.',
   'Any cost comparison, price analysis or cost-benefit analysis prepared for each of those four awards.',
   'Records showing Board of Education approval of each of those four awards.',
   'Standard Operating Procedure PWO-001, and any report or summary from the review of past cooperative purchases described in the PGCPS response dated October 27, 2026.'], PGCPS),
 ('bus-camera-contract', 1, 'What does the new school bus camera deal pay the company?', '60 months',
  'In June 2026 the school board renewed its bus camera contract for 60 months. The public summary shows no fee and no revenue split. State auditors had found the first contract was bought the wrong way.',
  ['bus', 'ola', 'piacb'], 'school bus stop-arm camera contract, 2026 renewal',
  ['The signed 2026 contract or renewal with BusPatrol America for school bus stop-arm cameras, with all attachments, including the fee and revenue sharing terms.',
   'The source selection memo or other record showing why a cooperative purchasing agreement was used for this contract.',
   'Reports showing, by month from July 1, 2025 through today, the number of citations issued, the money collected and how it was divided among the vendor, the County and PGCPS.'], PGCPS),
 ('special-education-school-contracts', 1, 'Where are the contracts for the special education schools?', '$61.6 million',
  'State auditors found $61.6 million paid to two private special education schools over four years with no written contract and no board vote. PGCPS now says contracts are in place for every school.',
  ['ola', 'prog'], 'contracts with nonpublic special education schools',
  ['A list of every nonpublic special education school that PGCPS has a written contract with, showing the school name, the contract date, the term and the rates.',
   'The signed contract with each of the five schools paid the most in fiscal year 2026.',
   'The nonpublic placement spending report given to the Board of Education for fiscal year 2026. ' + NOSTU], PGCPS),
 ('savings-spent-down', 1, 'What did $291 million in savings pay for?', '$373.9M to $82.1M',
  "The school system's main savings fell from $373.9 million to $82.1 million in two years. PGCPS has said the drawdown was planned.",
  ['slides'], 'use of General Fund balance, fiscal years 2024 to 2026',
  ['Records showing how General Fund balance was used in fiscal years 2024, 2025 and 2026, by purpose and amount.',
   'The memo or other record that assigned General Fund balance as of June 30, 2025 and as of June 30, 2026, and the name and title of the person who approved it.',
   'Any Board of Education resolution approving the use of fund balance in those years.'], PGCPS),
 ('vacant-jobs', 1, 'How many paid-for jobs are sitting empty?', 'About 67 at central office',
  "PGCPS's own slides list about 67 vacant central office jobs. When a job sits empty, its salary is not paid out. We want to see how many jobs are funded but empty, and for how long.",
  ['slides'], 'budgeted and filled positions, fiscal years 2025 to 2027',
  ['A report of budgeted positions and filled positions, by office, as of July 1, 2024, July 1, 2025, July 1, 2026 and the most recent date available.',
   'A list of positions that have been vacant for 12 months or more, showing the job title, the office, the date the job became vacant and the budgeted salary. No employee names are needed.',
   'The list of the vacant central office positions described in the budget presentation of December 17, 2026.'], PGCPS),
 ('superintendent-contract', 1, "Which vendors must the superintendent stay out of?", '$376,000 a year',
  "The contract posted for the board's vote is unsigned. It sets a $376,000 salary and a $3,000 monthly expense allowance. It also says he must step back from decisions about vendors he worked with through his own company. That clause is a safeguard. The list of vendors is not posted.",
  ['supt'], "Superintendent's employment contract and related records",
  ["The signed employment contract between the Board of Education and the Superintendent that took effect July 1, 2026.",
   'Any list of vendors the Superintendent must recuse himself from under that contract, and any written recusal he has filed.',
   "The Superintendent's yearly disclosure of outside income required by that contract, and the yearly certification for the monthly expense allowance."], PGCPS),
 ('health-claims-audit', 1, 'What did the health claims audit find?', '$337.1 million',
  'State auditors found PGCPS paid $337.1 million in health claims in one year without checking individual claims. PGCPS says it hired an outside firm to audit them in December 2025. The results are not posted.',
  ['ola', 'prog'], 'audit of employee health plan claims',
  ['Any report, draft report or summary of results from the outside audit of health plan claims that PGCPS engaged in or around December 2025.',
   'The contract or engagement letter for that audit, including its cost.',
   'Records showing whether the $2.1 million in pharmacy money described in Finding 15 of the March 2025 state audit was collected.'], PGCPS),
 ('county-minimum-school-funding', 1, 'Is tax money being counted inside the minimum the County owes schools?', 'Energy and phone taxes',
  'A 2024 state law lets the County count energy tax and phone tax money toward the minimum it must give the schools. Casino money was also set aside for education. We want the yearly numbers side by side.',
  ['hb396'], 'required school funding, energy tax, telecommunications tax and gaming revenue, fiscal years 2023 to 2027',
  ['The maintenance of effort certification sent to the Maryland State Department of Education for fiscal years 2025, 2026 and 2027.',
   'Records showing energy tax revenue and telecommunications tax revenue for each fiscal year from 2023 through 2027, and how much of each was counted toward the required appropriation to the Board of Education.',
   'Records showing local gaming (casino) revenue sent to the Board of Education for each fiscal year from 2023 through 2027.'], OMB),
 ('ellen-ochoa-school-award', 2, 'What did the Ellen Ochoa school finally cost?', 'More than $66.5 million',
  'The state Inspector General found the board was not given key information before it approved the builder. PGCPS disputes that information was withheld.',
  ['ochoa'], 'Ellen Ochoa Middle School construction award and costs',
  ['The Board Action Summary and attachments given to the Board of Education for the construction award under solicitation RFP DCP 20-018C, approved on or about May 12, 2021.',
   'A list of every change order on that project, with the date and the amount.',
   'Records showing the total paid to the construction contractor for that project through today.'], PGCPS),
 ('cooperative-contracts', 2, 'Which contracts skipped a PGCPS bid this year?', '$565 million',
  "State auditors counted $565 million in purchases made by borrowing another agency's contract, with no written check that it saved money. PGCPS says its purchasing policy is being revised.",
  ['ola', 'prog'], 'contracts awarded through cooperative purchasing agreements, fiscal year 2026 to present',
  ['A list of every contract awarded or renewed through a cooperative purchasing agreement from July 1, 2025 through today, showing the vendor, the amount, the name of the cooperative and the date of any Board of Education approval.',
   'The written assessment of benefits or cost comparison for the five largest contracts on that list.'], PGCPS),
 ('sole-source-contracts', 2, 'Which contracts had only one seller?', '$116 million',
  'State auditors counted $116 million in purchases with one seller and no competition, and found missing written reasons in the ones they tested.',
  ['ola'], 'sole source contracts, fiscal year 2026 to present',
  ['A list of every sole source contract awarded or renewed from July 1, 2025 through today, showing the vendor, the amount and the date of any Board of Education approval.',
   'The written sole source justification for the five largest contracts on that list.'], PGCPS),
 ('software-contract-price-check', 2, 'Was there a price check on the $816,351 software deal?', '$816,351',
  'Seven weeks after the roofing report, a budget software contract came to the board through the same purchasing cooperative. The board summary shows no price comparison. Buying this way is legal, and the comparison may be in the file.',
  ['tips', 'roof'], 'budget software contract, Board item 17.5, December 17, 2026',
  ['Any cost comparison, price analysis or written finding that the purchase was in the best interest of PGCPS for the budget software contract presented as Board item 17.5 on December 17, 2026.',
   'The signed contract and final price.',
   'The record of the Board of Education vote on that item.'], PGCPS),
 ('bus-routing-software', 2, 'What did the bus routing software cost, and who picked it?', 'Cost not shown',
  'The June 2026 board summary says the bus camera company will cover the cost of the routing software, and lists the budget impact as "None." No dollar figure is shown.',
  ['bus'], 'school bus routing software',
  ['The contract, agreement or purchase order for the BusPlanner school bus routing software, including the cost and who pays it.',
   'Records showing how that software was chosen, including any bid, quote or cooperative contract used.',
   'Any written review of the school bus routing problems at the start of the 2026-27 school year.'], PGCPS),
 ('specialty-bus-savings', 2, 'Where is the math behind cutting specialty school buses?', '4,221 riders',
  "PGCPS's slides list ending bus service to specialty high school programs, which carry 4,221 riders. The slides show no savings figure.",
  ['slides'], 'estimated savings from ending transportation to specialty high school programs',
  ['Any analysis, spreadsheet or memo that estimates the savings from ending transportation to specialty high school programs, as discussed in the budget presentation of December 17, 2026.',
   'Records showing the current yearly cost of that transportation, by program.'], PGCPS),
 ('raises-cost-statement', 2, 'Who checked what the raises would cost in year three?', 'About $80 million',
  "PGCPS's slides put next year's negotiated raises at about $80 million. PGCPS says competitive pay is needed to hire and keep teachers. We want the cost statement the board saw before it voted.",
  ['slides'], 'cost analysis of employee union agreements, fiscal years 2026 to 2028',
  ['Any fiscal impact statement, cost analysis or presentation given to the Board of Education before it approved the current agreements with its employee unions covering fiscal years 2026 through 2028, showing the cost for each year.'], PGCPS),
 ('vendor-payments', 2, 'Who got paid in the last two years?', 'List stops at 2024',
  "State law makes school systems report who they paid $25,000 or more. The state's public list for PGCPS stops at fiscal year 2024.",
  ['vend'], 'payee reports under Education Article 5-115, fiscal years 2025 and 2026',
  ['The report of payees who received $25,000 or more in fiscal year 2025, prepared under Education Article Section 5-115, in spreadsheet form.',
   'The same report for fiscal year 2026.'], PGCPS),
 ('special-education-staffing-companies', 2, 'How much goes to outside special education staffing companies?', 'Total not posted',
  'PGCPS uses outside companies for some special education staff, like therapists and aides. These services are required by law. The yearly total by company is not posted.',
  ['vend'], 'payments to contracted special education staffing vendors, fiscal years 2025 and 2026',
  ['Records showing the total paid to each outside vendor for contracted special education staff and related services (speech, occupational and physical therapy, psychology, behavior support, aides and teachers) in fiscal year 2025 and in fiscal year 2026. ' + NOSTU,
   'Any estimate of the yearly cost of these contracted services prepared for a solicitation in 2026.'], PGCPS),
 ('school-construction-deal-reports', 2, 'Where are the yearly reports on the school construction deal?', '$1.23 billion program',
  'PGCPS is paying a private group for 30 years to build and run six schools. State law requires a joint report every January 15. State budget analysts listed the January 2025 report as overdue.',
  ['p3law'], 'Blueprint Schools public-private partnership reports and payments',
  ['The joint annual reports required by Education Article Section 4-126.1 that were due January 15, 2025, January 15, 2026 and January 15, 2027.',
   'Records showing the availability payments made for the Phase 1 Blueprint Schools, by fiscal year, and any deductions taken for performance.'], PGCPS),
 ('former-superintendent-separation', 3, 'What did the last superintendent\'s exit cost?', '24 months of pay',
  'News reports say the 2025 separation agreement paid 24 months of salary. Both sides said there was no fault or breach. We want the agreement and the final total.',
  ['gnr'], 'separation agreement with the former Superintendent, 2025',
  ['The separation agreement between the Board of Education and the former Superintendent signed in or around June 2025.',
   'Records showing the total paid under that agreement, including salary, leave and benefits.'], PGCPS),
 ('executive-positions', 3, 'Who are the 120 executives?', 'About 120 positions',
  "PGCPS's slides count about 120 executive positions, with about $1.1 million in raises. We want the list of jobs, not names.",
  ['slides'], 'executive positions and organization charts',
  ['A list of the positions counted as "Executive" in the budget presentation of December 17, 2026, showing the job title, the office and the salary. No employee names are needed.',
   'The PGCPS organization chart as of July 1, 2025 and the current organization chart.'], PGCPS),
 ('empty-job-budget-math', 3, 'Where does the money from empty jobs go?', 'Salary lapse',
  'Budgets plan for some jobs to sit empty and count the unpaid salary as savings. That is normal. We want to see the math and where the money moved.',
  ['slides'], 'salary lapse calculations and budget transfers, fiscal years 2025 to 2027',
  ['The calculation of salary lapse or vacancy savings used in the approved budgets for fiscal years 2025, 2026 and 2027.',
   'The line-item detail for "Other Fixed Charges" in the approved fiscal year 2027 budget.',
   'Every budget transfer between spending categories requested or approved in fiscal years 2025 and 2026.'], PGCPS),
 ('missing-equipment', 3, 'Were the missing computers found or written off?', '9,376 items',
  'State auditors found 9,376 items worth about $6.3 million missing at 43 schools. PGCPS now uses a loss form that removes an item from the inventory.',
  ['ola', 'prog'], 'equipment inventory and losses, July 2023 to present',
  ['Records showing the number and total value of items removed from inventory as lost, missing or stolen from July 1, 2023 through today.',
   'The results of the most recent equipment inventory, showing items counted and items not found.'], PGCPS),
 ('overtime-totals', 3, 'How much overtime is PGCPS paying?', '$12 million in one year',
  'State auditors found $12 million in bus driver overtime in one year, and 758 tested hours with no supervisor approval on record.',
  ['ola'], 'overtime paid, fiscal years 2022 to 2026',
  ['Records showing total overtime paid in each fiscal year from 2022 through 2026, by department.',
   'The current written procedure for approving school bus driver overtime.'], PGCPS),
]

OPEN = [
 'Under the Maryland Public Information Act, General Provisions Article, Section 4-101 and following, I request copies of these public records:',
 'This is a request under the Maryland Public Information Act, General Provisions Article, Section 4-101 and following. Please send me copies of these public records:',
 'I am writing to request public records under the Maryland Public Information Act, General Provisions Article, Section 4-101 and following. The records are:',
 'Please treat this email as a request under the Maryland Public Information Act, General Provisions Article, Section 4-101 and following. I am asking for copies of:',
 "Under Maryland's Public Information Act, General Provisions Article, Section 4-101 and following, I am asking for copies of the public records listed here:",
]
CLOSE = [
 'Please send electronic copies by email. Please contact me before charging any fee. I ask for a fee waiver because these records show how public money is spent and will be shared with the public at no charge.\n\nIf you withhold any record or part of one, please identify it, cite the exemption, release the rest, and tell me how to appeal.',
 'Email copies are fine. If there will be a fee, please tell me the amount before any work is done. I request a fee waiver in the public interest, because these records concern public money and will be shared with the public for free.\n\nIf any record or part of a record is withheld, please name it, give the exemption you are relying on, send the parts that can be released, and explain how I can appeal.',
 'I would like the records by email. Please let me know about any fee before you begin. I am asking for a public interest fee waiver, since the records show how public funds are used and will be shared at no cost.\n\nIf you deny any part of this request, please list what is withheld, cite the law for each item, release whatever can be separated out, and tell me my options for review.',
 'Please reply by email with electronic copies. I ask that you contact me before any fee is charged, and that fees be waived because this request is in the public interest and the records will be shared freely.\n\nFor anything you do not release, please identify the record, state the exemption, provide the rest, and tell me how to appeal.',
 'Electronic copies sent to this email address are preferred. Before charging a fee, please send me an estimate. I request a waiver of fees because these records are about public money and will be made available to the public without charge.\n\nIf you withhold a record, or part of one, please say which, cite the exemption, release everything else, and explain the appeal process.',
]
SIGN = 'Thank you,\n[Your name]\n[Your email]'
ADDR = '\n[A mailing address you are comfortable sharing]'


def order(items, v):
    n = len(items)
    if n < 2: return items
    if v == 1: return items[::-1]
    k = v % n
    return items[k:] + items[:k] if v in (2, 3) else ([items[-1]] + items[:-1] if v == 4 else items)


def letter(subj, items, v, addr=True):
    its = order(items, v)
    body = 'Dear Custodian of Records,\n\n' + OPEN[v] + '\n\n' + '\n\n'.join('%d. %s' % (i + 1, t) for i, t in enumerate(its)) + '\n\n' + CLOSE[v] + '\n\n' + SIGN + (ADDR if addr else '')
    return 'Maryland Public Information Act request: ' + subj, body


def mailto(to, subj, body):
    return 'mailto:%s?subject=%s&body=%s' % (to, quote(subj, safe=''), quote(body.replace('\n', '\r\n'), safe=''))


e = html.escape
CSP = "default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://cloudflareinsights.com; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests"


def page(path, title, desc, crumbs, main, noindex=False):
    url = 'https://marylandwatch.org' + path
    t = e(title) + ' | Maryland Watch'
    cr = ''.join('<li><a href="%s">%s</a></li>' % (h, e(x)) if h else '<li aria-current="page">%s</li>' % e(x) for x, h in crumbs)
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="' + CSP + '"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            + ('<meta name="robots" content="noindex">' if noindex else '')
            + '<title>%s</title><meta name="description" content="%s">\n' % (t, e(desc))
            + '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website">\n' % (t, e(desc))
            + '<meta property="og:url" content="%s"><meta property="og:image" content="https://marylandwatch.org/assets/og/default.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#111111">\n' % url
            + '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png"><link rel="stylesheet" href="/assets/site.css?v=a70189f0"><link rel="stylesheet" href="/assets/requests.css?v=1">\n</head><body>\n'
            + '<a class="skip" href="#main">Skip to content</a>\n<div class="flagbar" aria-hidden="true"><span></span><span></span><span></span><span></span></div>\n<header class="top"><div class="wrap topin">\n'
            + '<a class="brand" href="/"><img class="mark" src="/assets/brand/mark.svg" alt="" width="30" height="33"><span><b>MARYLAND WATCH</b><small>PG County Watch Division</small></span></a>\n<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>\n'
            + '<nav id="nav" class="nav" aria-label="Main"><a href="/pg-county/">Counties</a><a href="/pg-county/schools/" aria-current="page">PGCPS</a><a href="/pg-county/council/">Council</a><a href="/pg-county/offices/">Offices</a><a href="/learn/">Learn</a><a href="/act/">Take action</a><a href="/about/">About</a><a class="btn btn-gold navdl" href="/files/Maryland-Watch-PG-County-Case-Files-v1.pdf">Get the case file</a></nav>\n</div></header>\n'
            + '<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>' + cr + '</ol></nav>\n<main id="main">\n' + main + '</main>\n'
            + '<footer class="foot"><div class="wrap">\n<p class="fbig">The power of the people is greater than the people in power.</p>\n'
            + '<p>A red flag is a reason to ask, not a finding. No court, prosecutor, auditor or ethics board has made a finding on any case here unless the case says so. Records on this page as of ' + AS_OF + '.</p>\n'
            + '<p>Maryland Watch is a public oversight project. Send corrections or records: <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a></p>\n</div></footer>\n'
            + '<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{"token": "09c1b9fe3046455db3f0231fdd0e24f7"}\'></script><script src="/assets/site.js?v=a70189f0" defer></script><script src="/assets/requests.js?v=1" defer></script>\n</body></html>\n')


def src(keys):
    return '<p class="srcs">' + ' '.join('<a class="src" href="%s" target="_blank" rel="noopener noreferrer">%s<span class="vh"> (opens source)</span></a>' % (e(S[k][1]), e(S[k][0])) for k in keys) + '</p>'


RULE = ('<div class="docbox"><p class="dbh">Documentation beats conversation.</p><p><b>The 30 day rule.</b> When you ask for public records in writing, Maryland law gives the office up to 30 days to say yes or no. If the records will take more than 10 working days, they have to tell you why in writing. '
        'They can say no to part of it, but they have to name the law. <span class="srcs"><a class="src" href="https://mgaleg.maryland.gov/2026RS/Statute_Web/ggp/4-203.pdf" target="_blank" rel="noopener noreferrer">Maryland law, General Provisions 4-203<span class="vh"> (opens source)</span></a></span></p></div>')
BACK = ('<div class="sendback"><h2 id="back">When they answer, send it to us</h2><p><b>Forward the whole reply, attachments included, to <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a>.</b></p>'
        '<ul class="list"><li>A "no" counts. So does a fee estimate. So does silence after day 30.</li><li>We check every record before it goes on this site.</li><li>We take your name and email off before anything is posted.</li></ul></div>')


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(text)


def build():
    n = len(L)
    cards = []
    for i, (slug, tier, title, big, why, srcs, subj, items, (to, office)) in enumerate(L, 1):
        pg = to == PGCPS[0]
        vs = [letter(subj, items, v, pg) for v in range(5)]
        path = BASE + slug + '/'
        data = json.dumps({'id': slug, 'to': to, 'v': [{'s': s, 'b': b} for s, b in vs]}).replace('<', '\\u003c')
        sent = SENT.get(slug, 0)
        s0, b0 = vs[0]
        crumbs = [('Home', '/'), ('PGCPS', '/pg-county/schools/'), ('Request the records', BASE), ('Record %d' % i, None)]
        m = ('<section class="hero hero-sm hero-case"><div class="wrap">\n<p class="kick">PGCPS records request %d of %d</p><h1>%s</h1>\n' % (i, n, e(title))
             + '<div class="bignum"><span class="n">%s</span><p class="small">%s</p></div>\n' % (e(big), e(why))
             + '<div class="herobtns"><a class="btn btn-gold" href="#send">Send this request</a><button class="btn btn-ghost share" data-title="%s">Share this page</button></div>\n</div></section>\n' % e(title)
             + '<div class="wrap prose"><section>' + src(srcs) + '<p class="small">Asking for a record is not an accusation. It is how the public checks the paperwork.</p></section>\n'
             + '<section id="send"><h2>Send this request</h2>\n<p class="need" data-sent="%d"><b>%d of %d sent.</b> We need %d people on this record. Each person gets the same request in slightly different words.</p>\n' % (sent, sent, GOAL, GOAL)
             + '<ol class="actsteps"><li><b>Tap the button.</b> Your email opens with the letter written.</li>' + ('<li><b>Add your name, your email and a mailing address</b> at the bottom. PGCPS asks for a mailing address. Use one you are comfortable sharing, like a work address or P.O. box.</li>' if pg else '<li><b>Add your name and email</b> at the bottom. Read it over.</li>') + '<li><b>Press send.</b> Then come back and tap "I sent it" for your reminders.</li></ol>\n'
             + '<p><a class="btn btn-gold btn-big" id="openletter" href="email/">Open the letter in my email</a></p>\n'
             + '<div id="sent" class="sentit" data-case="%s" data-office="%s" data-to="%s"></div>\n' % (e(title), e(office), to)
             + '<p>Button not working? Copy the letter and send it to <a href="mailto:%s">%s</a>. That is the records address for the %s.</p>\n' % (to, to, e(office))
             + '<div class="letter"><pre id="L-req">Subject: %s\n\n%s</pre><div class="lbtns"><button class="btn btn-dark copy" data-target="L-req">Copy the letter</button></div></div>\n' % (e(s0), e(b0))
             + '<script type="application/json" id="reqdata">' + data + '</script>\n'
             + '<p><b>Will it cost me?</b> The first two hours of staff time are free. The letter asks them to tell you before charging anything.</p>\n'
             + '<p><b>Before you send:</b> your request can become a public record too. Use an email address you are comfortable sharing.</p></section>\n'
             + BACK + RULE
             + '<h3>Track the clock</h3><ol class="timeline"><li><b>Day 10 (working days)</b> They should tell you if they need more time.</li><li><b>Day 30</b> The answer is due. No answer? Send a short follow-up with your original date.</li><li><b>Day 45</b> Still nothing? Maryland\'s Public Access Ombudsman helps for free: <a href="tel:+14105766560">410-576-6560</a>.</li></ol>\n'
             + '<p><a href="%s">See all %d records</a> &middot; <a href="/pg-county/schools/">Back to the PGCPS red flags</a></p><p class="small">General information, not legal advice.</p></div>\n' % (BASE, n))
        write(slug + '/index.html', page(path, title, why, crumbs, m))
        em = ('<section class="hero hero-sm hero-case"><div class="wrap">\n<p class="kick">PGCPS records request %d of %d</p><h1>Your email should be opening.</h1>\n' % (i, n)
              + '<p class="lead">If it did not open, tap the button.</p>\n<div class="herobtns"><a class="btn btn-gold btn-big" id="openmail" data-auto="1" href="%s">Open my email</a></div>\n</div></section>\n' % e(mailto(to, s0, b0))
              + '<script type="application/json" id="reqdata">' + data + '</script>\n'
              + '<div class="wrap prose"><ol class="actsteps">' + ('<li><b>Add your name, your email and a mailing address</b> at the bottom of the letter.</li>' if pg else '<li><b>Add your name and email</b> at the bottom of the letter.</li>') + '<li><b>Press send.</b></li><li><b>Come back and tap "I sent it."</b> You get your day 30 reminder.</li></ol>\n'
              + '<p><a class="btn btn-dark btn-big" href="../#sent">I pressed send</a></p>\n'
              + '<p>Still not opening? <a href="../#send">Go back and copy the letter</a>, then send it to <a href="mailto:%s">%s</a>.</p></div>\n' % (to, to))
        write(slug + '/email/index.html', page(path + 'email/', 'Send: ' + title, 'Opens the request letter in your email.', crumbs, em, noindex=True))
        cards.append((tier, '<li class="reqitem" data-tier="%d" data-sent="%d" data-href="%s"><a href="%s"><span class="rq">%s</span><span class="rbig">%s</span></a><span class="rcount">%d of %d sent</span></li>' % (tier, sent, path, path, e(title), e(big), sent, GOAL)))
    first = ''.join(c for t, c in cards if t == 1)
    rest = ''.join(c for t, c in cards if t > 1)
    hub = ('<section class="hero hero-sm hero-case"><div class="wrap">\n<p class="kick">PGCPS: give us the records</p><h1>Pick one record. Send one email.</h1>\n'
           + '<p class="lead"><b>Why it matters:</b> The school system says it is about $138 million short for next year. Before anything is cut, the public should see the paperwork. Anyone can ask for it. It takes about 2 minutes.</p>\n'
           + '<div class="herobtns"><button class="btn btn-gold btn-big" id="pickone" type="button">We\'ll pick one for you</button><a class="btn btn-ghost" href="#all">See all %d</a></div>\n' % n
           + '<p class="small herosmall">We need %d people on each record. The button hands you one that still needs people.</p>\n</div></section>\n' % GOAL
           + '<div class="wrap prose"><section><h2>How it works</h2><ol class="actsteps"><li><b>Pick one record.</b> One person, one record. Different requests get more answers than copies of the same one.</li><li><b>Send the email.</b> The letter is written. You add your name.</li><li><b>Tap "I sent it."</b> You get a reminder on day 30.</li><li><b>Forward the answer</b> to <a href="mailto:MarylandWatch@proton.me">MarylandWatch@proton.me</a>. A "no" counts too.</li></ol>'
           + RULE + '</section>\n'
           + '<section id="all"><h2>Start with these %d</h2><ul class="reqlist">%s</ul>\n<h2>Then these</h2><ul class="reqlist">%s</ul>\n' % (sum(1 for t, _ in cards if t == 1), first, rest)
           + '<p class="small">Counts are people who told us they sent it. Updated by hand, as of ' + AS_OF + '.</p></section>\n'
           + BACK
           + '<section><h2>Good to know</h2><p><b>Who can send one?</b> Anyone. You do not have to live in the county, and you do not have to say why you want the record.</p><p><b>Will it cost me?</b> The first two hours of staff time are free. Every letter asks them to tell you before charging anything.</p><p><b>Can they say no?</b> Yes, to some records or parts of them. They have to name the law they are using. Send us the "no." It goes on the record too.</p>'
           + '<p><b>Is asking an accusation?</b> No. A red flag is a reason to ask. These letters ask for documents, not explanations.</p>'
           + '<p class="srcs"><a class="src" href="https://pgcps.org/offices/ograc/administrative-procedures/1000---community-relations/ap-1120---public-information-act-requests" target="_blank" rel="noopener noreferrer">PGCPS Administrative Procedure 1120<span class="vh"> (opens source)</span></a></p>'
           + '<p><a href="/pg-county/schools/">Back to the PGCPS red flags</a></p><p class="small">General information, not legal advice.</p></section></div>\n')
    write('index.html', page(BASE, 'Request the PGCPS records', 'Pick one record. Send one email. %d public records to ask Prince George\'s County Public Schools for, with the letter already written.' % n, [('Home', '/'), ('PGCPS', '/pg-county/schools/'), ('Request the records', None)], hub))
    return n


if __name__ == '__main__':
    print(build(), 'request pages written to', os.path.normpath(OUT))
