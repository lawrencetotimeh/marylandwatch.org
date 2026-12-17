"""Reconciliation tables: planned or approved vs paid vs returned, by fiscal year. Paid figures come from
data/payments.csv (county payment data FY2024-FY2026, pulled Dec 17, 2026). Every gap figure is our math."""

COLS = ['Fiscal year', 'Planned or approved', 'Paid (county data)', 'Returned or held', 'Gap or note']

R = {
 'PG-01': dict(rows=[
   ('FY2024', '', '$100,000 to Community on the Frontlines (casino money)', '', 'Paid under the program name, at the same zip as the foundation (90212).'),
   ('FY2025', '', '$1,154,880.24: $820,380.24 to the foundation (grants and $10,380.24 "supplies") + $334,500 to Community on the Frontlines', '', ''),
   ('FY2026', '$1,292,150 in two CR-019-2026 lines ($292,150 + $1,000,000); a $1,300,000 line zeroed by CR-001-2026', '$11,439,150 to the foundation', '', 'The $1,292,150 casino payment equals the two CR-019-2026 lines (our math).'),
   ('Total', '', '$12,694,030.24 under both names', '$9,774,595.53 returned; $600,000 held', 'The County Executive says the foundation received $12,822,501.81. We could not match $128,471.57 of that in payment data under either name (our math).'),
  ], refs=['pay24', 'pay25', 'pay26', 'ce1204', 'cr019']),
 'PG-02': dict(rows=[
   ('FY2026', 'Project charges to named groups (CB-055-2025)', '', '', ''),
   ('Feb. 2026', 'CR-001-2026 fiscal note: $11,135,000 from the Recreation Fund + $925,000 from the Park Fund', '', '', 'Council line grows from $925,000 to $12,060,000.'),
   ('Total', '$12,060,000 in one Council line', 'No public list of recipients', '', 'No public record yet shows where the $12,060,000 went.'),
  ], refs=['legistar']),
 'PG-03': dict(rows=[
   ('FY2024', '', '$900,000 ($600,000 casino + $300,000 community action)', '', ''),
   ('FY2025', '$2,000,000 (CR-005-2025)', '$2,000,000 casino money', '', 'Paid equals the plan. No public report shows how it was spent.'),
   ('FY2026', '$2,000,000 (CR-005-2025); parks line $5M cut to $2M', '$504,000 community action', '', 'No FY2026 casino payment; dropped from CR-019-2026. Parks $2M not shown as paid.'),
   ('Award lists', '$1,256,500 on Council award lists, FY2023 to FY2025', '$804,000 matching Council grant payments', '', '$452,500 difference, unexplained (our math).'),
   ('Total', '', '$3,404,000', '2025 IRS return: $2,412,017 cash at year end', 'No public program reports.'),
  ], refs=['pay24', 'pay25', 'pay26', 'cr005', 'cr019', 'pp_joans']),
 'PG-04': dict(rows=[
   ('FY2024', '', '$440,000 ($100,000 casino + $340,000 community action)', '', 'Before the plans in this case.'),
   ('FY2025', '$4,250,000 (CR-005-2025)', '$4,250,000', '', 'Paid equals the plan. No public report shows how it was spent.'),
   ('FY2026', '$4,250,000 (CR-005-2025) or $3,287,150 (CR-019-2026) + $853,700 (CR-060-2026)', '$4,087,150 ($3,287,150 + $800,000)', '', 'Matches neither plan alone. $53,700 less than CR-019 + CR-060 (our math).'),
   ('Total', '', '$8,777,150, FY2024 to FY2026', '', '$94,836 in assistance reported on the 2024 return; the rest has no public record.'),
  ], refs=['pay24', 'pay25', 'pay26', 'cr005', 'cr019', 'cr060a', 'pp_2dcdc']),
 'PG-05': dict(rows=[
   ('FY2025', '', '$732,000 to Greater Works Ministries ($632,000 casino + $100,000 community action)', '', ''),
   ('FY2026', '$1,600,000 (CR-060-2026)', '$425,000 ($350,000 community action + $75,000 grants and contributions)', '', 'The $1.6M is not in FY2026 data. FY2027 data is not published.'),
   ('FY2028 to FY2030', '$200,000 a year (CR-103-2026)', '', '', 'Future.'),
  ], refs=['pay25', 'pay26', 'cr060a', 'legistar']),
 'PG-06': dict(rows=[
   ('FY2026', '$2,500,000 (CR-019-2026) + $1,600,000 (CR-060-2026); $100,000 parks line zeroed', '$3,025,000: $2.5M casino, $350K community action, $160K discretionary, $15K supplies', '', 'The CR-060 $1.6M is not in FY2026 data.'),
  ], refs=['pay26', 'cr019', 'cr060a']),
 'PG-07': dict(rows=[
   ('FY2026', 'On no posted grant list', '$1,000,000 discretionary grant', 'IRS return: $804,324 cash at year end', 'Same return: $157,930 paid to "disqualified persons."'),
  ], refs=['pay26', 'nd26', 'pp_everf']),
 'PG-08': dict(rows=[
   ('2023 audit', 'Pause county grants until fixed', '$89,810 in county grants reviewed', '', ''),
   ('FY2026', '', '$81,675 in Health Department contracts', '', 'After the audit.'),
   ('Other public money', '', '$485,300 state (since FY2024); $7,124,275.90 federal outlays', '', 'Total since the audit: $7,691,250.90 (our math).'),
  ], refs=['aud9120', 'pay26', 'md_open', 'usasp']),
 'PG-09': dict(rows=[
   ('SEED, FY2024', '', '$141,301.37 (Housing, Health, Council)', '', 'Before the April 2025 audit.'),
   ('SEED, FY2025', '', '$418,118.41 (mostly Housing subgrants)', '', 'Payment dates not public; some may follow the audit.'),
   ('SEED, FY2026', 'April 2025 audit: stop funding', '$29,696.91 (Housing)', '', 'After the audit.'),
   ('Denney House, FY2024', '', '$225,000 in Council grants', '', 'Before the audit.'),
   ('Denney House, FY2025', '', '$29,700 (Health)', '', 'Payment dates not public.'),
   ('Denney House, FY2026', 'April 2025 audit: stop funding', '$51,700 (Health)', '', 'After the audit.'),
   ('All 17 audits', '$2,870,051 in grants reviewed', '', 'No public recovery record', ''),
  ], refs=['pay24', 'pay25', 'pay26', 'aud12934', 'aud12891', 'audits']),
 'PG-10': dict(rows=[
   ('Award', '$176,626,110 from Treasury', '', '', ''),
   ('As of Sept. 30, 2025', 'All obligated', '$172,531,487 spent', '', '$86,555,046 reported as government salaries.'),
   ('Projects', '65 projects', '', '41 cancelled at $0', 'Where cancelled programs were funded instead is not shown.'),
  ], refs=['arpa_treas', 'arpa_pe13']),
 'PG-11': dict(rows=[
   ('Oct. 7, 2025', '$20,000,000 to Temple Hills Community Center (CR-101-2025)', '', '', 'No public cost, scope or schedule found.'),
   ('Oct. 7, 2025', '$1,000,000 to County Executive economic development (CR-102-2025)', '', '', 'No public work plan or results found.'),
   ('Nov. 17, 2025', '$500,000 moved between nonprofits (CR-130-2025)', '', '', ''),
   ('Nov. 18, 2025', '$6,425,000 parks special grants to county offices and the Council (CB-098-2025)', '', '', ''),
   ('Total', '$27,925,000', '', '', 'Payments for these lines are not broken out in public payment data.'),
  ], refs=['cr101s', 'cr102s', 'cr130s', 'cb098s']),
}
