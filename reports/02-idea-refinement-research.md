<div align="center">

# Arrevia

## Report 02 · Idea Refinement

**From "find stuck money" to "close out every finished government contract": the idea, rebuilt on evidence**

| | |
|---|---|
| **Report** | 02 |
| **Date** | 22 December 2026 |
| **Builds on** | Report 01 (Idea Review and v0 Plan) |
| **Stage** | Pre-product: first conversations done, contractors asked to see something |
| **Covers** | Release rules · Size of the problem · Competitors and global analogues · Sharpest customer · Legal pricing and go-to-market · Digitization and risks · Refined v0 |

</div>

---

## Contents

1. [Summary](#1-summary)
2. [How solid each number is](#2-how-solid-each-number-is)
3. [The rules make held money predictable, not hidden](#3-the-rules-make-held-money-predictable-not-hidden)
4. [The money is large, but the forgotten-deposit pool has never been measured](#4-the-money-is-large-but-the-forgotten-deposit-pool-has-never-been-measured)
5. [Nobody owns contract close-out, but a tracker alone is not a moat](#5-nobody-owns-contract-close-out-but-a-tracker-alone-is-not-a-moat)
6. [The sharpest customer is a mid-size works contractor with finished jobs](#6-the-sharpest-customer-is-a-mid-size-works-contractor-with-finished-jobs)
7. [Price the paperwork, never the release](#7-price-the-paperwork-never-the-release)
8. [Digitization is closing the easy part and leaving the hard part](#8-digitization-is-closing-the-easy-part-and-leaving-the-hard-part)
9. [What the evidence changes](#9-what-the-evidence-changes)
10. [Refined positioning](#10-refined-positioning)
11. [Refined v0: what changes from Report 01](#11-refined-v0-what-changes-from-report-01)
12. [Top open questions for contractor conversations](#12-top-open-questions-for-contractor-conversations)
13. [Sources](#13-sources)

---

## 1. Summary

> [!IMPORTANT]
> **Arrevia should become a contract close-out tool for works contractors, not a "stuck money finder".** The deposits and guarantees it targets are released by fixed contract rules that hinge on a few certificates and one date that almost nobody tracks: the day the **final bill** is passed. The product should track that chain for every finished contract, tell the contractor which document is missing, and produce the release request on the contractor's own letterhead. It should be priced as **paperwork and tracking (flat fees)**, not as a share of money "got released", because a fee tied to government releasing money sits close to the criminal offence of influencing a public servant. A lawyer must confirm the pricing before the first paid deal.

The research confirms the core of Report 01 and sharpens it in four ways. First, the release rules are concrete and computable. Under the Central Public Works Department's 2023 contract conditions, a contractor's **security deposit is refunded only after 12 months from completion or after the final bill is passed, whichever is later**, and **80% of the performance guarantee comes back at the provisional completion certificate** ([CPWD GCC 2023](https://iitk.ac.in/iwd/file/2026/18-Civil-D2-2026-27/GCC-2023.pdf)). That "whichever is later" makes the final bill, not the defect period, the real bottleneck. Second, the size of the problem is real but badly measured. Government and PSU buyers account for **34.3% of the ₹55,244 crore claimed on the official MSME Samadhaan portal while filing only 12.8% of cases** ([MSME Samadhaan](https://samadhaan.msme.gov.in/MyMsme/MSEFC/MSEFC_ReportAllPendingAmount.aspx)), yet no source anywhere measures how much security deposit, retention or guarantee money is held past its due date. Third, nobody owns post-award close-out in India, but simple guarantee and EMD trackers already exist and electronic bank guarantees are making guarantee tracking cheap, so the defensible part is the release workflow, not the list. Fourth, the biggest headline numbers, such as the contractor associations' claim of **₹96,000 crore unpaid in Maharashtra** ([Free Press Journal](https://www.freepressjournal.in/mumbai/maharashtra-contractors-strike-over-96000-crore-pending-dues-spreads-to-22-districts-development-projects-paralyzed)), are mostly running bills stuck behind empty state treasuries. Software cannot move that money, and Arrevia should not promise to.

### What changes from Report 01

| Report 01 said | The evidence now says | Change |
|---|---|---|
| Lead with security deposits, retention and bank guarantees for works contractors | Confirmed. MSEs are exempt from EMD but not from performance security, and works holdings run for months to years | **Keep**, and add the final bill as the item to track first |
| Retention and deposits are roughly "a share of each bill" (often quoted as 5–10%) | Retention alone is usually **2.5–5%**. The **combined** holding (performance security plus deposit or retention) is **3–10%** of contract value for central works, about **7.5% in CPWD's model** and about **10% in Railways** | **Correct the figures** (Section 3) |
| Charge a success fee as a share of the money released | A fee contingent on a government officer releasing money resembles "liaison" work, which the Prevention of Corruption Act s.7A targets. Percentage fees for representation raise Advocates Act issues | **Replace** with flat audit and per-dossier fees. Test any success-linked fee only after legal sign-off (Section 7) |
| Revenue share with CAs is a good channel | Chartered accountants are barred by their own rules from fees contingent on results or percentages | **Change** to a flat referral or tool fee for CAs |
| MSMED Act complaint is the last resort | Still true, and weaker than assumed. Government buyers did not respond in about 26,400 of roughly 28,500 government-side cases, and the new ODR portal has resolved only a handful | **Keep as last resort**, never as the pitch |
| Customer: works contractors in state PWD, CPWD, railways, municipal bodies | Narrow to **mid-size (roughly CPWD Class II to IV) works contractors with completed jobs**, and avoid leading with state running-bill arrears | **Narrow** (Section 6) |

---

## 2. How solid each number is

> [!NOTE]
> Every key number in this report carries one of four labels. **Verified** means the primary text or official page was read directly. **Official, via secondary** means a government or Parliament figure read through a news or reprint page. **Reported** means credible news, an industry body, a company's own claim or an association's claim that nobody has checked. **Unverified** means it was seen only in a search snippet, in one weak source, or conflicts with other sources. Unverified items are never presented as settled.

Three items deserve a warning up front, because they are easy to repeat and may be wrong.

| Claim in circulation | Status | What to do |
|---|---|---|
| An "MSMED (Amendment) Act 2026" adds a **section 15A** requiring central PSUs to settle small-supplier invoices through TReDS from 15 Oct 2026 | **Unverified.** One news source only ([transclew](https://transclew.com/news/msme-payment-law-treds-psu-invoices-disputes-wait/)). The gazette text was not read | Do not cite in sales material until the gazette notification is read |
| Pending amount on MSME Samadhaan | **Conflicting.** ₹19,835 crore (official live table), ₹20,438 crore (a recovery firm's analysis), ₹22,096.62 crore (Rajya Sabha reply), ₹22,363.40 crore (Lok Sabha reply), ₹31,039.28 crore (Swarajya). "Pending" is defined differently in each | Quote the official table and name the date. Never quote a single figure as "the" answer |
| Maharashtra contractor arrears | **Association claim, disputed.** ₹89,000–96,000 crore claimed by associations. The state admitted ₹40,287 crore in the Assembly, and the PWD minister cited ₹17,000 crore of PWD bills | Always give the claim and the government figure together |

---

## 3. The rules make held money predictable, not hidden

**Why this matters:** if every rupee held back is released by a written rule tied to a date or a certificate, then "finding" stuck money is mostly arithmetic on the contract. The hard part is knowing which certificate is missing and who must sign it.

A few terms first. **EMD (earnest money deposit, also called bid security)** is a deposit paid with a bid. **Performance security or performance guarantee (PG or PBG)** is usually a bank guarantee given when the contract is signed, to cover bad performance. **Security deposit (SD) or retention** is a share deducted from each running bill and held until the work proves sound. The **defect liability period (DLP)** is the time after completion during which the contractor must fix defects. A **running bill** is an interim bill for work done so far, and the **final bill** closes the contract's accounts.

### Central rules set the ranges

The General Financial Rules (GFR 2017), which govern central ministries, set bid security at **2–5% of estimated value**, with **micro and small enterprises (MSEs) and DPIIT-recognised startups exempt**. Bid security must be returned to losing bidders **no later than the 30th day after the award**, and to the winner on receipt of the performance security. Performance security for goods and services is **3–5%**, and must stay valid **60 days beyond all contractual obligations including warranty** ([GFR 2017, consolidated to 31.07.2024](https://iitk.ac.in/centralstores/data/GFR_2017_Amended_upto_31-07-2024.pdf), verified). For works, a Department of Expenditure memo of 29.12.2023 keeps **performance security plus security deposit or retention at 3% to 10% combined** ([Gconnect summary of the OM](https://www.gconnect.in/news/amendment-general-financial-rules-2017-rule-171i-performance-security.html), reported; the OM itself is a scanned image that could not be read). The MSE exemption covers bid security only. **MSEs still pay performance security** ([DC-MSME FAQs](https://www.dcmsme.gov.in/NewFAQs01022022.pdf), official). This confirms Report 01's call: the EMD problem is shrinking for small firms, and the guarantee and deposit problem is not.

There is also a time-boxed rule worth checking in every old file. A Department of Expenditure memo of 12.11.2020 cut performance security to **3%** for existing contracts and new tenders, and a later memo extended this to tenders up to **31.03.2023**. Contracts signed at 3% could not be topped up later ([DPE forwarding OM](https://dpe.gov.in/sites/default/files/DPE_OM_DTD_19_11_2020_DOE.pdf), official; [PHDCCI copy of extension](https://www.phdcci.in/wp-content/uploads/2022/01/Benefit-of-reduced-performance-security-extended-till-March-2023.pdf), official via secondary). No later extension was found. Any central contract from that window where the buyer still holds more than 3% is a concrete, checkable finding.

### Each buyer adds its own clock

| Buyer and template | Performance guarantee | Security deposit or retention | When it comes back | Confidence |
|---|---|---|---|---|
| **CPWD**, GCC 2023 (construction works) | 5% of tendered value | 2.5% of tendered value, cut at 2.5% of each running and final bill | PG: 80% at provisional completion certificate, rest at completion certificate. SD: after 12 months from completion (6 months for works of ₹10 lakh or less, except roads) **or when the final bill is passed, whichever is later** | Verified ([CPWD GCC 2023](https://iitk.ac.in/iwd/file/2026/18-Civil-D2-2026-27/GCC-2023.pdf)) |
| **Indian Railways**, GCC April 2022 | 5% of contract value, within 21 days of acceptance | 5% of contract value, recovered from running bills | Exact refund trigger in clause 16(2) could not be read | Reported from tender documents ([NCR tender](https://ncr.indianrailways.gov.in/uploads/files/1717655776521-NCRPS%206307_2024_merged.pdf)); refund trigger unverified |
| **NHAI**, EPC agreement (2017 instance) | 5% of contract price, valid until 60 days after the DLP | 6% cut from each payment, capped at 5% of contract price | Retention balance within 15 days of the completion certificate. PG within 60 days after the later of the maintenance period or the DLP. **DLP is 4 years** | Verified ([NHAI EPC Agreement](https://nhai.gov.in/nhai/sites/default/files/tender/OtherDocuments/7_EPC_Agreement.pdf)); newer model terms unverified |
| **GeM** goods and services | ePBG as set by the buyer; MSEs not exempt by default | Not applicable | Payment due within 10 days of the acceptance certificate (CRAC) | Verified for the 10-day rule ([GeM–EIL MoU](https://assets-bg.gem.gov.in/resources/pdf/MoU-with-EIL.pdf)); EMD refund timing unverified |
| **Maharashtra PWD** | Additional security for low bids | About 1–2% of estimate, half at agreement and half from bills | Additional security refunded within 30 days of a satisfactory DLP certificate | Unverified (tender-notice snippets only, [InfraLens mirror](https://docs.infralens.in/nit/2026_PWR_1304090_1/Tendernotice_1.pdf)) |
| **West Bengal** | Not found | Tied to DLP | Full refund one year after actual completion for a 1-year DLP, staged for longer DLPs | Reported ([wbxpress](https://wbxpress.com/duration-defect-liability-period-govt-works/)) |
| **Karnataka, UP, Tamil Nadu, MES** | Not found | Not found | Not found | **Unknown.** Claims such as "Karnataka 5% SD, 2-year DLP" are unconfirmed |

Two corrections to Report 01 follow. Retention or security deposit on its own is usually **2.5% (CPWD) to 5% (Railways, NHAI)**, not 5–10%. The 5–10% range applies to the **combined** holding: about **7.5% for a CPWD item-rate work** and about **10% for a Railways work**. And the defect period is **6–12 months in CPWD works but 4 years in NHAI EPC**, so the "long tail" differs by buyer by a factor of four.

### The final bill is the real bottleneck

The CPWD wording turns the problem around. The contractor must submit the final bill **within three months of physical completion**. The department must pay undisputed items **within three months of receiving it**, or owe **5% simple interest**. Above all, **"no further claims shall be made by the contractor after submission of the final bill"**, so anything left out is waived ([CPWD GCC 2023](https://iitk.ac.in/iwd/file/2026/18-Civil-D2-2026-27/GCC-2023.pdf), verified). Because the deposit comes back only when the later of the two dates arrives, a final bill that drags for two years holds the deposit for two years, regardless of the 12-month defect period. A tracker that watches only the defect period will report money as "due" when it is not.

```mermaid
flowchart LR
    A["Physical completion"] --> B["Provisional completion<br/>certificate:<br/>80% of PG returned"]
    B --> C["Completion certificate:<br/>rest of PG returned"]
    C --> H["BG discharge letter<br/>sent to the bank:<br/>commission stops"]
    A --> D["Final bill submitted<br/>within 3 months<br/>(no claims after this)"]
    D --> E["Final bill passed<br/>within 3 months,<br/>else 5% simple interest"]
    C --> F["Defect liability period<br/>12 months<br/>(6 for small works)"]
    E --> G["Security deposit refund<br/>due on the LATER<br/>of the two dates"]
    F --> G
```

*The CPWD GCC 2023 release chain. Other buyers use the same shape with different numbers.*

### Four levers contractors rarely use

The rules also contain levers that free cash today. First, **CPWD lets accumulated security deposit be swapped for a bank guarantee** once it reaches ₹5 lakh, in blocks of at least ₹5 lakh; NHAI allows retention to be swapped for guarantees in tranches of at least 1% of contract price ([CPWD GCC 2023](https://iitk.ac.in/iwd/file/2026/18-Civil-D2-2026-27/GCC-2023.pdf); [NHAI EPC](https://nhai.gov.in/nhai/sites/default/files/tender/OtherDocuments/7_EPC_Agreement.pdf), both verified). Whether that pays depends on guarantee cost, which is computable.

Second, **unreturned guarantees cost money every year**. Public-sector bank tariffs put performance guarantee commission at **2.0–2.5% a year** (Central Bank of India 2.5%, PNB 2.0% for guarantees up to ₹1 crore), plus 18% GST, and with 100% cash margin the charge falls to 25% of the normal rate while the margin stays locked ([Central Bank of India](https://www.centralbank.bank.in/Credit); [PNB](https://pnb.bank.in/Credit-Related-Service-Charges.html); [Canara Bank](https://www.canarabank.bank.in/documents/d/guest/service-charges-to-be-updated-in-website), verified). A ₹5 lakh guarantee at 2.5% plus GST costs **₹14,750 a year**, or about **₹88,500 over six years** of construction plus a four-year defect period. Every month a department fails to return an expired guarantee adds to that bill.

Third, **forgotten deposits lapse into government accounts but stay refundable**. Deposits unclaimed for more than three complete account years are credited to government as "lapsed deposits", but the manual is explicit that **"time bar will not operate in so far as refund of Security Deposit is concerned"** ([DPS/DAE accounts manual, Ch. 7](https://www.dpsdae.gov.in/pdf/chapters7.pdf), verified manual text; [Delhi Shelter Board deposits chapter](https://delhishelterboard.in/main/wp-content/uploads/2014/11/Chapter15-Security-Deposit.pdf)). The money is not lost, but once lapsed it needs a separate refund sanction, which is slower. An alert before the three-year mark is a concrete, time-bound value.

Fourth, **the 3% window** (12.11.2020 to 31.03.2023) described above.

---

## 4. The money is large, but the forgotten-deposit pool has never been measured

**Why this matters:** investors and contractors will ask "how big is this?". The honest answer separates three different pools, and only one of them is Arrevia's.

### The national estimates are big, falling, and soft

The widely quoted **₹10.7 lakh crore** of delayed payments to MSMEs is a **2022 peak estimate** by GAME and Dun & Bradstreet ([D&B report](https://www.dnb.co.in/file/reports/Delayed-Payments-Report.pdf), estimate). The same group's later reports put it at **₹8.27 lakh crore (2023)** and **₹7.34 lakh crore (March 2024)**, with no published sample size ([KNN India](https://knnindia.co.in/news/newsdetails/msme/delayed-payments-to-msmes-decline-from-rs-10-lakh-cr-to-rs-7-lakh-cr-but-challenges-persist-game-fisme-report), estimate). The claim that "nearly 40%" is owed by government agencies and PSUs ([Swarajya](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)) is **unverified** at the report itself. These figures are useful as context and dangerous as a market size: they cover all MSMEs and all buyers, and the trend is down.

### The official complaint data shows where the rupees are

The best hard data comes from MSME Samadhaan, the government portal for delayed-payment complaints by micro and small suppliers. It took applications from 30 October 2017 until **15 October 2025**, when new filings moved to the MSME Online Dispute Resolution (ODR) portal.

| Buyer type | Applications | Amount claimed (₹ crore) | Amount pending (₹ crore) |
|---|---:|---:|---:|
| State governments | 13,111 | 7,258 | 2,622 |
| Central PSUs | 7,904 | 5,980 | 2,000 |
| State PSUs | 4,290 | 3,154 | 1,536 |
| Central ministries and departments, railways, ordnance factories, statutory bodies | 7,492 | 2,546 | 868 |
| **All government and PSU buyers** | **32,797 (12.8%)** | **18,938 (34.3%)** | **7,027 (35.4%)** |
| Private and other buyers | 2,24,095 | 36,306 | 12,809 |
| **Total** | **2,56,892** | **55,244** | **19,835** |

*Source: [MSME Samadhaan, all-category amount report](https://samadhaan.msme.gov.in/MyMsme/MSEFC/MSEFC_ReportAllPendingAmount.aspx), read 22 Dec 2026. Verified. Government subtotals are this report's own sums of the official rows, and the "pending" column is a reading of the table's headers.*

Three things stand out. The **average government claim is about ₹58 lakh, against about ₹16 lakh for private buyers**, so each government case is worth roughly 3.6 times more. **State governments are the single largest government category.** And the formal route barely works against government: in the government categories, buyers responded in about **2,100** cases and **did not respond in about 26,400** ([LiveLaw](https://www.livelaw.in/articles/logjam-msme-recovery-mechanism-545113), reported; [FundRaksha analysis](https://www.fundraksha.com/reports/msme-delayed-payments-report-2026), reported by a competitor). Only about **16% of the rupees claimed against government buyers** (about ₹3,064 crore) shows a recorded settlement, and "settled" is a council record, not cash received (same competitor analysis, reported). The new ODR portal had disposed of only **17 cases in its first eight months** according to the parliamentary standing committee ([Machinist](https://machinist.in/2026/03/parliamentary-committee-flags-delayed-payments-budget-allocation-issues-in-msme-ministrys-2026-27-spending-plan/), reported), while another official account counts **26 cases worth ₹1.55 crore** ([News on AIR](https://www.newsonair.gov.in/msme-organises-first-national-workshop-on-msme-online-dispute-resolution-portal), reported). Either way, the formal channel is slower than the problem.

### State arrears dwarf everything else, and they are a budget problem

| State | Association claim | Government figure | Confidence |
|---|---|---|---|
| Maharashtra | ₹89,000 crore (Jul 2025) rising to **₹96,000 crore** (Apr 2026), strike across 22 districts | ₹40,287 crore admitted in the Assembly; PWD minister: ₹17,000 crore of PWD bills | Association claim vs official statements ([FPJ](https://www.freepressjournal.in/mumbai/maharashtra-contractors-strike-over-96000-crore-pending-dues-spreads-to-22-districts-development-projects-paralyzed); [Menafn](https://menafn.com/1112121148/Unpaid-Contractor-Dues-Hit-%E2%82%B940287-Crore-In-Maharashtra-Admits-State-Govt-In-Assembly-Which-Dept-Tops-Tally-List); [FPJ Nashik](https://www.freepressjournal.in/pune/nashik-contractors-protest-over-rs-90k-crore-pending-dues-from-maharashtra-government-2)) |
| Karnataka | ₹32,000 crore (Sep 2025) rising to about **₹38,000 crore** (Sep 2026) | Government considering a one-time settlement | Association claim ([Telangana Today](https://telanganatoday.com/karnataka-contractors-seek-release-of-rs-38000-crore-pending-bills); [Deccan Herald](https://www.deccanherald.com/amp/story/india%2Fkarnataka%2Fgovt-considering-1-time-settlement-of-contractors-dues-3539289)) |
| Telangana | Conflicting: about ₹10,000 crore (BAI, 2026) and about ₹18,000 crore (BAI, 2025) | R&B minister: about ₹2,500 crore pending for R&B | Conflicting claims ([Telangana Today](https://telanganatoday.com/bai-urges-telangana-cm-to-clear-rs-10000-crore-dues); [M9 News](https://www.m9.news/politics/telangana-builders-warn-govt-pending-bills/); [UNI](https://www.uniindia.com/t-gana-govt-clearing-contractors-dues-in-phases-says-komatireddy/south/news/3878749.html)) |
| Himachal Pradesh | ₹900–1,500 crore | ₹500 crore released | Reported ([ThePrint](https://theprint.in/india/himachal-govt-releases-rs-500-crore-to-clear-contractors-pending-payments/2880800/)) |

These sums are acknowledged bills waiting in a treasury queue. They grow when states run short of cash, and contractors' own associations blame pre-election welfare spending in Maharashtra ([FPJ](https://www.freepressjournal.in/amp/mumbai/maharashtra-news-80000-crore-pending-dues-stall-state-projects-contractors-and-engineers-warn-of-statewide-protest-blame-pre-poll-schemes)). The listed construction sector tells the same story: India Ratings found EPC firms converted only **about 29% of operating profit into cash in FY26, against a historical 65%**, with the rest in unpaid bills, retention, unbilled work and disputed claims ([The Core](https://www.thecore.in/opinion/the-plinth/government-bills-epc-contractors-lt-ncc-limited-865850), reported). There are also signs that small firms wait longest: Andhra Pradesh released ₹400 crore for small contractors' bills **pending since 2014–19** ([Deccan Herald](https://www.deccanherald.com/india/andhra-pradesh/andhra-govt-to-clear-rs-400-crore-bills-for-small-contractors-pending-since-2014-3749031), reported).

### The deposit pool exists in pockets, and nobody has added it up

No source, official or private, measures how much security deposit, retention or guarantee money is held past its release date. What exists is audit evidence in small pockets: five divisions holding **₹1.08 crore of EMD for 36 works**, unrefunded for **116 to 711 days**; a buildings wing holding **₹3.57 crore of security deposits from 1996–97 to 2015–16**, unclaimed; a Kerala Water Authority division with **₹23.21 lakh** of deposits never lapsed ([CAG reports](https://cag.gov.in/uploads/download_audit_report/2017/Chapter_9_advances,_Recoveries_And_Payments_of_Report_No.4_of_2017_-_Contract_Management_in_Road_Works_Government_of_Uttar_Pradesh.pdf), verified via search excerpts, attribution between reports to be checked; [KWA internal audit](https://kwa.kerala.gov.in/wp-content/uploads/2024/02/PH-Division-Malappuram-IAR-2015-23.pdf), verified). CAG audits also flag the opposite failure, such as deposits released too early. When the government once ran a bulk refund of forfeited MSME deposits and guarantees (Vivad se Vishwas I, 2020), it processed **43,904 claims worth about ₹700 crore**, an average of about **₹1.6 lakh** per claim ([Businesswise](http://www.businesswise.in/finance/details/2251/msmes-claims-worth-rs-700-cr-settled-fin-secy), reported; the attribution to scheme I rather than II is unverified).

The honest sizing therefore works per contractor, not top-down. Applying the verified rules, a contractor with **₹10 crore of central works on the books holds roughly ₹30 lakh to ₹1 crore** in guarantees, deposits and retention at any time (3–10%). A single ₹2 crore CPWD job holds a **₹10 lakh guarantee and ₹5 lakh of deposit**; a ₹2 crore Railways job holds about **₹20 lakh**. This is an illustration from the rules, not a measurement, and the first ten contractor files are the only way to replace it with a real number.

```mermaid
flowchart TD
    A["A rupee the contractor<br/>is owed"] --> B{"Is it acknowledged<br/>and due under<br/>the contract?"}
    B -- "No, it is disputed" --> X["Advocate route:<br/>flat or stage fee.<br/>Not Arrevia's work"]
    B -- "Yes" --> C{"What is holding it?"}
    C -- "Missing certificate, letter<br/>or a date nobody tracked" --> Y["Arrevia's core:<br/>close-out dossier<br/>and deadline"]
    C -- "Guarantee never returned" --> W["Discharge request<br/>plus cost meter"]
    C -- "Treasury has no cash" --> Z["Track and report only.<br/>Software cannot<br/>speed this up"]
```

*Where Arrevia can act and where it cannot.*

---

## 5. Nobody owns contract close-out, but a tracker alone is not a moat

**Why this matters:** the gap is real, but it is narrow and easy to copy unless the product does the hard part.

### What exists in India

| Player | What it does | Threat or ally | Confidence |
|---|---|---|---|
| **TReDS** platforms (RXIL, M1xchange, Invoicemart) | Discount **accepted invoices** of large buyers and CPSEs. RXIL financed ₹1,21,105 crore in FY26 | **Ally.** Does nothing for deposits, guarantees, state departments or unmeasured bills | Reported ([RXIL](https://www.rxil.in/?p=14467)) |
| **MSME Samadhaan / ODR portal** | Complaint and dispute channel for micro and small suppliers | **Last-resort route.** Government buyers mostly ignore it | Verified / reported (Section 4) |
| **FundRaksha** (Hyderabad legal-tech) | Generic MSME debt recovery: notices, Samadhaan and ODR filings, cheque cases. No upfront fee, undisclosed success fee. Claims 1,000+ businesses onboarded | **Closest direct competitor.** Generic, not built around government contract close-out | Self-reported ([FundRaksha](https://www.fundraksha.com/reports/msme-delayed-payments-report-2026)) |
| **Tender tools** (TenderTiger, BidAssist and newer AI tender tools) | Tender discovery, ₹2,400–21,240 a year. Some publish post-award guides | **Channel or fast follower.** They already reach the customer | Reported ([TenderTiger](https://www.tendertiger.co.in/Home/AboutUs); [BidAssist](https://bidassist.com/pricing)) |
| **EMD and BG trackers** (Digi Karya, QkrTenders, InfraLens template) | Registers with expiry reminders | **Proof that a reminder list is not a moat** | Reported ([Digi Karya](https://digikarya.com/); [InfraLens](https://infralens.in/pmc/billing/bank-guarantee-tracker)) |
| **Construction SaaS** (Powerplay, Onsite) | Site and project management, ₹36,000 to ₹1.2 lakh a year | **Fast follower or integration partner.** No evidence they track deposits | Reported ([Entrepreneur India](https://india.entrepreneur.com/finance/construction-management-app-powerplay-raises-52-mn-funding/376825); [TrueSiteSync](https://truesitesync.com/resources/construction-software-pricing-india/)) |
| **SME lenders** (Mintifi, Progcap, CredFlow's NBFC) | Credit against private B2B receivables | **Future partner.** The money in Indian SME fintech is in lending | Reported ([Inc42](https://inc42.com/buzz/mintifis-fy25-profit-surges-56-to-inr-145-cr); [CB Insights](https://www.cbinsights.com/company/credflow)) |
| **Liaison agents and fixers** | Informal "speed money" for bill and deposit release | **The real incumbent, and the one Arrevia must never resemble** | Allegations only ([Asianet](https://newsable.asianetnews.com/karnataka-news/karnataka-contractors-allege-75-of-mlas-demand-commissions-rs-38000-crore-in-bills-pending-articleshow-wet09eh); [Mumbai Live](https://www.mumbailive.com/en/civic/maharashtra-contractors-allege-inr-74000-crore-pending-dues-bribery-in-payment-clearance-process-91598)) |

No Indian product was found that tracks, per contract, running bills, deposit deducted per bill, guarantee validity and release, EMD refunds and the next missing document. The search was not exhaustive, so treat this as "no one visible", not "no one".

The lesson from Indian SME fintech is uncomfortable for a tracker-only plan. Pure collections software struggled or pivoted to lending, while lenders such as Mintifi reached **₹145 crore of net profit in FY25** ([Inc42](https://inc42.com/buzz/mintifis-fy25-profit-surges-56-to-inr-145-cr), reported). A tracker on its own will be hard to charge for.

### What worked abroad

| Analogue | What it did | Outcome | Lesson for Arrevia |
|---|---|---|---|
| **Levelset** (US) | Turned an under-used legal right, the mechanics lien, into documents, deadlines and notices | Bought by Procore for about **$500M** in 2021 ([Procore](https://www.procore.com/press/procore-completes-acquisition-of-levelset-to-simplify-lien-management-workflows-for-construction)) | Make an existing right easy to exercise on time. India's equivalent is the contract's own release clauses |
| **PRGX** (US) | Recovery audit of overpayments on contingency fees | About **$164M revenue** (2019), sold for about **$195M** ([SEC 10-K](https://www.sec.gov/Archives/edgar/data/1007330/000100733020000003/a201910kprgx.htm)) | Outcome pricing works when the recovered amount is provable. Cash collection lags revenue |
| **Billd, Siteline, Procore Pay** (US) | Retainage tracking, pay applications, early payment for subcontractors | Funded category ([Fintech Global](https://fintech.global/2025/11/06/construction-fintech-billd-raises-7-3m-funding/); [Business Wire](https://www.businesswire.com/news/home/20220224005099/en/Siteline-Raises-$18.4M-to-Reimagine-Construction-Finance)) | Workflow first, then payments and finance |
| **UK retention reform** | After Carillion's 2018 collapse left about £800M of retentions unrecovered, the government's March 2026 response proposed an **outright ban on retentions** | Whether it is law yet is unconfirmed ([Gowling WLG](https://gowlingwlg.com/insights-resources/articles/2026/uk-government-proposes-ban-on-retention-payments-in-construction-contracts); [Kennedys](https://www.kennedyslaw.com/en/thought-leadership/article/2025/retentions-in-construction-time-for-reform)) | Held-back money is a recognised policy problem, not a niche complaint |
| **Queensland retention trusts** | Cash retentions held in trust for contracts of A$1M or more from 1 Oct 2025 | In force ([Queensland HPW](https://www.hpw.qld.gov.au/news-publications/legislation/building/trust-account-framework)) | Same lesson. In India the slow payer is the government, so the lever is process, not trusts |

> [!TIP]
> **The Levelset pattern is the one to copy.** It did not "find" money. It made a right that already existed easy to use before a deadline passed, and it produced the exact document needed. Arrevia's version is the release clause, the final-bill deadline, the "no claims after final bill" rule and the guarantee discharge, each turned into a dated task and a ready letter.

---

## 6. The sharpest customer is a mid-size works contractor with finished jobs

**Why this matters:** the segment decides whether the first ten reports show forgotten money or only money everyone already knows about.

| Segment | Long-held money | Tracking today | Fit |
|---|---|---|---|
| **Works contractors, roughly CPWD Class II–IV** (tendering limits ₹1.3–15 crore), with completed central or state jobs | High: deposits, retention, guarantees, final bills | Weak: too small for a claims person | **Best first segment** |
| Large EPC contractors (Class I and above) | Very high | Strong: in-house claims teams, lawyers | Later, as an enterprise sale |
| MSE subcontractors of large EPC firms on government projects | Medium | Weak | **Adjacent test.** The 45-day tax rule (s.43B(h)) does bind private main contractors |
| GeM goods suppliers | Low: 10-day payment rule, EMD exemption, portal tracking | Medium | Weak; ePBG release is a minor add-on |
| Micro builders (MoSPI's 10.27 lakh unincorporated units, ₹16 lakh output a year) | Low | None | Not a target |
| IT, services and facility-management contractors | Unknown: recurring PBGs and monthly bills | Unknown | Unranked; no evidence found |

*CPWD class limits from the 2026 enlistment rules via a secondary explainer ([Nexizo](https://nexizo.ai/blogs/cpwd-enlistment-rules-eligibility-tendering-limits-and-renewal-process), reported). MoSPI figures from the [2025 construction press note](https://www.mospi.gov.in/uploads/latestReleases/latest_release_1775816248049_f3797406-4234-4e26-8810-99bdcfd0aa6d_Press_Note_Construction_2025_English.pdf) (verified).*

The class II–IV contractor sits in the right place. Each contract is big enough that a 2.5–10% holding is lakhs of rupees, and the firm is small enough that nobody owns close-out once the site team moves on. There is no official count of these firms nationally or by state; CPWD enlistment lists and state PWD registers would provide one.

Two refinements matter more than the class band. First, **favour finished contracts with central buyers or with published rule templates** (CPWD, central departments, Railways, NHAI-style EPC), because their rules are written down and their treasuries generally pay, so a correct dossier can actually move money. Second, **do not lead with state running-bill arrears**, even though they make the loudest headlines. In Maharashtra or Karnataka, a deposit that is technically due may still sit behind the same empty treasury, and a business built on those states rides their fiscal cycle. Use state contractors' associations as a channel and a source of credibility, and offer their members the close-out audit, but measure success on items that a document can unlock.

Central PSUs are a weaker target than in Report 01's framing. If the reported TReDS settlement mandate is real, more CPSE invoices will flow through TReDS over time; even without it, CPSE dues reported on Samadhaan were **₹2,406 crore pending against ₹21,138 crore reported** by February 2026 ([KNN India](https://knnindia.co.in/news/newsdetails/msme/delayed-payments-remain-a-big-challenge-for-msmes-mos-karandlaje), official via secondary), which suggests that channel is clearing.

---

## 7. Price the paperwork, never the release

**Why this matters:** Report 01 recommended a success fee as a share of money released. The research shows that this exact structure is the one most likely to look illegal.

> [!WARNING]
> **These are research findings, not legal advice. An Indian advocate must confirm every point before pricing goes live.**
> - **Prevention of Corruption Act, s.7A** (added 2018) punishes anyone who accepts an undue advantage to influence a public servant "by corrupt or illegal means or by exercise of personal influence", with **3 to 7 years' imprisonment** ([India Code, PCA](https://www.indiacode.nic.in/bitstream/123456789/1558/1/A1988-49.pdf)). A private agent charging a share of what a department releases is the textbook picture of what s.7A targets, even if no bribe is paid.
> - **Advocates Act, ss.29 and 33** reserve practising law, and appearing before courts or "any authority or person", to enrolled advocates. Whether drafting demand letters or notices counts as practising law is contested ([India Code, Advocates Act](https://indiacode.nic.in/bitstream/123456789/1631/4/A1961-25.pdf); [Bar & Bench](https://www.barandbench.com/columns/article-220-non-advocates-practising-law)).
> - **Bar Council Rule 20** bars advocates, not companies, from contingency fees ([iPleaders](https://blog.ipleaders.in/status-success-fees-indian-litigation-arbitration-proceedings/)). So a company is not automatically barred, but it cannot share percentage fees with the advocates it uses.
> - **ICAI rules** bar chartered accountants from fees based on a percentage of results ([BCAS referencer](https://bcasonline.org/Referencer2015-16/Other%20Laws/code_of_ethics_some_provisions.html); current text to be checked against the [ICAI Code of Ethics 2020](https://www.icai.org/resource/60018code-of-ethics-2020vol2.pdf)).

The safest structure that the research supports has four rules. Arrevia sells **documentation, deadline tracking and dossier preparation** only. **Every letter goes out from the contractor's own letterhead and account**, signed by the contractor, with an audit trail of who drafted what. **Arrevia staff never meet or "follow up" with officers in person.** Disputes and legal notices go to panel advocates who bill the contractor directly at a flat or stage fee.

### What contractors already accept

The closest proof of willingness to pay is GST refund consulting, where Indian SMEs routinely pay a share of government money credited back to them. Fees run **1–3%** for routine refunds ([Patron Accounting](https://www.patronaccounting.com/gst-refund-service-exports)), **2–5%** for export refunds and **5–7% plus a stage fee for wrongly denied credit** ([Vertax Partners](https://www.vertaxpartners.com/fees)), and some firms charge flat fees from **₹2,000** ([Stampmitra](https://stampmitra.in/gst-export-refund)) (all reported, company pages). These are analogues, not proof that contractors will pay Arrevia, and GST refunds come from a tax system rather than an officer's discretion, which is why the legal risk there is lower.

| Pricing option | Legal risk (to confirm) | Fit | Recommendation |
|---|---|---|---|
| **Flat close-out audit** per contractor (all finished contracts reviewed, one report) | Low | Good: proves value on day one | **Lead with this** |
| **Flat fee per release dossier** (one contract's documents and letter, ready to sign) | Low | Good: priced per unit of work | **Lead with this** |
| **Annual tracking fee** per contract or per contractor | Low | Medium: small firms resist subscriptions | Add after the first recoveries |
| Success fee on documentation services only (by analogy, 2–5%) | **Medium.** Needs a lawyer's written view on s.7A and the Advocates Act | High perceived value | **Test only after legal sign-off** |
| Share of money "got released" by the department | **High** | High | **Do not use** |
| Financing against deposits due for release, through a regulated lender | Low for Arrevia if the lender is regulated | Very high long term | Later, with a partner |

At GST-refund rates, a contractor with ₹50 lakh of deposits and guarantees across ten jobs would pay **₹1–2.5 lakh** at 2–5%, far more than any monthly subscription a small firm will accept. That is why the success fee is tempting, and why it must be structured with a lawyer rather than copied from Report 01. GST on these services is generally 18%, but the exact code was not verified.

### Channels

| Channel | Why | What to offer | Caution |
|---|---|---|---|
| **State contractors' associations** (BAI state units, state contractor bodies) | Already leading legal notices and strikes over dues ([FPJ](https://www.freepressjournal.in/amp/mumbai/builders-association-serves-legal-notice-to-maharashtra-govt-over-90000-crore-unpaid-dues-threatens-court-action)) | Free close-out audit for members, in return for anonymised totals the association can use in advocacy | Do not become part of a political fight |
| **CAs who keep contractor books** | Hold the ledgers where deposits receivable sit. Tally claims about 70% MSME share ([inkl/ET](https://www.inkl.com/news/indias-msmes-are-no-longer-digitising-for-compliance-alone-tallys-tejas-goenka), company claim) | Flat referral or tool fee | **No percentage fees to CAs** |
| **Tender consultants** | Already hold contractors' bid documents | Reseller or referral fee | Must follow the same no-liaison rules |
| **Banks issuing guarantees** | An unreturned guarantee ties up the contractor's limit and margin | "Expired guarantee closure" partnership | Unvalidated; no bank was found doing this |
| **Public award data** (CPPP and state e-procurement) | Ministries must publish award details ([ICAR notice](https://icar.org.in/en/node/7665)) | Lead lists: who won which work, when its defect period should end | Field availability and bulk-access terms unverified |

---

## 8. Digitization is closing the easy part and leaving the hard part

**Why this matters:** some of what Arrevia plans to track will become free inside government systems. The product should build on that, not compete with it.

| Trend | What it changes | Effect on Arrevia | Confidence |
|---|---|---|---|
| **NeSL electronic bank guarantees** (38 banks, live since 2022; status APIs on GeM, GePNIC and some state portals; Entity Locker link) | Guarantee status, expiry and closure become structured data | Guarantee **expiry tracking will commoditise**. Getting the department to sign the release will not. Build on the API with consent | Reported ([IndiaLaw](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/); [Mondaq](https://www.mondaq.com/india/financial-services/1787030/digital-transformation-of-bank-guarantees-nesls-integration-of-electronic-bank-guarantees-with-entity-locker)) |
| **Department e-BG mandates** (DG Shipping 2025, customs 2026, Punjab 2023) | New guarantees are electronic in these departments | Old paper guarantees remain the gap | Verified ([DGS order](https://betadgs.dgshipping.gov.in/download/1764045242_692531ba86f21_office-order-134-of-2025-001.pdf); [Punjab order](https://dgrpg.punjab.gov.in/wp-content/uploads/2023/08/Office-Order-eBG.pdf)) |
| **GeM** e-EMD and ePBG, 10-day payment rule | Goods procurement is tracked inside the platform | GeM is the wrong first segment. Even so, GeM support said it "could not compel payment" from a PSU buyer for over 6 months | Reported ([Swarajya](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)) |
| **State e-billing** (AP CFMS, Telangana bill system, Karnataka Khajane-II, KIIFB OTP status) | Some contractors can see bill status online | **No state was found with an online deposit-refund tracker.** Logins are gated, so access means credential sharing, which is fragile | Reported ([CFMS](https://cfms.ap.gov.in/about.html); [KIIFB](https://status.kiifb.org/)) |
| **PFMS and SNA-SPARSH** (just-in-time release of scheme funds) | Better government cash control | No contractor bill view found. Possibly longer waits on scheme-funded works near year-end (a hypothesis, unmeasured) | Verified for the mechanism ([DoE OM](https://doe.gov.in/files/circulars_document/OM_dated_10062025_to_all_secys.pdf)) |
| **Account Aggregator** (GSTN live as a data source since Jul 2023) | Consented bank and GST data | Only regulated lenders can receive it. Arrevia needs a regulated partner or must use uploaded statements and Tally exports | Verified ([RBI Master Direction](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12936)) |
| **Indic OCR** (vendor-reported 87.39% word accuracy, Sarvam Vision 2.1) | Reading Hindi and regional documents is now practical | About 1 word in 8 still wrong on mixed Indic text. **Every amount and date needs a check** | Vendor claim ([Sarvam](https://www.sarvam.ai/blogs/sarvam-vision-2-1)) |
| **DPDP Rules 2025** | Core duties (notice, security, breach reporting, retention) apply from about **May 2027** | Sole-proprietor contractors' bank statements and PAN are personal data. Design consent and deletion in now | Verified ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [Mondaq/Khaitan](https://www.mondaq.com/india/privacy-protection/1707558/digital-personal-data-protection-rules-2025-highlights)) |

The overall pattern is a split. Digitization is shrinking the problem for **new, central, GeM-routed goods buying**, where EMD and guarantees are electronic and short-dated. It barely touches **works contracts in state and central departments**, older contracts, cash or demand-draft deposits, retention cut from running bills, and paper guarantees. That is where Arrevia should live.

### Risks that software does not remove

| Risk | Why it is real | How to reduce it |
|---|---|---|
| **Officer discretion** | Release needs a signature; government buyers ignore most formal complaints | Make the request easy to approve: clause cited, every certificate attached, one page |
| **State fiscal stress** | Arrears grow with state cash crunches and election spending | Lead with central and template-based buyers; report treasury-blocked money honestly as blocked |
| **"Liaison agent" perception** | Contractors allege commission demands for releases | No in-person follow-up, contractor-signed letters, flat fees, public conduct rules |
| **Legal reach of MSMED interest** | Whether works contractors count as "suppliers", and whether withheld deposits earn MSMED interest, is unsettled | Show MSMED interest as "may apply, confirm with a lawyer"; use contract interest (CPWD 5%) where the contract provides it |
| **Copycats** | Trackers are cheap to build; tender tools and site-management apps already reach the customer | Win on rule libraries per buyer, dossier quality and recovered-money track record |
| **Document quality** | Measurement books are handwritten, many records are regional-language scans | Human check of every number before a contractor sees it |

---

## 9. What the evidence changes

The research moves Arrevia's centre of gravity from **detection** to **close-out**. The money Arrevia can actually move is not hidden; it is released by written rules that depend on a short chain of certificates and on one date, the passing of the final bill, which the deposit rules quietly make the binding constraint. That reframes the product as a checklist engine with a ledger attached, not an AI that "finds" money. It also explains why contractors can honestly say they "know" about their deposits while still never getting them back: they know the amount, but not which document is missing, which clause applies, or that the guarantee they forgot is still costing them 2.5% a year.

The second shift is commercial and legal. The very feature that made Report 01's success fee attractive, that it pays only when government releases money, is what makes it risky in India. The evidence points to a business that earns flat fees for paperwork first, proves recoveries on real files, and later earns its larger returns the way the global winners did: by becoming the system of record that a lender or a larger platform needs. The size question stays open in an honest way. No one has measured the deposit pool, so Arrevia's first ten close-out audits are not only a sales test. They would be the first real data on how much money Indian works contractors leave behind on finished contracts.

---

## 10. Refined positioning

> **Arrevia helps small and mid-size government works contractors close out every finished contract completely.** It reads the contractor's work orders, bills and guarantee papers, applies the buyer's own release rules (CPWD, Railways, NHAI and state templates), and shows for each contract what is still held back, the date it becomes due, and the one document or signature standing in the way, from the final bill to the security deposit to the bank guarantee discharge. It then prepares the release request, citing the exact clause, for the contractor to sign and send from their own letterhead. Arrevia charges flat fees for the audit and for each release dossier, never a cut of what a department pays, does no in-person follow-up with officials, and leaves disputes to the contractor's advocate. Its promise is narrow and verifiable: no finished contract leaves money behind because a date or a document was missed.

---

## 11. Refined v0: what changes from Report 01

The Report 01 flow (upload, extract, calculate, report, letter) and its core rule (the language model only reads; plain code does every calculation in exact decimals) both stay. The scope changes as follows.

| Area | Report 01 v0 | Refined v0 | Why |
|---|---|---|---|
| **Unit of the report** | One row per held item | **One row per contract**, showing its close-out chain: provisional completion certificate, completion certificate, final bill submitted, final bill passed, defect period end, deposit due, guarantee returned, guarantee discharged at the bank | Release depends on the chain, not the item |
| **Release logic** | A release date per item | **Buyer rule packs** for CPWD GCC 2023, NHAI EPC and GFR defaults, with Railways and state rules marked "check the contract". Store **both** the defect-period end and the final-bill date and apply "whichever is later" | Otherwise money shows as due when it is not |
| **Report totals** | "₹X pending, ₹Y overdue" | Four buckets: **due now**, **due later (with date)**, **blocked by a missing document (named)**, **blocked by the treasury** | Honest about what a letter can and cannot move |
| **Bank guarantees** | Number, bank, amount, expiry | Add a **cost meter** (commission plus GST plus locked margin, per year and to date) and a **discharge request** to the department and a cover note to the bank | Turns an old guarantee into a rupee figure the contractor feels |
| **New checks** | None | **Pre-final-bill claim checklist** (no claims after the final bill); **deposit-for-guarantee swap** calculator (CPWD ₹5 lakh blocks); **3-year lapse alert**; **3% window check** for central contracts from Nov 2020 to Mar 2023 | Each is a concrete, rule-based finding |
| **Interest** | Not specified | Contract interest where written (CPWD 5% simple on late final bills). MSMED interest shown only as "may apply, confirm with a lawyer" | Legal reach of MSMED for works and deposits is unsettled |
| **Release letter** | Drafted for the founder to review | Drafted **on the contractor's letterhead for the contractor to sign**, citing the clause and listing attachments. No Arrevia branding | Legal positioning (Section 7) |
| **Demo pricing question** | "Would you pay X% of what gets released?" | "Would you pay ₹A for this audit, and ₹B for each release dossier?" Then ask what they pay consultants today | Pricing must be legal first |
| **Data handling** | Local folder, `.gitignore` | Same, plus a one-page consent note and delete-on-request, ready for DPDP duties from about May 2027 | Contractors' records are personal data |
| **Still out of scope** | Login, WhatsApp, ML, billing, cloud | Same, plus: **no** Samadhaan or ODR filing, **no** chasing of running-bill arrears, **no** Tally connector, **no** e-BG API, **no** Account Aggregator | Prove close-out value first; integrations later |

> [!TIP]
> **Every number in a demo is checked by hand, against the source page, before a contractor sees it.** Vendor OCR accuracy of about 87% on Indic text means roughly one word in eight can be wrong, and one wrong rupee figure ends the conversation.

---

## 12. Top open questions for contractor conversations

Ask about past events, not hypotheticals.

| # | Question | Why it matters | What the answer would change |
|:---:|---|---|---|
| 1 | For your last five finished jobs, when was the final bill submitted, and when was it passed? | Tests whether the final bill really is the bottleneck | If bills pass quickly, focus on guarantees instead |
| 2 | Which deposits or guarantees from jobs finished more than two years ago are still with a department or bank? Can you show one? | Tests whether money is truly forgotten | If none, "finding" is weak; sell tracking and dossiers only |
| 3 | When a release was delayed, what was the stated reason? Which certificate or signature was missing? | Builds the missing-document list | Shapes the dossier templates per buyer |
| 4 | Which buyers do you work for: CPWD, Railways, NHAI, state PWD, municipal? What share of your work is each? | Decides which rule packs to build first | Reorders the v0 rule library |
| 5 | Do you still pay commission on any guarantee for a finished job? How much margin is locked? | Tests the guarantee cost meter | If yes, guarantee discharge may be the sharpest hook |
| 6 | Have you ever swapped a cash deposit for a bank guarantee? Why or why not? | Tests the swap lever | If unknown, it is a quick win to show |
| 7 | Who chases releases today: you, staff, your CA, a consultant? What does it cost you, in money or time? | Sets the real price anchor | Replaces the GST-refund analogue with real data |
| 8 | Would you pay a flat fee for an audit of all finished contracts? How much? And per release dossier? | Tests legal pricing directly | Sets the flat-fee levels |
| 9 | Would you send a release letter on your own letterhead if it were prepared for you? | Tests the no-liaison model | If not, the model needs rethinking |
| 10 | Have you ever filed on MSME Samadhaan or the ODR portal, or gone to court for a release? What happened? | Tests the value of the formal route | Confirms whether escalation belongs in the product |
| 11 | Where are your work orders, bills and guarantee papers kept? Could you send three this week? | Tests document access, the real bottleneck | If not, the CA or association channel must carry collection |
| 12 | Do you work as a subcontractor to large EPC firms on government projects? Are you paid within 45 days? | Tests the adjacent segment where s.43B(h) applies | Opens a second segment if the pain is large |

---

## 13. Sources

### Rules: GFR, Department of Expenditure, CPWD, Railways, NHAI, states

- [GFR 2017, amended up to 31.07.2024 (IIT Kanpur copy)](https://iitk.ac.in/centralstores/data/GFR_2017_Amended_upto_31-07-2024.pdf)
- [Gconnect: amendment to GFR Rule 171(i), OM of 29.12.2023](https://www.gconnect.in/news/amendment-general-financial-rules-2017-rule-171i-performance-security.html)
- [DPE forwarding of DoE OM on performance security, 19.11.2020](https://dpe.gov.in/sites/default/files/DPE_OM_DTD_19_11_2020_DOE.pdf)
- [DoE Performance Security OM](https://doe.gov.in/files/circulars_document/Performance_Security.pdf)
- [PHDCCI: reduced performance security extended to March 2023](https://www.phdcci.in/wp-content/uploads/2022/01/Benefit-of-reduced-performance-security-extended-till-March-2023.pdf)
- [MoRTH circular 130.211, 18.05.2022](https://morth.gov.in/sites/default/files/comprehensive_compendium_circular/130.211-18.05.2022%20performance-security-with-enclosure.pdf)
- [DC-MSME revised FAQs (2022)](https://www.dcmsme.gov.in/NewFAQs01022022.pdf)
- [CPWD General Conditions of Contract 2023 (IIT Kanpur tender copy)](https://iitk.ac.in/iwd/file/2026/18-Civil-D2-2026-27/GCC-2023.pdf)
- [NCR Railways tender, 2024](https://ncr.indianrailways.gov.in/uploads/files/1717655776521-NCRPS%206307_2024_merged.pdf)
- [NHAI EPC Agreement (2017)](https://nhai.gov.in/nhai/sites/default/files/tender/OtherDocuments/7_EPC_Agreement.pdf)
- [GeM MoU with EIL (10-day payment)](https://assets-bg.gem.gov.in/resources/pdf/MoU-with-EIL.pdf)
- [Maharashtra PWD tender notice (InfraLens mirror)](https://docs.infralens.in/nit/2026_PWR_1304090_1/Tendernotice_1.pdf)
- [wbxpress: defect liability period in West Bengal government works](https://wbxpress.com/duration-defect-liability-period-govt-works/)
- [DPS/DAE accounts manual, Ch. 7 (lapsed deposits)](https://www.dpsdae.gov.in/pdf/chapters7.pdf)
- [Delhi Shelter Board accounts manual, Ch. 15 Deposits](https://delhishelterboard.in/main/wp-content/uploads/2014/11/Chapter15-Security-Deposit.pdf)
- [Central Bank of India credit charges](https://www.centralbank.bank.in/Credit)
- [PNB credit-related service charges](https://pnb.bank.in/Credit-Related-Service-Charges.html)
- [Canara Bank service charges](https://www.canarabank.bank.in/documents/d/guest/service-charges-to-be-updated-in-website)

### Size of the problem

- [MSME Samadhaan, all-category amount report (live page)](https://samadhaan.msme.gov.in/MyMsme/MSEFC/MSEFC_ReportAllPendingAmount.aspx)
- [Dun & Bradstreet / GAME Delayed Payments Report (2022)](https://www.dnb.co.in/file/reports/Delayed-Payments-Report.pdf)
- [KNN India: Delayed Payments Report 3.0, Nov 2025](https://knnindia.co.in/news/newsdetails/msme/delayed-payments-to-msmes-decline-from-rs-10-lakh-cr-to-rs-7-lakh-cr-but-challenges-persist-game-fisme-report)
- [KNN India: CPSE dues and delayed payments](https://knnindia.co.in/news/newsdetails/msme/delayed-payments-remain-a-big-challenge-for-msmes-mos-karandlaje)
- [Swarajya, 9 Jan 2026: beyond the GeM portal](https://swarajyamag.com/economy/beyond-gem-portal-why-msmes-are-still-waiting-for-their-money-from-government-buyers)
- [TaxGuru: Lok Sabha reply on pending Samadhaan amount](https://taxguru.in/company-law/actions-companies-delayed-msme-dues.html)
- [PIB: MSME release on Samadhaan and ODR](https://pib.gov.in/PressReleasePage.aspx?PRID=2302977)
- [LiveLaw, Aug 2026: logjam in MSME recovery](https://www.livelaw.in/articles/logjam-msme-recovery-mechanism-545113)
- [FundRaksha MSME Delayed Payments Report 2026](https://www.fundraksha.com/reports/msme-delayed-payments-report-2026)
- [Machinist: standing committee on MSME 2026–27 demands](https://machinist.in/2026/03/parliamentary-committee-flags-delayed-payments-budget-allocation-issues-in-msme-ministrys-2026-27-spending-plan/)
- [News on AIR: first national workshop on the ODR portal](https://www.newsonair.gov.in/msme-organises-first-national-workshop-on-msme-online-dispute-resolution-portal)
- [Free Press Journal: Maharashtra strike over ₹96,000 crore](https://www.freepressjournal.in/mumbai/maharashtra-contractors-strike-over-96000-crore-pending-dues-spreads-to-22-districts-development-projects-paralyzed)
- [Free Press Journal: Nashik protest and PWD minister's figure](https://www.freepressjournal.in/pune/nashik-contractors-protest-over-rs-90k-crore-pending-dues-from-maharashtra-government-2)
- [Free Press Journal: arrears blamed on pre-poll schemes](https://www.freepressjournal.in/amp/mumbai/maharashtra-news-80000-crore-pending-dues-stall-state-projects-contractors-and-engineers-warn-of-statewide-protest-blame-pre-poll-schemes)
- [Menafn: Maharashtra admits ₹40,287 crore in the Assembly](https://menafn.com/1112121148/Unpaid-Contractor-Dues-Hit-%E2%82%B940287-Crore-In-Maharashtra-Admits-State-Govt-In-Assembly-Which-Dept-Tops-Tally-List)
- [Telangana Today: Karnataka contractors seek ₹38,000 crore](https://telanganatoday.com/karnataka-contractors-seek-release-of-rs-38000-crore-pending-bills)
- [Deccan Herald: Karnataka considering one-time settlement](https://www.deccanherald.com/amp/story/india%2Fkarnataka%2Fgovt-considering-1-time-settlement-of-contractors-dues-3539289)
- [Telangana Today: BAI asks Telangana to clear ₹10,000 crore](https://telanganatoday.com/bai-urges-telangana-cm-to-clear-rs-10000-crore-dues)
- [M9 News: Telangana builders warn over pending bills](https://www.m9.news/politics/telangana-builders-warn-govt-pending-bills/)
- [UNI: Telangana R&B minister on phased clearing](https://www.uniindia.com/t-gana-govt-clearing-contractors-dues-in-phases-says-komatireddy/south/news/3878749.html)
- [ThePrint: Himachal releases ₹500 crore](https://theprint.in/india/himachal-govt-releases-rs-500-crore-to-clear-contractors-pending-payments/2880800/)
- [Deccan Herald: Andhra Pradesh clears small contractors' bills from 2014–19](https://www.deccanherald.com/india/andhra-pradesh/andhra-govt-to-clear-rs-400-crore-bills-for-small-contractors-pending-since-2014-3749031)
- [The Core: EPC contractors and government bills (India Ratings)](https://www.thecore.in/opinion/the-plinth/government-bills-epc-contractors-lt-ncc-limited-865850)
- [CAG: UP road works contract management, Ch. 9 (2017)](https://cag.gov.in/uploads/download_audit_report/2017/Chapter_9_advances,_Recoveries_And_Payments_of_Report_No.4_of_2017_-_Contract_Management_in_Road_Works_Government_of_Uttar_Pradesh.pdf)
- [CAG Report No. 6 of 2025](https://cag.gov.in/uploads/download_audit_report/2025/Report-No-06-of-2025-MP-English---01-01-2026-signed-(1)-0699d786b9dac85.34223218.pdf)
- [Kerala Water Authority internal audit, Malappuram](https://kwa.kerala.gov.in/wp-content/uploads/2024/02/PH-Division-Malappuram-IAR-2015-23.pdf)
- [Businesswise: MSME claims worth ₹700 crore settled](http://www.businesswise.in/finance/details/2251/msmes-claims-worth-rs-700-cr-settled-fin-secy)

### Competitors and global analogues

- [transclew: MSME payment law, TReDS and PSU invoices (unverified section 15A)](https://transclew.com/news/msme-payment-law-treds-psu-invoices-disputes-wait/)
- [RXIL FY26 release](https://www.rxil.in/?p=14467)
- [Inc42: Mintifi FY25 results](https://inc42.com/buzz/mintifis-fy25-profit-surges-56-to-inr-145-cr)
- [CB Insights: CredFlow](https://www.cbinsights.com/company/credflow)
- [TenderTiger](https://www.tendertiger.co.in/Home/AboutUs)
- [BidAssist pricing](https://bidassist.com/pricing)
- [Digi Karya](https://digikarya.com/)
- [InfraLens bank guarantee tracker](https://infralens.in/pmc/billing/bank-guarantee-tracker)
- [Entrepreneur India: Powerplay funding](https://india.entrepreneur.com/finance/construction-management-app-powerplay-raises-52-mn-funding/376825)
- [TrueSiteSync: construction software pricing in India](https://truesitesync.com/resources/construction-software-pricing-india/)
- [Asianet Newsable: Karnataka commission allegations](https://newsable.asianetnews.com/karnataka-news/karnataka-contractors-allege-75-of-mlas-demand-commissions-rs-38000-crore-in-bills-pending-articleshow-wet09eh)
- [Mumbai Live: Maharashtra bribery allegations in bill clearance](https://www.mumbailive.com/en/civic/maharashtra-contractors-allege-inr-74000-crore-pending-dues-bribery-in-payment-clearance-process-91598)
- [Procore: acquisition of Levelset](https://www.procore.com/press/procore-completes-acquisition-of-levelset-to-simplify-lien-management-workflows-for-construction)
- [PRGX 10-K 2019 (SEC)](https://www.sec.gov/Archives/edgar/data/1007330/000100733020000003/a201910kprgx.htm)
- [Fintech Global: Billd funding](https://fintech.global/2025/11/06/construction-fintech-billd-raises-7-3m-funding/)
- [Business Wire: Siteline raises $18.4M](https://www.businesswire.com/news/home/20220224005099/en/Siteline-Raises-$18.4M-to-Reimagine-Construction-Finance)
- [Gowling WLG: UK proposes ban on retentions](https://gowlingwlg.com/insights-resources/articles/2026/uk-government-proposes-ban-on-retention-payments-in-construction-contracts)
- [Kennedys: retentions in construction](https://www.kennedyslaw.com/en/thought-leadership/article/2025/retentions-in-construction-time-for-reform)
- [Queensland HPW: trust account framework](https://www.hpw.qld.gov.au/news-publications/legislation/building/trust-account-framework)

### Segment, legal pricing and go-to-market

- [Nexizo: CPWD Enlistment Rules 2026 explainer](https://nexizo.ai/blogs/cpwd-enlistment-rules-eligibility-tendering-limits-and-renewal-process)
- [MoSPI press note, Construction 2025](https://www.mospi.gov.in/uploads/latestReleases/latest_release_1775816248049_f3797406-4234-4e26-8810-99bdcfd0aa6d_Press_Note_Construction_2025_English.pdf)
- [India Code: Prevention of Corruption Act, 1988](https://www.indiacode.nic.in/bitstream/123456789/1558/1/A1988-49.pdf)
- [India Code: Advocates Act, 1961](https://indiacode.nic.in/bitstream/123456789/1631/4/A1961-25.pdf)
- [Bar & Bench: non-advocates practising law](https://www.barandbench.com/columns/article-220-non-advocates-practising-law)
- [iPleaders: success fees in Indian litigation and arbitration](https://blog.ipleaders.in/status-success-fees-indian-litigation-arbitration-proceedings/)
- [BCAS referencer: CA code of ethics provisions](https://bcasonline.org/Referencer2015-16/Other%20Laws/code_of_ethics_some_provisions.html)
- [ICAI Code of Ethics 2020, Vol. 2](https://www.icai.org/resource/60018code-of-ethics-2020vol2.pdf)
- [Patron Accounting: GST refund service](https://www.patronaccounting.com/gst-refund-service-exports)
- [Vertax Partners: fees](https://www.vertaxpartners.com/fees)
- [Stampmitra: GST export refund](https://stampmitra.in/gst-export-refund)
- [Free Press Journal: builders' association legal notice](https://www.freepressjournal.in/amp/mumbai/builders-association-serves-legal-notice-to-maharashtra-govt-over-90000-crore-unpaid-dues-threatens-court-action)
- [inkl / Economic Times: Tally interview](https://www.inkl.com/news/indias-msmes-are-no-longer-digitising-for-compliance-alone-tallys-tejas-goenka)
- [ICAR notice on publishing bid awards on CPPP](https://icar.org.in/en/node/7665)

### Digitization and risks

- [IndiaLaw: electronic bank guarantees](https://www.indialaw.in/blog/banking-and-finance/electronic-bank-guarantees/)
- [Mondaq: NeSL e-BG and Entity Locker](https://www.mondaq.com/india/financial-services/1787030/digital-transformation-of-bank-guarantees-nesls-integration-of-electronic-bank-guarantees-with-entity-locker)
- [DG Shipping Office Order 134 of 2025 (e-BG)](https://betadgs.dgshipping.gov.in/download/1764045242_692531ba86f21_office-order-134-of-2025-001.pdf)
- [Punjab DGRPG office order on e-BG](https://dgrpg.punjab.gov.in/wp-content/uploads/2023/08/Office-Order-eBG.pdf)
- [AP CFMS overview](https://cfms.ap.gov.in/about.html)
- [KIIFB bill status](https://status.kiifb.org/)
- [DoE OM 10.06.2025 on SNA-SPARSH](https://doe.gov.in/files/circulars_document/OM_dated_10062025_to_all_secys.pdf)
- [RBI Master Direction: NBFC Account Aggregator](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12936)
- [Sarvam Vision 2.1](https://www.sarvam.ai/blogs/sarvam-vision-2-1)
- [PIB: DPDP Rules 2025](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf)
- [Mondaq / Khaitan: DPDP Rules 2025 highlights](https://www.mondaq.com/india/privacy-protection/1707558/digital-personal-data-protection-rules-2025-highlights)

---

<div align="center">

**Arrevia · Report 02 · 22 December 2026**

Next report: findings from the first contractor close-out audits

</div>
