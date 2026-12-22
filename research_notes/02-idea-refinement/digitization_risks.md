# Digitization trends, risks and data sources for an Indian MSME government-contractor money-recovery startup (security deposits / retention, PBGs, EMD refunds, delayed running bills)

Research date: 22 Dec 2026. India only. Everything not backed by a link is marked as inference or listed under Gaps. Search coverage was limited (about 20 tool calls), so absence of evidence is noted where relevant rather than read as evidence of absence.

## Q1. Central systems: PFMS, GeM (payments, ePBG, e-EMD), CPPP/GePNIC, NeSL e-BG, SNA-SPARSH. What do they give the contractor, and do they speed up or slow down payment?

### Takeaway
Central digitization is real but built for the government's cash management and the bank's guarantee lifecycle, not for the contractor's view of "what is owed to me and when". NeSL e-BG is the strongest structural change (a digital, API-trackable lifecycle for guarantees, with 38 banks and integration into GeM, GePNIC and some state portals). PFMS gives contractors little: its public tracker is built for DBT beneficiaries, and no contractor bill-status tracker turned up. SNA-SPARSH (just-in-time release of Centrally Sponsored Scheme funds) is built to cut idle state float, which plausibly makes contractor payments on CSS-funded works depend on the claim-and-release cycle. No source measured its effect on contractor payment times.

### Cited Findings
**PFMS**
- PFMS's public "Payment Status" menu holds a "DBT Status Tracker" (search by beneficiary code or DBT-MIS application ID) and a "Know Your Payment" check by bank account number. The guides describe these for scheme beneficiaries. Logins are mainly for government offices. — [Bajaj Finserv explainer](https://www.bajajfinserv.in/investments/pfms-beneficiary-status); [Fincover](https://www.fincover.com/te/blog/pfms-login-payment-status/)
- No source described a contractor- or vendor-specific bill-status tracker in PFMS. The search summary's advice was to ask the paying department. — (absence of evidence across the search results above; see Gaps)

