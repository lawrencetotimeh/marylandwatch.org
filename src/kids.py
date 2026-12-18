# "What happened to the kids' money for school?" page data. Built Dec 17, 2026.
# Labels: V verified in a public record, M our math, W their words.
L = {'cb33': ('Council Bill CB-033-2015 (Legistar)', 'https://princegeorgescountymd.legistar.com/gateway.aspx?m=l&id=/matter.aspx?key=7422'),
 'cb32': ('Council Bill CB-032-2024 (Legistar)', 'https://princegeorgescountymd.legistar.com/gateway.aspx?m=l&id=/matter.aspx?key=16822'),
 'bb26': ('County FY2026 Approved Budget, Revenues chapter', 'https://www.princegeorgescountymd.gov/sites/default/files/media-document/Revenues_6.pdf'),
 'bb24': ('County FY2024 Approved Budget, Revenues chapter (county budget office)', 'https://www.princegeorgescountymd.gov/departments-offices/management-budget'),
 'bb27': ('County FY2027 Proposed Budget, Revenues chapter', 'https://www.princegeorgescountymd.gov/sites/default/files/media-document/Revenues_7.pdf'),
 'cr27': ('County Council budget review, Board of Education, FY2027 (pgccouncil.us)', 'https://pgccouncil.us/'),
 'cr26': ('County Council budget review, Board of Education, FY2026', 'https://pgccouncil.us/DocumentCenter/View/12953'),
 'moe25': ('MSDE Local Maintenance of Effort report, fiscal year 2025', 'https://dlslibrary.state.md.us/publications/Exec/MSDE/ED5-235(n)_2025.pdf'),
 'ola25': ('Maryland Office of Legislative Audits, PGCPS audit, March 2025', 'https://dls.maryland.gov/pubs/prod/NoPblTabPDF/PGCPS25.pdf'),
 'oige': ('Maryland Inspector General for Education, Investigation Summary 25-0003-I (listed on the Inspector General site as 26-0013-I)', 'https://oige.maryland.gov/wp-content/uploads/sites/18/2026/10/Investigation-Summary-25-0003-I-with-PGCPS-Response-10.28.26.pdf'),
 'acfr': ('PGCPS Annual Comprehensive Financial Report, FY2026, page 28 (pgcps.org)', 'https://www.pgcps.org/'),
 'q1': ('Maryland State Board of Elections, 2018 general election, Question 1', 'https://elections.maryland.gov/elections/2018/results/general/gen_qresults_2018_2_00_1.html'),
 'dls27': ("MD Dept. of Legislative Services, State Aid to Prince George's County, Fiscal 2027 (dls.maryland.gov)", 'https://dls.maryland.gov/')}
