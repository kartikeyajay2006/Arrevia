<div align="center">

# Arrevia

## Idea Review and v0 Plan

**An honest look at the idea, the market, and the fastest way to prove it**

| | |
|---|---|
| **Report** | 01 |
| **Date** | 22 December 2026 |
| **Stage** | Pre-product: first conversations done, contractors asked to see something |
| **Covers** | Repository state · Idea strengths and risks · Where to start · Business model · v0 scope · Validation plan |

</div>

---

## Contents

1. [Summary](#1-summary)
2. [What Arrevia is trying to do](#2-what-arrevia-is-trying-to-do)
3. [Where the repository stands](#3-where-the-repository-stands)
4. [What is right about the idea](#4-what-is-right-about-the-idea)
5. [Hard truths](#5-hard-truths)
6. [Where money is actually forgotten](#6-where-money-is-actually-forgotten)
7. [Recommended starting point](#7-recommended-starting-point)
8. [Business model](#8-business-model)
9. [Validation plan](#9-validation-plan)
10. [v0: what to build](#10-v0-what-to-build)
11. [Ten-day plan](#11-ten-day-plan)
12. [Demo rules](#12-demo-rules)
13. [Conversation guide](#13-conversation-guide)
14. [Repository checklist](#14-repository-checklist)
15. [Glossary](#15-glossary)

---

## 1. Summary

> [!IMPORTANT]
> **The problem is real. The plan, as written, is too broad and too technical too early.**
> Arrevia should start as a narrow tool for **works contractors**. It finds **retention money and security deposits** that are due for release and prepares the paperwork to get them released. It should be sold through **chartered accountants** and paid from a **share of the money recovered**. Prove this by hand with real files from about 10 contractors before building the full platform.

### Scorecard

| Area | Rating | One-line reason |
|---|:---:|---|
| Problem is real | **Strong** | Late and held-back payments to government suppliers are a long-standing, widely known pain |
| Focus after the contract is won | **Strong** | Most tender tools stop once the tender is awarded. Little software covers the money afterwards |
| Responsible design | **Strong** | Exact decimal arithmetic, human approval, no promise of recovery, no portal access without permission |
| Choice of first customer | **Weak** | Treats GeM suppliers as primary. Money is more often forgotten in works contracts |
| Core idea ("finding" stuck money) | **Mixed** | Contractors usually know about unpaid bills. Long-held deposits are the exception |
| Business model | **Weak** | Leads with SaaS subscriptions, which small Indian businesses rarely pay for |
| Technical plan | **Weak** | A knowledge graph, ML and optimisation tools before the first customer |
| Repository | **Not started** | README and LICENSE only, and the license contradicts the README |

---

## 2. What Arrevia is trying to do

Businesses that supply goods, services or works to government departments often have money held up across many contracts:

- unpaid bills
- deposits that should have been refunded
- retention money that should have been released
- bank guarantees that should have been returned

The records sit in physical files, spreadsheets, Tally, email and bank statements.

Arrevia wants to collect those records, work out what each contract says the business is owed, compare that with what was actually paid, and help the business recover the difference, with evidence for every rupee.

---

## 3. Where the repository stands

| Item | State |
|---|---|
| Commits | 2 (both on 20 Dec 2026) |
| Files | `README.md`, `LICENSE` |
| Code | None |
| Designs or mockups | None |
| Sample documents | None |
| Notes from customer conversations | None |

> [!WARNING]
> **The license contradicts the README.** The README calls Arrevia a *"Proprietary Project"*, but `LICENSE` is **Apache 2.0** and the repository is **public**. Apache 2.0 lets anyone copy, change and sell whatever is pushed here. Pick one:
> - keep it open source and remove the word "proprietary", or
> - make the repository private and replace the license.

### Notes on the README

- **The wording hides the product.** "Intelligence" appears about 30 times, alongside 8 "engines" and a "global financial intelligence infrastructure" vision. The first page has no rupee figures, no real example and no customer story. One true sentence would carry more weight, for example: *"Contractor X had ₹14 lakh in security deposits from 2021 that nobody had chased."*
- **The tech stack is planned before the customer.** Neo4j, OR-Tools, LightGBM, pgvector and Celery are listed for a product with no users yet. Phase 1 really needs only a document reader, a few matching rules and a table.

---

## 4. What is right about the idea

1. **It's a real, painful problem.** Late payment to small suppliers is a known national issue in India, and government buyers are among the slowest payers.
2. **It focuses on the right part of the lifecycle.** Tender discovery is crowded. Tracking the money after the contract is won is not.
3. **Evidence comes first.** Linking every number to a source page is the right call for anything financial.
4. **Code does the maths, not the model.** The README says calculations use exact decimal arithmetic, not language-model output. Keep that rule permanently.
5. **It stays honest about limits.** No guaranteed recovery, no legal representation, no automatic transactions and no portal access without permission. That builds trust with careful customers.
6. **Customer discovery is Phase 0.** It's the right first step, and it's the step that matters most right now.

---

## 5. Hard truths

### 5.1 Contractors usually know about unpaid bills

The README's core idea is *detection*: finding money through document analysis. But a supplier waiting on ₹20 lakh from a department already knows about it and is usually chasing it every week.

That money is stuck because of things software doesn't fix:

- a missing completion certificate
- an officer who hasn't signed
- an exhausted budget head
- a "no dues" certificate still pending from another section

**What to do:** treat "finding" as the hook and "getting it released" as the product. That means paperwork, deadlines and follow-up.

### 5.2 The first customer is the wrong one

The README marks **GeM suppliers** as primary and **construction and works contractors** as secondary. The evidence points the other way:

- On GeM, orders and payments are tracked inside the platform.
- Micro and small enterprises are **largely exempt from EMD** in central government buying.
- Many tenders now accept a **bid security declaration** instead of a cash deposit.

In works contracts, a share of every bill is held back as **security deposit or retention**. It's released only after a **defect liability period**, which can run from months to several years. By the time it's due, staff have changed, files have moved and nobody is tracking it. **This is the money that genuinely gets forgotten.**

### 5.3 The legal route exists, but contractors rarely use it

The **MSMED Act, 2006** gives micro and small suppliers:

- a right to payment within **45 days**
- **compound interest at three times the RBI bank rate** on late payments
- a complaint route through the **MSME Samadhaan** portal

But a contractor whose next tender depends on the same department will rarely take that department to a council.

**What to do:** keep the formal complaint as a last resort. Build the product around cooperative release requests that the officer can easily approve.

### 5.4 Small businesses rarely pay for SaaS

Small Indian businesses rarely pay monthly fees for software. They do pay for results, and they act on advice from their **CA** and their tender or liaison consultant.

**What to do:** lead with a **success fee** (see [Section 8](#8-business-model)). Sell through CAs.

### 5.5 Getting the documents is the hard part

Work orders sit in physical files, the accounts sit in Tally, and bank statements sit with the CA. Collecting three years of documents from a 15-person business is field work. Reading the documents is the easy part.

**What to do:** plan for scanning, phone photos and messy Excel exports from day one. Budget your time for collecting documents, not for building AI.

### 5.6 The plan is a services business that uses software

At the start, Arrevia will look like *a recovery service that uses software well*, not a pure SaaS platform. That's fine and often how good vertical software begins. But pricing, hiring and timelines should be planned that way.

---

## 6. Where money is actually forgotten

| Money type | How it gets stuck | Does the contractor know? | How long it is held | Fit for Arrevia |
|---|---|---|---|---|
| **Running bill payments** | Approvals, budget, missing certificates | Almost always | Weeks to months | Low for "finding", high for tracking and follow-up |
| **EMD (bid deposit)** | Refund not processed after the tender | Often, when amounts are small and spread across many tenders | Months | Medium, shrinking because of MSE exemptions and bid security declarations |
| **Security deposit / retention** | Released only after the defect period, on application | **Often not**, because time passes and staff change | **Months to years** | **High: best starting point** |
| **Performance guarantee (bank guarantee)** | Not returned or cancelled after the contract ends | Sometimes, but the bank keeps charging fees | Contract period plus claim period | High, and cancelling it also stops the bank charges |
| **Interest on late payment (MSMED Act)** | Rarely claimed | Rarely calculated | Until claimed | Useful as a report figure, rarely pursued |

---

## 7. Recommended starting point

> **Arrevia finds the security deposits, retention money and bank guarantees that government works contractors are owed, and prepares the paperwork to get them released.**

| | First customer | Later |
|---|---|---|
| **Customer** | Works contractors (state PWD, CPWD, railways, municipal bodies) with 3+ years of completed work | GeM suppliers, IT and facility contractors |
| **Money** | Security deposits, retention, bank guarantees | Running bills, EMD, interest |
| **Channel** | CAs who handle contractor accounts | Industry associations, tender consultants |
| **Promise** | "We find what's due for release and prepare the request" | Continuous monitoring across all contracts |

---

## 8. Business model

| Model | Fit at the start | Why |
|---|:---:|---|
| **Success fee (a share of money released)** | **Best** | No upfront risk for the contractor. Pricing matches the value delivered |
| One-time audit fee | Good | Works for larger contractors. The CA can resell it |
| Revenue share with CAs | Good | CAs bring the trust and the documents |
| Monthly SaaS subscription | Later | Only after the value has been proven on real money |
| Enterprise licence or API | Much later | Needs scale and a proven record |

> [!NOTE]
> Check the fee structure with a lawyer and a CA before the first paid deal. A recovery business has to stay clearly on the side of documentation and requests, not legal representation.

---

## 9. Validation plan

Contractors have already asked to *see what has been built*. Treat that as a test, not as proof.

### The test

Ask each contractor:

> *"Send me 2–3 of your old work orders and the bills against them. I'll show you your own report: every retention amount, deposit and guarantee, with its release date and how much is still pending."*

- **They send documents:** the interest is real. Build against their files.
- **They hesitate:** the interest was polite. You learn that before spending weeks building.

### Decision rules after about 10 contractors

```mermaid
flowchart TD
    A["Show 10 contractors<br/>their own report"] --> B{"Did they send<br/>documents?"}
    B -- "Few did" --> X["Interest was polite.<br/>Rethink the customer"]
    B -- "Most did" --> C{"Did the report show money<br/>they had forgotten?"}
    C -- "No, all known" --> Y["Finding is weak.<br/>Pivot to release and<br/>follow-up workflow"]
    C -- "Yes, in 3 or more" --> D{"Will 2 or more pay<br/>a success fee?"}
    D -- "No" --> Z["Value without a buyer.<br/>Test pricing and channel via CAs"]
    D -- "Yes" --> G["Build the product properly"]
```

| Result | Meaning | Next step |
|---|---|---|
| 3+ had forgotten money **and** 2+ agreed to a success fee | The idea works | Build Phase 1 properly, in the order customers asked for things |
| Money found, but contractors already knew about all of it | "Finding" is weak | Pivot to release requests and follow-up tracking |
| Few sent documents | The interest was polite | Change the customer type or the channel |

---

## 10. v0: what to build

**Goal:** one person (the founder) can upload a contractor's files and show them a trustworthy "Money stuck" report within a day.

### The flow

```mermaid
flowchart LR
    U["Upload<br/>work order + bills<br/>+ bank statement"] --> E["Extract<br/>LLM reads documents<br/>into a fixed schema"]
    E --> M["Match and calculate<br/>plain code, exact decimals"]
    M --> R["Money stuck report<br/>every item linked<br/>to its source page"]
    R --> L["Release request<br/>letter drafted<br/>for review"]
```

### Three screens

| Screen | What it does |
|---|---|
| **1 · Upload** | Contract or work order PDFs, bill lists, bank statements (PDF or Excel) |
| **2 · Money stuck report** | A total at the top (*₹X pending · ₹Y overdue for release*). Below it, one row per item: type, amount, release condition, release date, status, and a link to the source page |
| **3 · Release request** | One click drafts a release request letter, addressed to the right officer, for the founder to review and edit |

### What to extract from each contract

| Field | Example |
|---|---|
| Contract or work order number | `EE/PWD/2021/114` |
| Department and office | PWD Division II, Lucknow |
| Contract value | ₹1,24,50,000 |
| Completion date | 14 Mar 2022 |
| Security deposit or retention rate and amount | Share of each bill, as set by the contract |
| Defect liability period | 12 months |
| Release condition | On completion of the defect period and a no-dues certificate |
| Bank guarantee: number, bank, amount, expiry | `BG/0098/21`, SBI, ₹6,22,500, 31 Mar 2023 |
| Source page for each field | Page 7, clause 14 |

> [!TIP]
> **The rule that keeps v0 honest:** the language model only *reads* documents into the schema. Every amount, date difference and total is calculated by plain code with exact decimal arithmetic.

### Not in v0

Login · multiple accounts · WhatsApp · knowledge graph · ML scoring · billing · dashboards · cloud deployment. The founder runs the demo on a laptop.

---

## 11. Ten-day plan

| Days | Work | Done when |
|---|---|---|
| **1–2** | Collect real files from the contractors who asked to see something | Files from at least 3 contractors are in hand |
| **3–4** | Upload screen and extraction into the schema | One real work order fully extracted, with page links |
| **5–6** | Matching and calculation: bills against payments, release dates, status | Totals match a hand calculation exactly |
| **7–8** | Report screen and release request letter | A report a contractor can read without explanation |
| **9–10** | Check every number by hand, then show each contractor their own report | Every demo ends with the pricing question answered |

---

## 12. Demo rules

1. **Check every number by hand before showing it.** One wrong rupee figure in front of a contractor loses their trust for good.
2. **Customer documents never go into this repository.** It's public. Keep real files in a local folder listed in `.gitignore`, and delete them when the contractor asks.
3. **Show their money, not sample data.** A report on their own files is the whole pitch.
4. **End every demo with the money question:** *"If I prepare and follow up on these release requests, would you pay X% of what gets released?"* Write down the exact answer.

---

## 13. Conversation guide

Ask about past events, not hypotheticals. People are accurate about what happened and optimistic about what they would do.

| Topic | Questions |
|---|---|
| **Their work** | Which departments do you work with? How many contracts are open, and how many were completed in the last 3 years? |
| **Stuck money** | What's held up right now? Since when? Why, in your view? |
| **Deposits** | When did you last get a security deposit or retention released? How did you find out it was due? How long did it take? |
| **Who handles it** | Who chases payments and releases today: you, staff, the CA or a consultant? What does that cost you? |
| **Records** | Where are your work orders and bills kept? Could you send three of them this week? |
| **Past attempts** | Have you ever paid someone to recover money from a department? How did it go? |
| **Price** | If someone got ₹5 lakh released for you, what would be a fair fee? |

---

## 14. Repository checklist

- [ ] Resolve the license conflict: either remove "Proprietary" from the README, or make the repository private and replace the license
- [ ] Add `.gitignore` entries for `customer-data/`, `*.pdf` uploads and `.env` before any real documents touch the machine
- [ ] Add `reports/` for reviews and conversation notes (this folder)
- [ ] Rewrite the README opening around one real example and one rupee figure
- [ ] Replace the planned tech stack with what v0 actually uses
- [ ] Record each contractor conversation (with names removed) as a short note under `reports/`

---

## 15. Glossary

| Term | Meaning |
|---|---|
| **EMD** | Earnest Money Deposit. A bid deposit, refunded to bidders who don't win and usually adjusted or refunded for the winner |
| **Bid security declaration** | A signed undertaking accepted instead of an EMD in many tenders |
| **Security deposit / retention** | A share of each bill held back by the department until the defect period ends |
| **Defect liability period** | The time after completion during which the contractor must fix defects. Held money is released after it |
| **Performance guarantee** | Usually a bank guarantee given when the contract is signed. It should be returned after the contract and claim period |
| **MSMED Act, 2006** | The law that sets payment timelines and interest on late payments to micro and small suppliers |
| **MSME Samadhaan** | The government portal for filing delayed-payment complaints with state facilitation councils |
| **GeM** | Government e-Marketplace, the national online platform for government purchasing |
| **TReDS** | Platforms where MSMEs can sell approved invoices to get paid early |

---

<div align="center">

**Arrevia · Report 01 · 22 December 2026**

Next report: findings from the first contractor demos

</div>