**SNA-SPARSH / just-in-time (JIT) release**
- The Department of Expenditure notified SNA-SPARSH by OM dated 13 July 2023. It moves Centrally Sponsored Scheme (CSS) funds just in time through an integrated PFMS, State IFMS and RBI e-Kuber chain, with the stated aims of better cash management and less idle float in state accounts. — [DoE letter to Chief Secretaries, 13.07.2023](https://doe.gov.in/files/public-finance-state-cna-sna-document/Letter_Dated_13_07_202_To_ALL_Chief_Secretaries_Principal_Secretaries.pdf)
- Mechanism: the Centre's share is released only when the implementing agency incurs actual expenditure and raises a claim. — [DoE OM 10.06.2025](https://doe.gov.in/files/circulars_document/OM_dated_10062025_to_all_secys.pdf)
- A DoE OM of 10 June 2025 lists CSS (an annexure of about 37 schemes) to be run on the model from 1 July 2025. All states and 3 UTs with legislature were reported as releasing CSS funds via SNA-SPARSH. — [DoE OM 10.06.2025](https://doe.gov.in/files/circulars_document/OM_dated_10062025_to_all_secys.pdf)
- CGA issued a revised SOP for the SNA-SPARSH workflow on 14 Aug 2025 and a DoE OM on SNA-SPARSH dated 10 March 2026 (year-end handling for 2025-26). — [CGA SOP 14.08.2025](https://cga.nic.in//writereaddata/file/SOPrevisedworkflowSNASPARSH95dt14082025.pdf); [DoE OM 10.03.2026 via DAHD](https://dahd.gov.in/sites/default/files/2026-03/DOE-OM-Dated10-03-2026iroSNA-SPARSH.pdf)
- A CAG presentation on strengthening the CSS regulatory framework (Sept 2025) exists, but I did not read its findings on payment delays. — [CAG/SAI deck 11.09.2025](https://saiindia.gov.in/uploads/media/GOI-Strengthening-Regulatory-Frameowrk-CSS-11-09-2025-v8-2-068ceb197684627-82893644.pdf)

**GeM (payments, e-EMD, ePBG)**
- GeM FAQ: EMD validity is set at bid offer validity plus 45 days. — [GeM FAQs](https://gem.gov.in/userFaqs)
- e-BG (EMD/ePBG) through partner banks is the one seller-facing charge on GeM in the bank MoUs. The first MoU year is free, then a negotiated rate applies. — [GeM–PNB MoU](https://assets-bg.gem.gov.in/resources/pdf/pnb-mou.pdf); [GeM–Bank of Maharashtra MoU](https://assets-bg.gem.gov.in/resources/pdf/BankofMaharastra.pdf)
- EMD refund "normally within 15 days of bid finalization", returned by the original payment method. Weak source (consultancy blog), not confirmed against GeM. — [TendersPlus blog](https://tendersplus.com/blogs/emd-in-gem-payment-process)
- ePBG stays valid until delivery or the end of warranty and is released or cancelled after the contract obligations are met. Secondary source. — [Tata AIG explainer](https://www.tataaig.com/knowledge-center/sme-insurance/epbg-gst-and-threshold-limits-on-gem-portal)
- A GeM payment-failure case (published 9 Jan 2026): a central PSU buyer had 35 days to pay after the CRN. It did not pay, ignored GeM's show-cause notice and a DO letter, and GeM Customer Support said it "could not compel payment". The case was unresolved for more than 6 months. — [Swarajya, 9 Jan 2026](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)
- GeM's incident-management process lets buyers and sellers raise incidents against each other, with escalation after 7 days. — [GeM incident management policy v14.1](https://assets-bg.gem.gov.in/resources/pdf/incident_management_policy_v14.1.pdf)

**NeSL e-BG (electronic bank guarantees)**
- The NeSL e-BG platform has run since 2022 and has enabled issuance by 38 participating banks. NeSL Circular NeSL/DDE/2026/235 is dated 5 May 2026. — [IndiaLaw analysis, May 2026, updated Aug 2026](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/)
- NeSL's post-issuance APIs are deployed on GeM, GePNIC and "various State Government portals": a Notification API (real-time e-BG status), a Document Pull API and an Event Request API (beneficiaries raise post-issuance requests). Via Entity Locker (NeGD/MeitY; MoU signed at GFF 2025) the lifecycle is visible: issuance, amendment, renewal, partial or full invocation, cancellation, closure, court injunctions. — [IndiaLaw](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/); [Mondaq on NeSL–Entity Locker](https://www.mondaq.com/india/financial-services/1787030/digital-transformation-of-bank-guarantees-nesls-integration-of-electronic-bank-guarantees-with-entity-locker)
- The article describes no government-wide mandate for e-BG. — [IndiaLaw](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/)
- Department-level adoption examples: DG Shipping adopted e-BG for all its tenders and contracts (Office Order 134 of 2025, Nov 2025), with an SOP covering issuance, renewal, invocation and closure. — [DGS office order](https://betadgs.dgshipping.gov.in/download/1764045242_692531ba86f21_office-order-134-of-2025-001.pdf)
- CBIC (customs): e-BG linkage with NeSL (Feb 2025), carried into a JNCH public notice of 1 Jan 2026. — [JNCH Public Notice 01/2026](https://www.jawaharcustoms.gov.in/pdf/PN-2026/Public%20Notice-01-2026%20dated%2001.01.2026%20(1).pdf)
- WDRA lists banks onboarded for NeSL e-BG (as of 16 Apr 2025). — [WDRA e-BG requirement, 27.08.2025](https://wdra.gov.in/documents/d/wdra/ebg_requirement-27-08-2025)
- Punjab (2023) directed use of e-BG; amendments and invocations can be handled online through an entity login on the NeSL portal. — [Punjab DGRPG office order](https://dgrpg.punjab.gov.in/wp-content/uploads/2023/08/Office-Order-eBG.pdf)

**CPPP / GePNIC award data**
- I could not verify what award-of-contract (AOC) data CPPP publishes. The guessed URL eprocure.gov.in/cppp/resultoftenders returned HTTP 404, and searches returned only a commercial data broker selling "CPPP awarded contracts data" (recipient name, award amount, location). — [BizProspex listing](https://bizprospex.com/product/government-contract-award-winners-data/) (commercial; unverified)

### Inferences
- e-BG converts the PBG side of the problem into a structured, queryable object: status, expiry and closure events exist as data. A startup can likely see a contractor's live e-BGs (with consent) through the issuing bank or NeSL/Entity Locker rather than chase paper. This is the most "pluggable" central data source for the PBG wedge. It does not force the beneficiary department to release or close a BG on time. Closure still needs an officer's action. (Inference from the API list. No source on how often departments close e-BGs on time.)
- PFMS and SNA-SPARSH improve government visibility of funds, not contractor visibility of bills. SNA-SPARSH gates the Centre's share on actual expenditure and claims, so contractor payments on CSS-funded works may sit behind state-share and claim cycles, especially near year-end (hence the March 2026 year-end OM). This is plausible but unmeasured. Treat it as a hypothesis to test in customer interviews.
- GeM digitizes EMD and ePBG mechanics, but the Swarajya case shows the platform cannot force a buyer to pay. Collection and escalation work remains even on the most digital channel.

### Gaps
- No primary source on whether PFMS exposes any contractor-facing bill or payment status (beyond DBT and Know Your Payment by account number).
- No national e-BG issuance or adoption figures (count or value), and no data on how many government beneficiaries actively close or cancel e-BGs. NeSL's own site (nesl.co.in) was not fetched.
- No official GeM document on e-EMD auto-refund timing or ePBG release workflow and timelines. The 15-day EMD claim comes from a blog only.
- No evidence (for or against) that SNA-SPARSH lengthened contractor payment cycles. News searches on this returned nothing relevant.
- CPPP/GePNIC AOC public fields and bulk-download availability: unverified.

## Q2. State systems (IFMS, e-billing, works accounting). Can contractors see bill status online? Any online security-deposit refund tracking?

### Takeaway
States vary widely, and none I found offers a public, contractor-facing tracker for security-deposit or retention refunds. Andhra Pradesh's CFMS advertises online bill submission and tracking. Telangana has a supplier bill-processing system with online reports and query-and-reply. Karnataka has integrated Khajane-II with e-procurement for works bills. Kerala's KIIFB offers contractor bill status by OTP login. Maharashtra's BEAMS is a budget and expenditure system with no confirmed contractor view. The largest arrears sit in exactly these states (Karnataka, Maharashtra, Telangana), so digitization has not removed the money problem. It has mostly digitized the queue.

### Cited Findings
- Andhra Pradesh CFMS describes online bill submission, processing, tracking and payment. — [CFMS AP overview](https://cfms.ap.gov.in/about.html)
- A CAG report on AP's CFMS (2024, English and Telugu editions) exists. I did not extract its findings. — [CAG CFMS report 2024](https://cag.gov.in/uploads/download_audit_report/2024/CFMS_English_Report-0673fd6a92c4f42.70978531.pdf)
- Telangana: a Bill Processing System (by CGG) aims to credit supplier accounts "without unjustified delay" and lists online reports and a query-and-reply workflow for suppliers. — [CGG Bill Processing System](https://cgg.gov.in/it_project/bill-processing-system/); [Telangana Finance portal project](https://www.cgg.gov.in/it_project/finance-department-portal-telangana/)
- Karnataka: a Sept 2025 state finance secretaries' conference deck says Khajane-2 and e-Procurement are integrated to digitize works-bill processing. No public contractor lookup is described. — [Karnataka deck, 19.09.2025](https://saiindia.gov.in/uploads/media/Karnataka-Second-Conference-of-State-Finance-Secretaries-19092025-068ceb1f0363c91-64620654.pdf)
- Kerala KIIFB: contractors on KIIFB-funded works can check bill status by registered mobile number plus OTP. — [status.kiifb.org](https://status.kiifb.org/)
- Rajasthan IFMS was featured by NIC Informatics (July 2025). Details were not extracted. — [NIC Informatics, IFMS Rajasthan](https://informatics.nic.in/files/websites/july-2025/ifms-rajasthan.php)
- Maharashtra: BEAMS sits within the state's integrated financial system (alongside GRAS and Sevaarth). Public contractor bill tracking is not confirmed. — (search summary of Maharashtra finance links; no primary page fetched, so unverified)
- Arrears in these same states (association claims, not government-verified):
  - Karnataka State Contractors' Association: about Rs 32,000 cr pending (Sept 2025), Rs 33,000 cr (Oct–Nov 2025, with a 1 Dec work-halt threat), Rs 37,370 cr (Jan 2026, statewide work-stoppage threat), about Rs 38,000 cr (Sept 2026). — [Organiser Sept 2025](https://organiser.org/2025/09/29/318369/bharat/karnataka-contractors-body-alleges-corruption-doubled-under-siddaramaiah-rs-32000-crore-bills-pending/); [The News Minute](https://www.thenewsminute.com/karnataka/karnataka-contractors-threaten-to-halt-work-if-rs-33000-cr-dues-not-cleared-by-dec-1); [The News Minute, Rs 37,370 cr](https://www.thenewsminute.com/amp/story/karnataka/karnataka-contractors-body-warns-of-statewide-stir-if-govt-fails-to-clear-rs-37370-crore-dues); [Deccan Herald](https://www.deccanherald.com/india/karnataka/contractors-give-karnataka-govt-ultimatum-overrs-37000-crore-dues-3878792); [Telangana Today, Rs 38,000 cr, Sept 2026](https://telanganatoday.com/karnataka-contractors-seek-release-of-rs-38000-crore-pending-bills)
  - Maharashtra: contractors' association and the engineers' federation claimed over Rs 80,000 cr unpaid. Contractors stopped work from 5 Feb 2025. A separate report put the figure at Rs 89,000 cr unpaid for over a year, and coverage blamed pre-poll schemes. — [Business Standard, Jul 2025](https://www.business-standard.com/india-news/maharashtra-contractors-protest-unpaid-dues-government-projects-125070500499_1.html); [Free Press Journal, Rs 80,000 cr](https://www.freepressjournal.in/business/maharashtra-contractors-warn-of-massive-protest-80000-crore-dues-still-unpaid); [FPJ, Rs 89,000 cr](https://www.freepressjournal.in/business/contractors-working-on-maharashtra-government-projects-claim-payments-totalling-89000-crore-unpaid-over-a-year)
  - Telangana: about Rs 1,000 cr in pending bills, including Rs 505 cr owed to small contractors (Aug 2025). BAI Telangana counted about 8,000 small bills worth about Rs 800 cr and threatened work suspension from 1 Dec 2025. — [Telangana Today](https://telanganatoday.com/civil-contractors-in-telangana-lose-hope-on-state-government-as-pending-bills-pile-up); [Telangana Today, BAI](https://telanganatoday.com/builders-association-threatens-work-suspension-in-telangana-from-dec-1-over-pending-bills)
- CAG annual reviews of state accounts flag PWD "lapsed deposits": deposits more than 3 years old not remitted to the government receipt head, plus "deposits not lapsed (unclaimed exceeding 3 years)" as on 31-03-2022. — [CAG Annual Review 2022-23](https://cag.gov.in/uploads/ae_state_accounts/ANNUAL-REVIEW-2022-23-13122023-0658cf6c9f34983-79966956.pdf); [CAG Annual Review 2024-25](https://cag.gov.in/uploads/media/ANNUAL-REVIEW-2024-25-final-printing-1-06a5f18778e6763-79256708.pdf)
- An older CAG inspection para on "non-credit of unclaimed Earnest Money Deposit/Security Deposits" was still unsettled as of 4 May 2023. — [CAG para (Science Congress)](https://sciencecongress.nic.in/pdf/CAG_Para.pdf)

### Inferences
- The CAG "lapsed deposit" mechanism is central to the security-deposit wedge. Unclaimed deposits older than 3 years are swept into government receipts, after which recovery likely needs a refund-of-lapsed-deposit sanction, which is harder. A startup that alerts contractors before the 3-year lapse has a concrete, time-bound value proposition. (Inference; the exact lapse rules vary by state treasury code and should be verified per state.)
- State e-billing systems are the closest thing to plug-in data for running bills, but they are login-gated (contractor credentials or OTP). Access would mean contractors sharing credentials or the startup screen-reading on their behalf. That is fragile, and possibly against portal terms.
- Huge arrears (Karnataka about Rs 38k cr, Maharashtra Rs 80–89k cr) show that the main bottleneck for running bills is fiscal space, not information. Software cannot fix it (see Q5).

### Gaps
- No evidence of any state with an online security-deposit or retention refund tracker for contractors.
- No primary confirmation of contractor-facing features in Karnataka Khajane-II, Maharashtra BEAMS or e-works, UP Koshvani or Tamil Nadu IFHRMS. These were not searched individually because of the tool budget.
- No state-level figures for deposits held or lapsed in PWD deposit heads (the CAG State Finances Audit Reports per state would have these).

## Q3. Account Aggregator, GST data and Tally: could a startup get consented access to contractor bank statements and GST invoices to automate reconciliation?

### Takeaway
Not directly as an unregulated startup. The AA framework only lets entities registered with and regulated by a financial-sector regulator act as Financial Information Users (FIUs). GSTN has been a live FIP since July 2023 (GSTR-1 and GSTR-3B), but the data flows to regulated FIUs, typically lenders. A recovery startup would need to partner with a regulated FIU (an NBFC or bank, possibly the TReDS or financing partner) or fall back on contractor-uploaded statements, GSTN-authorised GSP/ASP APIs, or Tally exports.

### Cited Findings
- RBI AA directions define an FIU as an entity registered with and regulated by a financial-sector regulator. GST returns (GSTR-1, GSTR-3B) are listed as financial information, with GSTN as an FIP. — [RBI Master Direction NBFC-AA](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12936); [RBI draft RE-wise directions](https://rbi.org.in/scripts/BS_ViewREwiseDraftDirections.aspx?id=233)
- Department of Financial Services (page updated to 31.03.2026): 989 financial institutions live as FIU, 17 companies with RBI AA registration. — [DFS AA framework page](https://financialservices.gov.in/beta/en/account-aggregator-framework)
- GSTN went live as an FIP on 28 July 2023. Consent is given by the Primary Authorised Signatory whose mobile number is seeded in GSTN. Each session is capped at 5 MB, and AAs cannot store data. — [Sahamati GST-as-FIP deep dive (Aug 2023)](https://sahamati.org.in/wp-content/uploads/2023/08/Refresher-session-18th-Aug-__-GST-as-FIP-on-AA_Deep-Dive_Sahamati-v2-August.pdf); [Business Standard (Dec 2022)](https://www.business-standard.com/article/finance/lenders-ecosystem-players-upbeat-about-gstn-being-added-to-aa-network-122120501002_1.html)
- Sahamati's March 2025 adoption update still listed "MSME lending using GST" under upcoming use cases. — [Sahamati AA adoption update, Mar 2025](https://sahamati.org.in/wp-content/uploads/2025/05/Account-Aggregator-Adoption-update-for-website-Mar-25.pdf)

### Inferences
- Practical routes, ordered by feasibility:
  1. Contractor-uploaded bank statement PDFs and Tally exports. Simplest, but adds parsing burden.
  2. A partnership with a regulated FIU (NBFC or bank), framed as financing against stuck receivables and deposits. This route also fits a monetisation path: lending against retention or PBG release.
  3. GST e-invoice and GSTR data via a GSP or ASP licence or partner.
  4. Tally: TallyPrime exposes an XML-over-HTTP and ODBC interface (well known, but not verified in this research), so a local connector could read ledgers for receivables and retention accounts.
- GST data alone will not show retention or SD deducted. Those appear in the department's bill or measurement-book deductions and in the contractor's ledger, if the contractor books them. Bank statements show net credits. Reconciliation therefore needs the government bill or abstract document as the source of truth, which brings the OCR problem back (Q5).

### Gaps
- Whether RBI's 2025 consolidated AA directions changed FIU eligibility: the RBI pages carry both "draft" and issued versions, and I could not confirm the final text.
- GSP/ASP licensing requirements and cost for a startup: not researched.
- Tally API capabilities: not verified with a source in this pass.

## Q4. Trend: is digitization shrinking the "forgotten deposit" problem or leaving it untouched?

### Takeaway
Split picture. Digitization is shrinking the problem for new, central, GeM-routed goods procurement: e-EMD and e-BG with defined validity, NeSL e-BG lifecycle APIs, and department e-BG mandates (DGS, CBIC). It barely touches works contracts in state PWDs, older contracts, cash or DD security deposits and retention deducted from running bills, or the fiscal-arrears problem. The size of state arrears and the CAG findings on long-unclaimed deposits suggest the addressable pool is large, but concentrated in state works and therefore politically exposed.

### Cited Findings
**Evidence the problem is shrinking (in parts)**
- e-BG is in use across 38 banks, with lifecycle APIs on GeM, GePNIC and state portals. — [IndiaLaw](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/)
- Department-wide e-BG adoption: DG Shipping (Nov 2025), CBIC/JNCH (2025–Jan 2026), Punjab (2023). — [DGS](https://betadgs.dgshipping.gov.in/download/1764045242_692531ba86f21_office-order-134-of-2025-001.pdf); [JNCH](https://www.jawaharcustoms.gov.in/pdf/PN-2026/Public%20Notice-01-2026%20dated%2001.01.2026%20(1).pdf); [Punjab](https://dgrpg.punjab.gov.in/wp-content/uploads/2023/08/Office-Order-eBG.pdf)
- GeM EMD validity is formula-bound (bid validity plus 45 days). — [GeM FAQs](https://gem.gov.in/userFaqs)
- DoE's Covid-era relaxation cut performance security to 3% (OM 12.11.2020) for contracts concluded until 31.12.2021, extended to 31.03.2023 (OM 03.12.2021), and kept at 3% for the life of those contracts. Lower security means less money stuck per contract on that vintage. MoRTH treats retention money as part of performance security. — [DoE Performance Security OM](https://doe.gov.in/files/circulars_document/Performance_Security.pdf); [MoRTH circular 18.05.2022](https://morth.gov.in/sites/default/files/comprehensive_compendium_circular/130.211-18.05.2022%20performance-security-with-enclosure.pdf)

**Evidence the problem persists or grows**
- State works arrears (association claims): Karnataka about Rs 38,000 cr (Sept 2026), Maharashtra Rs 80,000–89,000 cr (2025), Telangana about Rs 1,000 cr (2025). — see Q2 sources
- MSME Samadhaan (Rajya Sabha reply, Mar 2026): 2,56,892 cases worth Rs 55,244.26 cr filed up to Dec 2025, Rs 22,096.62 cr still outstanding. CPSE-reported dues are Rs 21,137.88 cr, with Rs 2,406.46 cr pending (to Feb 2026). — [KNN India on CPSE dues](https://knnindia.co.in/news/newsdetails/msme/over-rs-2400-crore-msme-dues-pending-from-cpses); [PIB MSME release](https://pib.gov.in/PressReleasePage.aspx?PRID=2302977)
- A conflicting figure: Rs 31,039.28 cr in pending applications as of Dec 2025, with "nearly 40%" of delayed payments owed by government agencies and PSUs (GAME/FISME/C2FO Delayed Payments Report 3.0). — [Swarajya, Jan 2026](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)
- From 15 Oct 2025, new MSME delayed-payment cases are filed through a new ODR portal (launched 27 Jun 2025), so Samadhaan totals may undercount. — [PIB MSME](https://pib.gov.in/PressReleasePage.aspx?PRID=2302977) (as summarised in search results)
- Unclaimed and lapsed EMD and SD in PWD deposit heads are a recurring CAG observation (2002 appendix, 2011-12 para still open in 2023, 2022-23 and 2024-25 annual reviews). — [CAG 2002 appendix](https://cag.gov.in/uploads/old_reports/union/union_compliance/2002/Post/2002_book1/appendix21.htm); [CAG para](https://sciencecongress.nic.in/pdf/CAG_Para.pdf); [CAG Annual Review 2024-25](https://cag.gov.in/uploads/media/ANNUAL-REVIEW-2024-25-final-printing-1-06a5f18778e6763-79256708.pdf)

### Inferences
- The startup's moat shrinks fastest in GeM goods (EMD and ePBG are digital, short-dated and platform-tracked) and survives longest in state and municipal works contracts: SD and retention deducted from RA bills, paper BGs from pre-e-BG years, release tied to defect-liability completion certificates.
- e-BG is a double-edged trend. It makes PBG tracking cheap enough for banks, NeSL or Entity Locker to offer as a free feature, which competes with a startup's tracker. But it also creates an API the startup can build on. Expect "PBG expiry tracking" alone to commoditise. "Getting the department to sign the release" will not.
- Lower performance-security rates (3% on the 2020–23 vintage) slightly reduce the stuck amount per contract on that cohort.

### Gaps
- No quantified national figure for money stuck specifically in security deposits, retention or PBGs (as distinct from running-bill arrears). The CAG State Finances Audit Reports (deposit heads 8443 "Civil Deposits") would be the source. Not fetched.
- Whether the 3% performance-security relaxation was extended beyond 31.03.2023 for general procurement: unconfirmed.

## Q5. Risks: data quality, bureaucratic bottlenecks, legal (agent, "liaison" perception, DPDP), concentration and political risk, LLM/OCR accuracy on Indian documents

### Takeaway
The hardest risks are not technical. Release depends on an officer's sanction and on state treasury cash. Arrears are tied to state fiscal stress and election-year welfare spending, which no software fixes. Legally, DPDP's core obligations start around 13–14 May 2027 (18 months after the 14 Nov 2025 notification), so a startup building now must design for consent, purpose limitation and breach reporting from day one. Indic OCR has improved sharply: vendor-claimed word accuracy is about 87% (Sarvam Vision 2.1 on its 22-language benchmark). That is still not good enough for unattended extraction of amounts and dates from scanned government bills, so a human-in-the-loop step stays necessary.

### Cited Findings
**(1) Data access and document quality**
- State bill systems are login or OTP gated (KIIFB OTP lookup, Telangana supplier query workflows). No public APIs were found. — [status.kiifb.org](https://status.kiifb.org/); [CGG Bill Processing System](https://cgg.gov.in/it_project/bill-processing-system/)
- CAG reports and treasury documents are often bilingual or in the regional language (for example, the CAG's AP CFMS report has a Telugu edition). — [CAG CFMS Telugu report](https://cag.gov.in/uploads/download_audit_report/2024/CFMS_Telugu_Report-0673fdcca6e7367.06619133.pdf)

**(2) Bureaucratic bottlenecks software cannot solve**
- GeM told a seller it "could not compel payment" from a central PSU that ignored a show-cause notice and a DO letter for more than 6 months. — [Swarajya, Jan 2026](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)
- Under the MSMED Act, delayed-payment interest is compound at 3 times the RBI bank rate. That is a legal lever, but in practice cases go through Samadhaan or ODR and MSEFCs, and Rs 22,097 cr remained outstanding by Dec 2025. — [Swarajya](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers); [KNN India](https://knnindia.co.in/news/newsdetails/msme/over-rs-2400-crore-msme-dues-pending-from-cpses)
- Karnataka contractors allege that "commission" demands have doubled alongside pending bills (a partisan source). This shows that release is entangled with rent-seeking allegations. — [Organiser, Sept 2025](https://organiser.org/2025/09/29/318369/bharat/karnataka-contractors-body-alleges-corruption-doubled-under-siddaramaiah-rs-32000-crore-bills-pending/); [Organiser, Oct 2025](https://organiser.org/2025/10/19/321750/bharat/karnataka-contractors-up-in-arms-against-state-govt-over-corruption-commission-and-non-payment-of-bills/amp/)

**(3) Legal: DPDP Act 2023 and Rules 2025**
- The DPDP Rules 2025 were notified on 14 Nov 2025 (PIB; Khaitan via Mondaq says 13 Nov). Rules 1, 2 and 17–21 took effect immediately. Rule 4 (Consent Manager registration) applies after 12 months (about Nov 2026). Rules 3, 5–16, 22 and 23 (notice, security safeguards, breach intimation, retention, children's data, Significant Data Fiduciary duties and others) apply after 18 months (Mondaq gives 13 May 2027). The IT Act SPDI Rules 2011 continue in the interim. — [PIB document](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [Mondaq/Khaitan highlights](https://www.mondaq.com/india/privacy-protection/1707558/digital-personal-data-protection-rules-2025-highlights); [YourStory](https://yourstory.com/2025/11/digital-personal-data-protection-dpdp-rules-2025-rollout-over-18-months); [SCC Online](https://www.scconline.com/blog/post/2025/12/26/digital-personal-data-protection-rules-2025-key-highlights/)
- NeSL's e-BG and Entity Locker integration explicitly requires banks to take applicant consent under the DPDP Act "wherever applicable". This signals that the guarantee-data ecosystem expects DPDP consent flows. — [IndiaLaw](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/)

**(4) Concentration and political risk**
- Maharashtra arrears (Rs 80,000–89,000 cr) were blamed by contractors and engineers on pre-poll welfare schemes. Work stopped from 5 Feb 2025. — [Free Press Journal](https://www.freepressjournal.in/amp/mumbai/maharashtra-news-80000-crore-pending-dues-stall-state-projects-contractors-and-engineers-warn-of-statewide-protest-blame-pre-poll-schemes); [Business Standard](https://www.business-standard.com/india-news/maharashtra-contractors-protest-unpaid-dues-government-projects-125070500499_1.html)
- Karnataka arrears grew from about Rs 32k cr (Sept 2025) to about Rs 38k cr (Sept 2026) despite repeated CM assurances. — see Q2 sources

**(5) LLM / OCR accuracy on Indian documents**
- Sarvam Vision 2.1 (vendor-reported, 2026): 87.39% overall word accuracy on Sarvam's Indic OCR Bench (22 scheduled languages). Reported comparators: Bodhan Indic-OCR 84.94%, Gemini 3.6 Flash 79.35%, Google Cloud Vision 71.76%, GPT 6 Astra 63.69%. On English document parsing (OmniDocBench v1.6) it scored 94.97 vs 96.01 for PaddleOCR-VL 1.6. — [AIM on Sarvam Vision 2.1](https://analyticsindiamag.com/ai-news/sarvam-launches-vision-21-with-improved-document-intelligence-across-22-indian-languages); [Sarvam blog, Vision 2.1](https://www.sarvam.ai/blogs/sarvam-vision-2-1)
- The benchmark sample count is inconsistent between releases (20,267 at launch vs 6,909 in the public release). Sarvam acknowledged weaknesses: Bengali mistranslations and weaker instruction following in low-resource languages. — [Sarvam Vision blog](https://www.sarvam.ai/blogs/sarvam-vision); [AIM](https://analyticsindiamag.com/ai-news/sarvam-vision-beats-gemini-gpt-on-indic-ocr-across-22-indian-languages)

### Inferences
- About 87% word accuracy means roughly 1 word in 8 is wrong on mixed Indic text. For money fields (bill amounts, deduction lines, dates, BG numbers) the startup must validate arithmetic (gross minus deductions equals net), cross-check against bank credits, and route low-confidence fields to a human. Promising "fully automated" extraction would be risky.
- DPDP: many small contractors are sole proprietors, so their bank statements, PAN and Aadhaar-linked documents are personal data, and the startup becomes a Data Fiduciary. Core duties bind from about May 2027, which is inside a 12–18-month startup horizon. Breach notification and retention limits need to be designed in now.
- "Liaison" perception: a product that "follows up with government offices" on a contractor's behalf can look like a facilitation agency and may sit near bribery-adjacent workflows (the Karnataka commission allegations). The safer positioning is documentation, deadlines, formal letters, RTI, Samadhaan/ODR and MSEFC filings, with no in-person "managing" of officers. (Inference; no legal source found.)
- Concentration: a business built on Karnataka and Maharashtra state works rides their fiscal cycle. Recovery rates and fees could stall in budget-crisis years, even as demand peaks.

### Gaps
- No source found on the legal status of private agents representing contractors before government offices (power-of-attorney limits, departmental rules on authorised representatives, Prevention of Corruption Act exposure for intermediaries).
- No independent benchmark for Bhashini OCR or Google Document AI on Hindi or regional-language government forms. No Hindi-only Sarvam figure (the per-language chart was not retrieved).
- No data on what share of contractor records are scanned, handwritten (measurement books) or regional-language.

## Q6. Opportunity signals: 45-day MSME payment, Section 43B(h), TReDS mandate, ODR, e-BG/Entity Locker, budgets 2024–2026. Plus the data sources a startup could plug into.

### Takeaway
Policy pressure on timely MSME payment is strong but aimed mostly at private and CPSE buyers. Section 43B(h) is a tax-deduction lever that does not bind government departments, and TReDS covers CPSEs and companies above a turnover threshold, not state PWDs. The most usable signals for this startup are the new MSME ODR portal (Jun/Oct 2025), CPSE TReDS registration, NeSL e-BG/Entity Locker APIs, and the documented scale of state arrears.

### Cited Findings
- Section 43B(h) disallows a buyer's deduction for payments to micro and small suppliers not made within 15 days (no agreement) or 45 days (with agreement). It applies from AY 2024-25 (FY 2023-24 transactions) and does not cover medium enterprises. — [Taxmann analysis](https://www.taxmann.com/post/blog/analysis-practical-insights-into-section-43bh-regarding-disallowance-of-delayed-payments-to-mses/); [KPMG](https://assets.kpmg.com/content/dam/kpmg/in/pdf/2024/06/boards-imperative-in-implementing-clause-h-under-section-43b-for-msmes.pdf)
- A Ministry of MSME notification (Nov 2024) requires companies with turnover above Rs 250 cr, and all CPSEs, to register on TReDS by 31 Mar 2025. A March 2025 report says Rs 500 cr instead. This conflict is unresolved. — [Taxmann](https://taxmann.com/post/blog/companies-with-turnover-above-rs-250-crore-must-get-onboarded-on-trade-receivables-discounting-platforms); [Outlook Business](https://www.outlookbusiness.com/industry/firms-with-rs-250-crore-turnover-rush-to-register-on-treds-as-march-31-deadline-nears); [Angel One](https://www.angelone.in/news/market-updates/government-mandates-treds-for-msme-invoice-settlement-by-cpses)
- MSME ODR portal launched 27 Jun 2025, and all new delayed-payment cases go through it from 15 Oct 2025. CPSE-reported MSME dues were Rs 2,406.46 cr pending as of Feb 2026. — [PIB MSME](https://pib.gov.in/PressReleasePage.aspx?PRID=2302977); [KNN India](https://knnindia.co.in/news/newsdetails/msme/over-rs-2400-crore-msme-dues-pending-from-cpses)
- NeGD and NeSL MoU (GFF 2025) to link Entity Locker with NeSL's DDE/e-BG platform. — [Mondaq](https://www.mondaq.com/india/financial-services/1787030/digital-transformation-of-bank-guarantees-nesls-integration-of-electronic-bank-guarantees-with-entity-locker); [Paytm blog](https://paytm.com/blog/news/india-digital-e-bank-guarantees-negd-nesl-partnership)
- The GAME, FISME and C2FO Delayed Payments Report 3.0 estimates MSME delayed payments at Rs 7.34 lakh cr (Mar 2024), down from Rs 8.27 lakh cr (2023) and Rs 10.7 lakh cr (2022, peak), inflation-adjusted, with about 40% owed by government agencies and PSUs. — [Swarajya](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)

### Inferences
- Section 43B(h) is an income-tax deduction rule. Government departments are not taxable businesses claiming such deductions, so it gives contractors no leverage against PWDs or treasuries. Its effect is limited to private and CPSE main contractors paying MSE sub-contractors. That is an adjacent wedge: MSE sub-contractors of large EPC firms working on government projects, where 43B(h) does bite. (Inference; verify with a tax advisor. Also check how the Income-tax Act 2025, effective 1 Apr 2026, carries the clause.)
- TReDS helps when the buyer is a CPSE or a large company. It does not help with state PWD bills, security deposits or BGs.
- Possible monetisation tie-in: financing against confirmed-but-unpaid bills or retention due for release, through a regulated partner (which also unlocks AA data, Q3).

#### Plug-in data sources (summary; access status)
- NeSL e-BG / Entity Locker: post-issuance Notification, Document Pull and Event APIs; consent-based via bank or entity. Best structured source for PBG tracking. [IndiaLaw](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/)
- GeM seller dashboard: orders, CRN, payment status, EMD and ePBG. Contractor login only; no public API found.
- CPPP and state e-procurement (GePNIC) award data: public award results probably exist, but fields and bulk access are unverified.
- State IFMS and e-billing (AP CFMS, Telangana bill system, KIIFB OTP status, Karnataka Khajane-II): login-gated; credential sharing would be needed. [CFMS](https://cfms.ap.gov.in/about.html); [KIIFB](https://status.kiifb.org/)
- PFMS "Know Your Payment" (by account number): public. Contractor utility unverified. [Bajaj Finserv](https://www.bajajfinserv.in/investments/pfms-beneficiary-status)
- GSTN via AA: only through a regulated FIU partner. [Sahamati](https://sahamati.org.in/wp-content/uploads/2023/08/Refresher-session-18th-Aug-__-GST-as-FIP-on-AA_Deep-Dive_Sahamati-v2-August.pdf); [DFS](https://financialservices.gov.in/beta/en/account-aggregator-framework)
- MSME Samadhaan / ODR: filing channel for escalation (interest at 3 times the bank rate); the startup could prepare filings for the contractor.
- Tally (contractor books): local XML/ODBC connector (unverified).
- CAG State Finance Audit Reports: market sizing for deposit heads and lapsed deposits. [CAG Annual Review 2024-25](https://cag.gov.in/uploads/media/ANNUAL-REVIEW-2024-25-final-printing-1-06a5f18778e6763-79256708.pdf)

### Gaps
- Budget 2025-26 and 2026-27 announcements specifically on contractor payments, retention or procurement reform: not found in this pass.
- Udyam Assist and ONDC relevance to government contractors: not researched. No evidence they touch deposits or bills.
- Final status of the TReDS threshold (Rs 250 cr vs Rs 500 cr).
- How Section 43B(h) carries over into the Income-tax Act 2025.