STORY = [
 "The casino is paying. Prince George's County got about $33 million last year from slots and table games at MGM National Harbor.",
 "In 2015 the County Council passed a law, 9 to 0. Half of the county's casino money goes to education. And that money \"shall be used to supplement, not supplant\" what the schools, the community college and the library already get. Supplement means add to. Supplant means replace.",
 "Think of it like a paycheck. Your job pays you $100 a week. You pick up a side job that pays $20. You should have $120. But your boss sees the $20 and cuts your check to $80. You are still at $100. The side job paid. You did not come up.",
 "That is what the county's own records describe. Its budget book says the county's contribution to the school board \"include[s] MGM related revenues.\" The Council's own review says slot money \"was historically counted toward the Maintenance of Effort calculation.\" Maintenance of Effort is the legal minimum the county must give schools.",
 "In fiscal year 2024 the county gave schools $63.7 million on top of that minimum. In fiscal year 2025 it gave nothing on top. The minimum was $909.8 million. The county paid $909.8 million.",
 "Then the education half itself got wider. In July 2024 the Council changed the law, 9 to 0, so the half also covers \"support for senior citizens\" and grants to nonprofits. The school board's piece went from $19.5 million in the fiscal year 2024 budget to $14.8 million in the fiscal year 2027 plan. A new senior programs line went from $0 to $4.8 million. Council Members Edward Burroughs and Calvin Hawkins proposed the bill. County Executive Angela Alsobrooks signed it on Aug. 1, 2024.",
 "The school board has its own part. It spent down $292 million in savings in two years. The state auditor flagged the same contract buying problems in 2019 and again in 2025.",
 "No court, auditor or ethics board has ruled on how the county counts casino money. This page asks one question: if the law says the money must add to what schools get, why do the county's own books count it inside the minimum?",
]
TL = [
 ('Nov. 2012', 'Maryland voters approve a casino in Prince George\'s County.', 'V', []),
 ('July 14, 2015', 'County Council enacts CB-33-2015, 9 to 0. Half of annual local gaming revenue, up to $25 million, goes to public education. Section 2: it "shall be used to supplement, not supplant, other county general fund revenue already allocated."', 'V', ['cb33']),
 ('Dec. 2016', 'MGM National Harbor opens.', 'V', []),
 ('Nov. 6, 2018', 'Maryland voters pass Question 1 with 89.1%. State casino money for schools must add to school funding, not replace it. This binds the state, not the county.', 'V', ['q1']),
 ('Fiscal year 2024', 'County books show $63,701,208 in "Additional County Contribution" to the school board, above the required amount.', 'V', ['bb26']),
 ('July 16, 2024', 'County Council enacts CB-032-2024, 9 ayes, 1 absent. The education half now covers "education purposes and support for senior citizens," including grants to nonprofits. Council staff: the bill "amends County law to expand the range of eligible expenses." Proposed by Council Members Edward Burroughs and Calvin Hawkins. Signed Aug. 1, 2024 by County Executive Angela D. Alsobrooks. Proposing or signing a bill is not wrongdoing.', 'V', ['cb32']),
 ('Fiscal year 2025', 'No additional county contribution. The phone tax and the energy tax are "no longer added above the County Contribution." The state\'s report shows the county paid $909,815,528, the same as the required minimum.', 'V', ['cr26', 'moe25']),
 ('Fiscal years 2025 and 2026', 'County budget books show a $4,250,000 line, "Senior Services with Second District CDC," counted in the 50% requirement. See case PG-03 on this site.', 'V', ['bb26', 'bb27']),
 ('Fiscal years 2026 and 2027', 'No slot money for the Crossland High School trades program. The Council\'s review says it "was historically counted toward the Maintenance of Effort calculation," so the school board "continues to receive the same total allocation."', 'V', ['cr27']),
 ('June 30, 2026', 'PGCPS General Fund balance: $82,059,870. Two years earlier it was $373,910,153.', 'V', ['acfr']),
]
MONEY = [
 ('County casino revenue, slots and table games', '$33.5 million', 'Fiscal year 2025 actual: $17,106,907 plus $16,385,028.', 'M', ['bb27']),
 ('School board piece of the 50% rule', '$19.5M to $14.8M', '$19,527,700 in the FY2024 approved budget. $14,794,600 in the FY2027 proposed budget.', 'V', ['bb24', 'bb27']),
 ('Senior programs inside the 50% rule', '$0 to $4.8M', 'No such line in FY2024. $4,250,000 in FY2025 and FY2026. $4,839,200 in the FY2027 proposed budget.', 'V', ['bb26', 'bb27']),
 ('County money above the legal minimum', '$63.7M to $0', '$63,701,208 in FY2024 actual. None from FY2025.', 'V', ['bb26', 'cr26']),
 ('County payment vs. the legal minimum, FY2025', '$909.8M and $909.8M', 'Required and paid are the same figure: $909,815,528.', 'V', ['moe25']),
 ('School system savings', '$373.9M to $82.1M', 'General Fund balance, June 30, 2024 and June 30, 2026. Down $291,850,283.', 'M', ['acfr']),
]
WHO = [
 ('School board and PGCPS leadership', 'Spent the savings and did not check prices.',
  ['Savings fell by $292 million in two years.', 'In fiscal year 2025 the school system spent $40.9 million more than the budget approved for that year.', 'The state auditor flagged cooperative and sole source contract problems in 2019 and again in 2025.', 'The state Inspector General for Education reported $16.8 million in roofing contracts with no cost analysis. PGCPS says the work had no documented problems and new rules began Aug. 24, 2026.'], ['acfr', 'cr27', 'ola25', 'oige']),
 ('County Council and County Executive', 'Wrote the promise, counted the money inside, then widened the half.',
  ['The 2015 law says casino money for education must supplement, not supplant.', 'The county budget book says its school contribution includes MGM related revenues.', 'In fiscal year 2025 the county paid exactly the legal minimum.', 'In 2024 the Council added senior programs and nonprofit grants to the education half. Council Members Edward Burroughs and Calvin Hawkins proposed it. County Executive Angela Alsobrooks signed it.'], ['cb33', 'bb26', 'moe25', 'cb32']),
 ('The State of Maryland', 'A smaller part. It writes the rules.',
  ['State aid to the school system keeps rising: $93.4 million more in direct aid for fiscal year 2027.', 'The Governor\'s budget proposed shifting part of teacher retirement costs to counties: $5.7 million for Prince George\'s.', 'In 2018 the state fixed this same problem for state casino money. There is no matching county rule beyond the 2015 law.'], ['dls27', 'q1']),
]
RECORDS = [
 ('The county\'s math showing casino money is on top of the legal minimum, by year, since fiscal year 2017', 'Office of Management and Budget; County Council'),
 ('A written legal opinion on whether Section 2 of CB-33-2015 is still in force and how it is applied', 'Office of Law; County Council'),
 ('Grant agreements, scopes of work and reports for every dollar counted as "Senior Programs" under the 50% rule', 'County Council; Office of Finance'),
 ('How the 25% Local Impact Grant share for Crossland High School or youth job programs was spent in fiscal years 2026 and 2027', 'County Council; Office of Management and Budget'),
 ('The school board\'s plan, with dates, for rebuilding its savings', 'PGCPS Budget and Management Services; Board of Education'),
]
QUESTIONS = [
 'If casino money must supplement, not supplant, how can it count toward the legal minimum?',
 'Is Section 2 of the 2015 law still in force after the 2022 and 2024 amendments? If not, when was it repealed and who voted?',
 'Why did the additional county contribution go from $63.7 million to $0 in the same year federal relief money was ending?',
 'Who received the senior program dollars counted in the education half, and what did they deliver?',
 'What did the school board know about its falling savings when it approved each budget?',
]
THEIRS = [
 ('W', 'Council Member Edward Burroughs, who proposed the 2024 bill, described its intent as "to provide an opportunity to support youth and seniors and the necessary flexibility." A representative of County Executive Angela Alsobrooks\'s office told the committee the administration supported the bill.', ['cb32']),
 ('V', 'The county met the state\'s legal minimum for school funding in fiscal year 2025 and paid about $55.7 million above it in fiscal year 2026.', ['moe25']),
 ('W', 'PGCPS lists the end of federal relief money, rising costs, falling enrollment and a $102 million pay investment as causes of its budget gap.', []),
]

# which office gets which request (keys from cases.C); PGCPS item has no verified records contact yet
ASK = {'omb': [0, 3], 'law': [1], 'council': [2]}
