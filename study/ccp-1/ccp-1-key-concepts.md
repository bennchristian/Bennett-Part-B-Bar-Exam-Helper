# CCP-1: the harder concepts, explained simply

8 Dec 2026. Drawn from the ccp-1 Reference Pack. Block numbers (e.g. 2-48) point to `ccp1-reference-pack-final.pdf`, so Ctrl-F them there. "Side chat" boxes are follow-up questions answered on the day.

**Contents**

1. Banking & Fundraising (Topic 0)
2. Corporate Governance (Topic 1)
3. Insolvency & Corporate Restructuring (Topic 2)
4. Admiralty (Topic 3)

---

## 1. Banking & Fundraising (Topic 0)

### 1.1 Equity v debt: what the investor actually gets (0-3)

Think of two people putting money into the same private company. One lends; the other buys shares.

| | Lender (debt) | Shareholder (equity) |
|---|---|---|
| Getting the money back | Repaid on the agreed date(s) | Never "repaid" |
| Income | Interest, whether or not the company makes profits | Dividends only if there are profits **and** the directors decide to pay |
| Upside | None: a lender doesn't share in success | Can sell the shares at a profit (though there's no ready market for private company shares) |
| Insolvency | Creditors are paid first | Ranks last, so usually gets nothing |

- **Trap:** shareholders are **not** liable for the company's debts.
- **Trap:** a loan is the **investor's asset** and the **company's liability**. Shares are also the investor's asset.
- **Trap:** neither debt nor equity guarantees full recovery in a liquidation. Debt just ranks higher.

### 1.2 Committed facility, availability period and commitment fee (0-6)

- **Committed facility:** the bank **must** lend on request once the conditions precedent are met. **Uncommitted:** the bank has a discretion.
- **Availability period:** the window in which the borrower can draw. For a term loan it's **shorter than the loan's whole term**.
- **Commitment fee:** the price of keeping money ready. It's charged on the **committed but undrawn** amount, during the **availability period**.

**Example:** a S$10m committed term loan for 5 years with a 6-month availability period. The borrower draws S$4m in month 2. The commitment fee runs on the undrawn S$6m until the window closes. It isn't charged on the S$4m drawn, and it isn't charged for the full 5 years. A bank officer who says otherwise is wrong on both counts (SQ p7 Q2).

### 1.3 Conditions precedent: when the bank has to pay out (0-11)

Before each advance, the bank checks the conditions precedent (CPs). **Once they're satisfied, the borrower has a right to the money.**

- **First advance only:** constitutional documents, board authority, signatories, accounts, security documents and legal opinions.
- **Every advance:** the borrower confirms that
  - the representations are still true;
  - there's been no material adverse change since the original financial statements; and
  - no event of default exists or would result from the drawing.
- **Not usual CPs:** a directors' confirmation that drawing is in the company's best interests, or fresh pro forma accounts (SQ p7 Q3).

### 1.4 Representations v covenants: a snapshot v a promise (0-14, 0-15)

The two are easy to blur. The difference is timing.

| | Representations | Covenants (undertakings) |
|---|---|---|
| What they are | Statements of fact about the borrower **now** | Promises about what the borrower will or won't **do** during the loan |
| Purpose | The basis on which the bank lends | Keep the borrower's financial condition, business and assets within the limits of the bank's **initial credit assessment** |
| Timing | At signing, and many are **repeated** (on each drawdown, or the first day of each interest period) | Throughout the life of the facility |
| If broken | Event of default: no more advances, and immediate repayment | Event of default |

**The three groups of covenants:**

- **General:** negative pledge (no security for others, including quasi-security), pari passu ranking, and limits on disposals, acquisitions, further borrowing and change of business.
- **Financial:** ratios such as net worth, gearing, interest cover and loan-to-value.
- **Information:** accounts, compliance certificates and notice of defaults.

**Traps:**

- Covenants don't stop the borrower taking **any** business risk.
- The usual monitoring tool is the **information covenant**, not bank auditors inspecting the books (SQ p8 Q4).
- Covenants aren't the repayment schedule, they don't police the share price, and they don't make the borrower's projections binding (2023 Q5).

### 1.5 Syndicated loan v bond issue (0-8)

Both are debt from many lenders. The question is which suits the borrower.

| Bonds are better for | A syndicated loan is better for |
|---|---|
| A broader investor base | Drawing only when needed |
| Fewer covenants | Repaying in instalments or revolving (a bond usually repays in one bullet) |
| Flexible interest (fixed, floating, zero coupon) | Multi-currency options |
| Often unsecured | Privacy, e.g. funding a takeover |
| Disclosure of public information only | Easy renegotiation (a bond needs bondholder meetings) |
| Tradeability | Smaller or weaker borrowers |

- **Common to both:** several lenders, interest, and security is possible.
- **Only bonds** are easily bought and sold on an exchange (SQ p12 Q10).
- **Trap (2023 Q7):** bond investors aren't only financial institutions, and "few covenants" is an advantage of **bonds**, not of a loan.

### 1.6 Fixed v floating charge, and crystallisation (0-20, 0-21)

A charge gives the creditor the right to have an asset applied to pay the debt, **without taking ownership**.

- **Fixed charge:** over a **specific** asset. The company can't sell it without the bank's consent. What matters is real control, judged objectively.
- **Floating charge:** over a **changing pool** of assets (stock, raw materials, receivables). The company deals with them in the ordinary course until a trigger such as default or insolvency. The charge then **crystallises** into a fixed charge, and the company can no longer deal freely.

**Example:** a bag maker's leather stock and finished bags turn over every week, so a **floating charge** fits (SQ p12 Q9). The factory doesn't hand the bags to the bank, and a charge over the company's own shares is the wrong security.

**Why a floating charge is weaker:**

1. It ranks **behind preferential debts** paid out of floating-charge assets: winding-up expenses, certain employee wages and benefits, CPF, retrenchment benefits and taxes.
2. A **later fixed charge** ranks ahead, unless the fixed chargee had notice of a negative pledge.
3. It can be **void under s 229 IRDA** if created shortly before insolvency (see 3.8).

A single **debenture** can combine fixed and floating charges over all present and future assets.

### 1.7 Registering a charge at ACRA: the 30-day rule (0-22)

- A company must register particulars of almost any charge with ACRA **within 30 days of its creation** (s 131 CA).
- There's **no extra time** for a charge created outside Singapore under the current Act.
- **If it isn't registered in time:**
  - the charge is **void against the liquidator and any creditor** (s 131(1)); and
  - the secured money becomes **immediately payable** (s 131(2)).

### 1.8 Secured creditors when the borrower goes insolvent (0-25)

| Proceeding | What the secured creditor can do |
|---|---|
| Winding up | **Stand outside** the liquidation, enforce its security, and prove for any shortfall. Suing the company itself needs leave (s 133 IRDA) |
| Judicial management application or order | **No enforcement without leave** of the Court (or the JM's consent) (ss 95–96 IRDA) |
| Scheme moratorium application | Automatic 30-day moratorium (s 64 IRDA) |

- **2021 Q35 pattern:** "with the Court's permission" fits **both** liquidation and JM. Enforcement is never simply "impossible", and the directors' views don't matter.
- Ipso facto clauses that let a creditor terminate **only because** restructuring has started are restricted (s 440; see 3.10).

### 1.9 Trustee v fiscal agent (0-33)

**A bond issue has one or the other, never both.**

| | Trustee | Fiscal agent |
|---|---|---|
| Acts for | **The bondholders**, in their dealings with the issuer | **The issuer**, with administrative tasks only |
| Enforcement | The trustee enforces for everyone (sometimes on a set percentage's instructions) | Each bondholder enforces alone, relying on a deed of covenant |
| Duty to bondholders | Must act in their interests | Owes them no duty of care |

- In Singapore the **trust structure prevails**.
- **Trap (2023 Q10):** the trustee doesn't represent the issuer before regulators, and doesn't act in the issuer's interests.
- A trustee is required for SGX-listed debt **unless**, for its whole tenor, it's offered only to specified investors **and** traded in board lots of at least S$200,000 (0-30). That's how a wholesale bond can avoid a trustee.

### 1.10 The prospectus and its exemptions (0-37, 0-40, 0-45)

**The default:** it's an offence to offer securities, bonds included, without a prospectus (SFA). Before it circulates, the prospectus must be:

- accompanied by a **product highlights sheet**;
- **signed** by all the directors; and
- **lodged** on MAS's OPERA for at least 7 days, then **registered** by MAS.

No securities may be issued on it more than **6 months** after registration (24 months for a base prospectus under a debenture programme).

**Who regulates a public bond offer:** **MAS and SGX-ST**. ICMA is only a trade association, so it isn't a regulator (2023 Q11).

**The three private exemptions:**

| Exemption | What it limits | Rule |
|---|---|---|
| Small offer | **Amount:** up to S$5m in any 12 months; personal offers; no advertising or promotional expenses | s 272A SFA |
| Private placement | **Number of people:** up to 50 offerees in any 12 months | s 272B SFA |
| Accredited and institutional investors | **Type of investor** | 0-39 |

**The key insight (SQ p10 Q7):** a founder who needs **S$10m** can't use the small-offer exemption, because it caps the amount at S$5m. They **can** approach up to 50 people under the private-placement exemption, which limits **how many** offerees there are, not how much is raised. They can't approach an unlimited network.

### 1.11 A VC investment: due diligence, SSA, SHA (0-47)

**Example:** a VC fund invests in a founder's private company. The steps are:

1. **Due diligence** by the **investor**, on the company: legal, financial, tax and commercial.
2. **Share subscription agreement (SSA)** between the **company and investor**: the subscription terms, plus warranties about the company.
3. **Shareholders' agreement (SHA)** between the **shareholders**: board seats, reserved matters, anti-dilution, transfer restrictions (rights of first refusal) and exits (tag-along or co-sale).

**What isn't needed:**

- **No prospectus:** an offer to one VC investor isn't a public offer.
- **No underwriting agreement:** that belongs to an IPO.
- **No conversion to a public company.**
- **No due diligence by the founder on the VC.**

(SQ p9 Q5; 2023 Q15.)

### 1.12 Listing on SGX: Mainboard v Catalist, the S$10m test, spread and lock-ups (0-49, 0-50, 0-61)

**Which board?**

| | Mainboard | Catalist |
|---|---|---|
| Entry tests | Yes (below) | None: the **sponsor** decides suitability |
| IPO document | **Prospectus**, lodged with and registered by **MAS** | **Offer document**, lodged with **SGX-ST acting for MAS** |
| Sponsor | Not needed | A full sponsor, who stays as continuing sponsor for at least 3 years |

**The three Mainboard tests (pass one):**

| Test | Needs |
|---|---|
| A | Pre-tax profit of **S$10m** in the latest year and a 3-year track record. **The old figure was S$30m, so watch for it as a wrong option** |
| B | Profitable in the latest year, a 3-year track record, and market cap of at least **S$150m** |
| C | Operating revenue in the latest year and market cap of at least **S$300m** |

**Spread at listing:** the bigger the company, the smaller the public slice. Below S$300m market cap it's **25%**, then **20%**, then **15%** (S$400m up), then **12%** (S$1bn up), always held by at least **500** public shareholders. Catalist needs 15% held by 200. After listing, at least **10%** must stay in public hands at all times.

**Lock-ups (moratorium on promoters):**
- **Profit test (A or B):** the whole holding is locked up for 6 months.
- **Market cap test (C), and Catalist:** the whole holding for 6 months, **then at least 50%** for another 6 months.
- **Catalist only:** promoters can't sell vendor shares in the IPO if that would take them below 50%.

> **Side chat: explain 0-49 and 0-50 in simple terms**
>
> Both blocks answer one question: a company wants to sell its shares to the public on SGX. Where can it list, and does it qualify?
>
> **0-49: the two "shops" on SGX.** SGX has two boards, like two shops in one mall.
>
> - **Mainboard, the big established shop:** only companies that pass a financial test get in (0-50). The IPO document is a **prospectus**, checked by **both SGX and MAS**, and MAS registers it.
> - **Catalist, the shop for smaller fast-growing companies:** there's **no financial test** (no minimum profit, track record or size). Instead the company hires a **sponsor**, a firm approved by SGX that vouches it is fit to list and stays on for **at least 3 years** after listing. The IPO document is an **offer document**, lodged with **SGX on MAS's behalf**.
> - **In one line:** the Mainboard checks your numbers; Catalist relies on your sponsor.
> - **Trap:** "a company with no profits can't list anywhere" is wrong. It can list on Catalist, and even on the Mainboard under test C.
>
> **0-50: does the company qualify for the Mainboard?** It must pass **any one** of three tests, like three doors.
>
> | Door | You need | Think of it as |
> |---|---|---|
> | A | Profit of at least **S$10m** last year, plus 3 years in business | "We make solid money" |
> | B | **Any** profit last year, 3 years in business, and the company valued at **S$150m+** | "We're profitable and fairly big" |
> | C | Some revenue last year, and the company valued at **S$300m+** (no profit or track record needed) | "We're huge, even if not yet profitable" |
>
> **The S$10m trap:** test A used to be **S$30m**, and it was cut to S$10m. Older materials still say S$30m, so an option saying "needs S$30m profit" is out of date.
>
> **Examples:**
>
> - S$12m profit, 3 years in business, worth S$90m: passes **A**. It fails B and C on size, but one door is enough.
> - S$2m profit, 3 years in business, worth S$200m: fails A (profit too low) but passes **B**.
> - A loss-making tech company worth S$500m with revenue: passes **C**.
>
> **The other Mainboard requirement: enough ordinary shareholders.** When it lists, enough shares must go to the **public**: ordinary investors, not the directors, CEO, big shareholders or their families. The bigger the company, the smaller the slice it must give the public.
>
> | Company value | Public must hold at least |
> |---|---|
> | Under S$300m | 25% |
> | S$300m to S$400m | 20% |
> | S$400m to S$1bn | 15% |
> | S$1bn or more | 12% |
>
> On the Mainboard that slice must be spread across **at least 500** public shareholders; Catalist needs 15% held by 200. After listing, **at least 10%** must stay in public hands at all times.
>
> **What you can mostly skim:** the distribution table (40% / S$15m / 0.8%…) and the minimum subscription (S$500 Mainboard, S$200 Catalist). They're unlikely to come up beyond a recognition question.
>
> **If you remember just this:**
>
> 1. Mainboard = pass a test. Catalist = get a sponsor.
> 2. The tests are **S$10m profit**, or **profit + S$150m value**, or **revenue + S$300m value**.
> 3. Bigger company = smaller public slice (25% down to 12%), and 10% must always stay public.

**If you only remember three things:**

- **Commitment fee = undrawn amount × availability period. A committed bank must lend once the CPs are met.**
- **Floating charge = changing assets; it crystallises on default. Register any charge at ACRA within 30 days, or it's void against the liquidator and creditors.**
- **Small offer caps the amount (S$5m); private placement caps the people (50). A trustee acts for bondholders; a fiscal agent acts for the issuer.**

---

## 2. Corporate Governance (Topic 1)

### 2.1 Rule 703: when to announce, and the three-condition carve-out (1-8, 1-10)

**The rule:** an issuer must **immediately** announce information about itself, its subsidiaries or its associated companies that:

- (a) is needed to avoid a **false market**; or
- (b) would be likely to **materially affect the price or value** of its securities (Rule 703(1)).

**Exception 1:** disclosure would breach the law (Rule 703(2)).

**Exception 2:** **all three** conditions in Rule 703(3) are met:

1. a reasonable person wouldn't expect the information to be disclosed;
2. it's **confidential**; and
3. it's **one of these**:
   - an incomplete proposal or negotiation;
   - supposition, or too indefinite to disclose;
   - generated for internal management purposes; or
   - a trade secret.

**Example:** a company is negotiating a takeover in secret. It may hold back while the talks are incomplete and confidential. **The moment the news leaks** (confidentiality fails) or the deal is signed (no longer incomplete), it must announce at once.

**Trap:** SGX will **never waive** Rule 703 (Rule 703(5)).

### 2.2 How to announce: SGXNET first (1-11)

- Every announcement goes through **SGXNET** (Rule 702), **first** or at the same time as any other media.
- A press statement **instead of** an SGXNET announcement doesn't comply.
- **Trap:** "it's already all over social media" is **no excuse** for not announcing (SQ p13 Q2, p17 Q10).

### 2.3 Key persons: who counts as "equivalent authority" (1-15)

Rule 704(7) requires an **immediate** announcement of the appointment or cessation of a director, the CEO, CFO, COO, a general manager or other executive officer of **equivalent authority**, the company secretary, the registrar or the auditors.

**Example (SQ p14 Q3):** a company has no CFO. Its financial controller is the most senior finance officer and is responsible for the group's reporting. That person is of **equivalent authority**, so the appointment must be announced **on the day**.

**Also announce:**

- **Leaving:** a departing director, CEO, CFO and so on must tell SGX in writing of any irregularities they know of.
- **Audit committee:** an appointment or reappointment to the AC, saying whether the board considers the director independent (704(8)).
- **Relatives:** a relative of a director, CEO or substantial shareholder appointed or promoted to a managerial position (704(9)–(10)).
- **Annual relatives list:** within 60 days after each financial year end, a list of all such relatives in managerial positions, or a negative statement (704(13)).

### 2.4 Half-yearly v quarterly reporting (1-17)

- **The default since 2020 is half-yearly.** Quarterly reporting applies **only** if the auditors gave an **adverse opinion, qualified opinion or disclaimer**, or flagged a **material uncertainty about going concern**, on the latest accounts (Rule 705(2)).
- **Deadlines:** within **45 days** of the quarter or half-year end, and **60 days** for the full year.
- **Interim accounts:** the directors confirm nothing has come to their attention that would make them false or misleading in any material respect.

### 2.5 Interested person transactions: who is "interested", and what is "at risk" (1-22, 1-23, 1-24)

An IPT is a transaction between an **entity at risk** and an **interested person**.

**Entity at risk (Rule 904(2)):**

- the issuer;
- a subsidiary that isn't listed on SGX or an approved exchange;
- an unlisted associated company that the listed group (with its interested persons) controls.

**Interested person (Rule 904(4)):** a director, the CEO or a **controlling shareholder** (15% or more of the votes, or control in fact), **or an associate of any of them**.

**Associate of an individual:**

- **immediate family:** spouse, child, **adopted child, step-child**, sibling, parent;
- trustees of a trust whose beneficiaries include the individual or their immediate family;
- a company in which the individual and their immediate family **together** hold **30% or more**.

**Example (SQ p15 Q5):** a director holds 5% of a company and her husband holds 30%. Together that's 35%, so the company is an associate and an interested person. A director's **cousin** isn't immediate family, so isn't an associate. But SGX **may deem** the cousin an interested person if they deal with the entity at risk under an arrangement with an interested person (Rule 904(4A)).

### 2.6 IPT thresholds: 3% announce, 5% approve (1-26, 1-31)

All percentages are of the **group's latest audited net tangible assets (NTA)**.

| Value | What's needed |
|---|---|
| Below S$100,000 | Disregarded, though SGX may aggregate such transactions |
| 3% or more | **Immediate announcement** (Rule 905) |
| 5% or more | Announcement **and shareholders' approval** (Rule 906) |

- **Aggregation:** add up all IPTs with the **same interested person** in the **same financial year**. Once the total reaches 3%, that transaction and every later one that year must be announced. A transaction already approved by shareholders isn't counted again.
- **Example (SQ p16 Q8):** a transaction worth 4% of NTA needs an announcement, but no shareholders' approval.
- **Exempt altogether (Rule 915):** examples include
  - pro rata dividends and bonus issues;
  - an approved employee share option scheme;
  - goods or services at publicly quoted fixed prices applied to all customers;
  - normal banking services from an MAS-licensed institution;
  - directors' fees and employment pay, except golden parachutes;
  - D&O insurance.

> **Side chat: why is one row a dollar amount and the other two percentages?**
>
> They measure different things. **3% and 5%** are **relative** tests: percentages of the group's latest audited NTA, so they grow with the company (Rules 905(1), 906(1)). **S$100,000** is an **absolute** floor, the same for every company: a transaction below it is disregarded for both rules, even if it is 3% or more of a small company's NTA (Rules 905(3), 906(2)).
>
> | Group NTA | 3% | 5% | A S$80,000 transaction |
> |---|---|---|---|
> | S$2m | S$60,000 | S$100,000 | 4% of NTA, so it would normally need an announcement, but it's below S$100,000, so it's disregarded |
> | S$1bn | S$30m | S$50m | Nowhere near 3% anyway |
>
> Read the table as two steps:
>
> 1. Is the transaction under S$100,000? If so, ignore it.
> 2. If not, measure it against NTA: 3% or more, announce it; 5% or more, announce it and get shareholders' approval.
>
> - **Trap:** "disregarded" isn't safe forever. SGX may aggregate a run of small transactions and treat them as one (Rules 905(5), 906(4)).

### 2.7 "Comply or explain": what you can and can't explain away (1-34, 1-46)

The Code of Corporate Governance 2018 isn't law. Rule 710 applies it in layers:

| Layer | Binding? |
|---|---|
| **Listing Rules** | **Mandatory.** No explaining away |
| **Code Principles** | **Must** be complied with |
| **Code Provisions** | **Comply or explain:** name the Provision, give the reason, and show how the practice still meets the Principle's intent |
| **Practice Guidance** | Voluntary |

- **Example (SQ p16 Q9):** a company with no lead independent director can keep its arrangement if it gives a **meaningful explanation**. That's a Provision.
- **The contrast (SQ p13 Q1):** Rule 1207(10D) is a **Listing Rule**. For financial years ending on or after 31 Dec 2024, the annual report **must** disclose the **name, amount and percentage breakdown** of the pay of **each director and the CEO** (whether or not the CEO is a director). The breakdown covers salary, bonus, benefits in kind, options, share awards and long-term incentives. An explanation is **not** a substitute.

> **Side chat: 2.7 in simple terms**
>
> A listed company must follow some governance rules strictly. For others, it may do things its own way if it says why. Think of four levels, from strictest to loosest:
>
> 1. **Listing Rules: no choice.** SGX's own rules (Rule 710 is what makes companies report against the Code). Breach them and no explanation saves you.
> 2. **Code Principles: no choice either.** The big goals, e.g. "the board should be independent". Every company must meet them.
> 3. **Code Provisions: comply, or explain.** The suggested ways to meet a Principle. A company may do it differently, but its annual report must say (a) which Provision it isn't following, (b) why, and (c) how its own approach still achieves the Principle.
> 4. **Practice Guidance: optional.** Tips the company can take or leave.
>
> **In the exam:** a company isn't doing something. Is that a breach? Decide which level the requirement sits at. A **Listing Rule** means a breach, and explaining doesn't help. A **Code Provision** means it's fine if the company gives a proper explanation.
>
> | Situation | Level | Answer |
> |---|---|---|
> | No lead independent director (SQ p16 Q9) | Code Provision | Allowed, with a meaningful explanation |
> | Won't disclose each director's and the CEO's exact pay (SQ p13 Q1) | Listing Rule 1207(10D) | Not allowed: name, amount and breakdown must be disclosed (FYs ending on or after 31 Dec 2024). No explaining away |
>
> - **Memory hook:** a Provision can be explained away; a Listing Rule can't.

> **Side chat: how do you decide which level a requirement sits at?**
>
> Look at where it comes from and how it's numbered. The pack's block headings name the source.
>
> | Level | How to recognise it | Examples |
> |---|---|---|
> | **Listing Rule** | "Rule" and a 3–4 digit number | Rule 210(5)(d) independence; Rule 710A diversity policy; Rule 1207(10D) pay disclosure |
> | **Code Principle** | "Principle" 1–13: a broad goal | Principle 6: no director decides their own pay |
> | **Code Provision** | "Provision" x.y: a specific step | Provision 3.3: lead independent director |
> | **Practice Guidance** | Separate, non-binding guidance | Further independence tests beyond Rule 210(5)(d) |
>
> Ask in this order:
>
> 1. **Is there a Listing Rule on point?** Then it's mandatory: stop. Check this first, because SGX has made some Code topics Listing Rules.
> 2. **If not, is it a broad goal (Principle) or a specific step (Provision)?** The goal must be met; the step can be departed from with an explanation.
> 3. **Only good practice?** Practice Guidance: voluntary.
>
> **Trap: one topic, two levels.** The Listing Rule sets the floor; the Code asks for more.
>
> | Topic | Mandatory (Listing Rule) | Comply or explain (Provision) |
> |---|---|---|
> | Independence | Rule 210(5)(d): employment in the last 3 FYs, immediate family, 9 years; the NC can't override | Provision 2.1's wider definition; Practice Guidance tests voluntary |
> | Number of IDs | Rule 210(5)(c): at least two, and at least one-third of the board | Provision 2.2: a majority if the Chairman isn't independent |
> | Board diversity | Rule 710A: policy, described in the annual report | Provision 2.4 |
> | Pay disclosure | Rule 1207(10D): each director and CEO, exact amounts and breakdown | Provision 8.1: top 5 KMP in S$250,000 bands |
>
> **Example:** 2 independent directors on a board of 6 meets Rule 210(5)(c) (two, and one-third). If the Chairman isn't independent, Provision 2.2 wants a majority, but the company can explain its departure.
>
> - **Shortcut:** Ctrl-F the topic in the pack. If the end point cites a "Rule", it's mandatory; if only a "Provision", it can be explained away.

> **Side chat: am I supposed to know which layer each thing falls under? (Mercury Ltd, SQ p16 Q9)**
>
> Yes, at a working level. You don't need to memorise the Code, but the answer turns on whether the company can explain its way out or must comply.
>
> **Mercury Ltd has no lead independent director → B.** A lead ID is **Provision 3.3**, which is comply or explain. So Mercury may keep its arrangement if it gives a meaningful explanation (Rule 710): which Provision, why, and how its practice still meets the Principle's intent (1-34).
>
> - **A is wrong:** a Provision isn't compulsory.
> - **C is wrong:** a bare "we didn't comply" isn't an explanation.
> - **D is wrong:** the departure must be explained in the annual report.
>
> **More topics that sit in both layers:**
>
> | Topic | Listing Rule (mandatory) | Code Provision (explainable) |
> |---|---|---|
> | Board committees | You **must have** an AC, NC and RC (Rule 210(5)(e)) | **Their make-up:** e.g. the AC and RC have at least 3 members, all non-executive, with a majority independent (Provisions 10.2, 6.2) |
> | Lead ID; Chairman and CEO separate | — | Provisions 3.3 and 3.1 |
>
> **Using it in the exam:**
>
> - **The question involves** the two-IDs-and-one-third rule, the independence tests, having the three committees, or each director's and the CEO's pay → an "explain" option is **wrong**.
> - **The question involves** a lead ID, a separate Chairman and CEO, a majority of IDs, committee make-up, or KMP pay bands → an "explain" option is usually **right**.

### 2.8 Independence: the mandatory Rule 210(5)(d) tests (1-37)

A director is **not independent** if:

- **(i)** they are, or were, **employed** by the issuer or any related corporation (e.g. a subsidiary) in the **current or past three financial years**;
- **(ii)** an **immediate family member** was so employed in that period **and** that person's pay is or was **set by the remuneration committee**; or
- **(iv)** they've served as a director for **more than nine years** in aggregate, before or after listing. They can stay independent until the next AGM ends.

The RC sets the pay of **directors and key management personnel**, so limb (ii) bites only for a relative at that level.

| Candidate | Independent? |
|---|---|
| Employed by the issuer 2000–2010 | **Yes:** more than three financial years ago |
| Holds 1% of the shares | **Yes:** there's no shareholding limb |
| Twin sister is an accounts manager | **Yes:** the RC doesn't set her pay |
| Wife or father is the CEO, or son is an executive director | **No:** the RC sets that pay |
| Former ID for 3 years in total | **Yes:** well under nine years |
| Current employee of a subsidiary | **No:** a related corporation |

**Trap:** the Nominating Committee **can't override** these tests. They're mandatory Listing Rules.

### 2.9 Board composition and the lead ID (1-38, 1-43)

| Source | Requirement |
|---|---|
| Rule 210(5)(c), mandatory | **At least 2** independent directors, **and** IDs make up at least **one-third** of the board |
| Provision 2.3 | Non-executive directors are a majority |
| Provision 2.2 | IDs are a **majority** if the Chairman isn't independent |
| Provision 3.1 | The Chairman and CEO are different people |
| Provision 3.3 | A **lead ID** if the Chairman is conflicted, especially if not independent |

**Points that trip people up:**

- **Non-independent Chairman:** the Code doesn't ban one (2023 Q22). It just triggers Provisions 2.2 and 3.3, and both can be explained.
- **Lead ID:** should sit on the **NC**. The lead ID **doesn't** have to chair the RC; the RC chair need only be independent (2023 Q31).
- **NC composition:** at least 3 directors, a majority independent (including its chair). **Unlike the AC and RC, the NC need not be all non-executive**, so the CEO can sit on it.
- **NC duties:** recommends board appointments and decides each director's independence **every year**.

### 2.10 Insider trading in one picture (1-49)

**Two ingredients:** the information is

1. **not generally available**; and
2. **material:** if it were available, a reasonable person would expect it to have a material effect on the price. That means it would be likely to influence people who commonly invest in deciding whether to buy or sell.

**Three banned acts:** dealing, **procuring** someone else to deal, and **tipping** someone who you know (or ought to know) would deal or procure.

| | Connected person (s 218) | Anyone else (s 219) |
|---|---|---|
| Who | Officers of the company or a related corporation (including employees, liquidators and JMs), substantial shareholders, and advisers with access through a professional or business relationship | Everyone else |
| Knowledge | **Presumed** once possession and non-availability are proved (s 218(4)) | Prosecution must **prove** they knew |

- **"Generally available" (s 215):** readily observable; or published to investors **and** a reasonable time for it to spread has passed; or deduced from either.
- **Trap:** the prosecution need **not** prove intent to use the information (s 220).

**If you only remember three things:**

- **Rule 703: announce material information immediately via SGXNET. The confidentiality carve-out needs all three conditions, and a leak ends it.**
- **IPTs: 3% of NTA = announce; 5% = shareholders' approve; aggregate with the same interested person in the same year. Immediate family includes adopted children and step-children; 30% together makes a company an associate.**
- **Listing Rules (210(5)(d) independence, 1207(10D) pay disclosure) are mandatory; Code Provisions can be explained away.**

---

## 3. Insolvency & Corporate Restructuring (Topic 2)

### 3.1 The statutory demand: S$15,000, 3 weeks (2-5, 2-6)

A company is deemed unable to pay its debts (s 125(2)) if:

- **(a)** it ignores a **statutory demand**;
- **(b)** execution on a judgment is returned unsatisfied; or
- **(c)** the Court is satisfied it can't pay its debts, counting contingent and prospective liabilities.

**How a statutory demand works:**

- The creditor must be owed **more than S$15,000** (the old figure was S$10,000).
- The demand is left at the **registered office**.
- The company then has **3 weeks** to pay, or to **secure or compound** the debt to the creditor's reasonable satisfaction.
- The demand should say the company may secure or compound, or it risks being irregular (*BNP Paribas v Jurong Shipyard*).

**Traps:**

- A **S$2,000** debt can't found the presumption, however long it's unpaid (SQ p21 Q7).
- A **judgment isn't needed** before applying.
- **Bankruptcy uses the same S$15,000 figure, but as a minimum:** "not less than S$15,000", and the debt must be a liquidated sum payable now (s 311; SQ p20 Q5).

### 3.2 Disputed debts and cross-claims (2-8)

Winding up isn't a debt-collection tool for a debt that's genuinely in dispute.

- **Undisputed debt:** the Court will ordinarily wind up (*Metalform Asia v Holland Leedon*).
- **Disputed debt:** if the company disputes the debt on **substantial grounds**, the application is stayed or dismissed, or restrained by injunction, as an abuse of process. The test is a **triable issue**, the same as resisting summary judgment.
- **Cross-claim:** a genuine cross-claim on substantial grounds that **equals or exceeds** the debt defeats the application.

**Examples:**

- A supplier is owed S$100k, undisputed. The customer holds an unpaid S$150k judgment against the supplier. The supplier **can't** wind up the customer: its claim must **exceed** the judgment (SQ p18 Q1).
- A creditor sues. The company has a genuine cross-claim of the same size or more, so it can resist. It doesn't matter that the creditor never called on a personal guarantee, or that there's an escrow fund for quality claims (SQ p19 Q2).

**Exception:** in exceptional cases the Court may still wind up despite a substantial dispute (*RCMA Asia v Sun Electric*). Bankruptcy uses the same triable-issue standard (*Mohd Zain v Chimbusco*).

### 3.3 Members' v creditors' voluntary winding up (2-11)

- **MVL is for solvent companies only.**
  - A **majority of the directors** declares that, after inquiry, the company will pay its debts **in full within 12 months**.
  - A statement of affairs is attached.
  - The declaration is lodged **before** the members' resolution (s 163).
  - The members appoint the liquidator (s 164).
- **If it turns out the company can't pay in full:** the liquidator must call a creditors' meeting, and the winding up **converts to a creditors' one** (s 165).
- **Traps (2021 Q21):**
  - shareholders' agreement **can't** replace the directors' declaration, so not "all companies" can use an MVL;
  - a voluntary winding up starts by **resolution**, not by court application;
  - nothing in the course materials stops a company with a single shareholder from using one.

### 3.4 After the winding-up order: the s 133 stay (2-14)

- Once a winding-up order is made, or a provisional liquidator appointed, **no action may be started or continued against the company without the Court's leave** (s 133(1)).
- **Trap (SQ p20 Q4):** the only way through is the **Court's** permission. It isn't shareholders' permission, it doesn't depend on the size of the claim, and directors' breach of duty is no exception.
- **Secured creditors** can still enforce their security outside the liquidation (1.8).
- **Admiralty actions in rem** against a ship are a separate matter (Topic 3).

### 3.5 Insolvency set-off (2-23)

**Where there have been mutual dealings, only the net balance is provable (s 219).** For example, the creditor owes the company $10 and the company owes the creditor $40, so the creditor proves for $30.

- **Mandatory:** it displaces every other kind of set-off, whether legal, equitable or contractual (*Park Hotel CQ v Law Ching Hung*).
- **Date:** mutuality is determined at the **date of the winding-up order**. That is the view in the Annotated Guide to the Singapore Insolvency Legislation and the 2018 Parliamentary Debates. The older view, the application date (*Good Property Land*), has only obiter support in *Lau Lee Sheng v Envy Asset Management* (2026).
- **Mutuality:** each side must be personally liable for what it owes, and beneficially own what it's owed.
- **Excluded:**
  - debts that aren't provable;
  - debts incurred **after notice** of the pending application;
  - a liquidator's misfeasance claim, which isn't a "dealing" (*Feima v Kyen*).

**Contrast with judicial management:** the JM moratorium **doesn't** affect contractual set-off (s 96(5); see 3.7).

### 3.6 Judicial management: the threshold and who can apply (2-39, 2-40)

**Two-part test (s 89(1)):**

1. the company is, or is likely to become, **unable to pay its debts**; and
2. a JM order **would be likely** to achieve **one or more** of these purposes:
   - (a) the company's **survival**, or of all or part of its business, **as a going concern**;
   - (b) the approval of a **scheme** (s 210 CA or s 71 IRDA); or
   - (c) a **better realisation** of assets than on a winding up.

**Who may apply (s 90):** the company (by members' resolution), the directors (by board resolution), or **any creditor**. The Court can appoint an **interim JM** pending the hearing (s 92).

**Traps:**

- "Assessing whether there are grounds to wind up" is **not** a purpose (SQ p22 Q10).
- A creditor's case is made by showing, e.g., a reasonable prospect of selling the business as a going concern. "A smoother route to liquidation" or "it helps the shareholders" is **not** the test (SQ p22 Q9).

### 3.7 The moratoria: JM (ss 95–96) v scheme (s 64) (2-43, 2-55)

| | JM application (s 95) | After the JM order (s 96(4)) | Scheme moratorium application (s 64) |
|---|---|---|---|
| When it starts | On the **application** | On the order, until discharge | **Automatic 30 days** on filing (s 64(14)); the Court can extend |
| What it bars (without leave) | Winding-up resolutions, enforcing security or repossessing goods, and other proceedings or execution | All of that, **plus** re-entry or forfeiture under leases and appointing receivers. Any receiver must vacate, and any winding-up application is dismissed | Winding-up orders and resolutions, receivers, proceedings, execution, enforcing security and repossession, whether **commenced or continued** |
| Not affected | — | **Contractual set-off** (s 96(5)) | Prescribed set-off and netting |

**Traps:**

- The **30-day** figure belongs to the **scheme** moratorium, not JM. The s 95 moratorium runs until the application is decided.
- Under s 64, enforcement that **began before** the application still can't **continue** without leave (2023 Q58).
- **Filing a s 64 application needs:**
  - evidence of creditor support;
  - a brief description of the scheme, if none has yet been proposed;
  - a list of **secured creditors**; and
  - a list of unsecured creditors (the **20 largest** if there are more than 20).

  A list of employees is **not** required (2021 Q23).
- The s 64 moratorium can reach **acts outside Singapore** by creditors within the Court's jurisdiction, and can extend to subsidiaries and holding companies (s 65).
- **While a company is in JM,** its invoices, letters and website must say a judicial manager is managing it (s 97(1)).

### 3.8 Clawback: unfair preference v undervalue v s 229 floating charge (2-45, 2-48, 2-50)

These three are the most confused set in the paper. Ask **who benefits** and **what the company got back**.

| | Unfair preference (s 225) | Transaction at an undervalue (s 224) | Floating charge for no value (s 229) |
|---|---|---|---|
| The core idea | A **creditor or surety** is put in a better position in a liquidation than they'd otherwise have | The company gave a **gift**, got **no consideration**, or got consideration **significantly less** than it gave | A **floating charge** granted shortly before insolvency, without **new value** |
| Mental element | The company was **influenced by a desire to prefer** | None, but there's a good-faith defence: business purposes, with reasonable grounds to expect a benefit (s 224(4)) | None |
| Insolvency | Insolvent at the time, or became so as a result | Insolvent at the time or as a result; **presumed** for a connected counterparty | Unconnected chargee: insolvency needed. Connected chargee: not needed |
| Look-back | — | 3 years before winding up or JM | **1 year**, or **2 years** for a connected person |

**Example (2023 Q55, Rothstar):** Company A charges its own building to secure a bank's loan to Company B, even though A part-owns B and they share a director. A **receives nothing itself**, so the charge is a **transaction at an undervalue**.

- It's **not a preference**, because the bank was never **A's** creditor.
- B's benefit doesn't count as value to A.
- The comparison is made from the grantor's side, so only value that actually reaches the grantor counts (*Rothstar v Leow Quek Shiong*).

**Example (preference):** an insolvent company repays a bank loan that its director has personally guaranteed, ahead of other creditors. This prefers the **director as surety**.

**s 229:** the charge is valid only for new money, goods or services, or debt discharged, given **at or after** its creation (plus interest). Securing old debt is what gets caught.

**Mnemonic:** **preference = a creditor jumps the queue; undervalue = the company gives value away; s 229 = a floating charge for old debt.**

### 3.9 Schemes of arrangement: classes and majorities (2-58, 2-59)

- **Classes:** creditors go in separate classes if their rights are **so dissimilar that they can't sensibly consult together** with a view to their common interest (*TT International*). The purpose is shared consultation, not easier counting (SQ p21 Q8).
- **Possible classes:** secured creditors; creditors paid in full v those paid in part; unsecured creditors; subordinated creditors. Related and contingent creditors raise class or vote-discounting questions.
- **Majority (s 210(3AB) CA):** a **majority in number** **and** **three-fourths in value** of the creditors in **each class** present and voting.
- **Example:** 10 creditors vote, owed S$100m in total. Approval needs at least 6 of them, and they must hold at least S$75m. Seven small creditors holding S$20m **fail** the value test.
- **Cram-down (s 70, non-core):** one class's veto can be overridden. This also needs a majority in number **and** three-quarters in value of all creditors taken as a whole, with no unfair discrimination and fairness to the dissenting class (2023 Q60).

### 3.10 Ipso facto clauses (s 440) (2-63)

**Example:** a supply contract says "the supplier may terminate if the buyer applies for judicial management". Once the JM application is made, **the supplier can't terminate merely because of it** (s 440(1)).

**What it covers:** termination, amendment, acceleration or forfeiture **by reason only that**

- restructuring proceedings have begun;
- the company is insolvent; or
- (since 29 Jan 2026) it has entered the simplified debt restructuring programme.

**Restructuring proceedings are:** a scheme application, a s 64 or 65 moratorium application, a JM application, or an interim JM's appointment. **Winding up isn't one**, so a right to terminate on liquidation (even a creditors' voluntary winding up) still works (2021 Q34).

**The counterparty is protected:**

- it can insist on **cash for new supplies**, and need not advance further money or credit;
- **a payment default can still be acted on**, because termination then isn't "by reason only" of the proceedings;
- the Court can disapply s 440 for significant financial hardship.

**Excluded:** eligible financial contracts, commercial **ship charters**, Cape Town Convention aircraft agreements, and other prescribed contracts and companies.

### 3.11 Cross-border: the Model Law and COMI (2-65)

- **The basics:** Singapore adopted the UNCITRAL Model Law (IRDA Third Schedule) **without reciprocity**. A foreign officeholder can seek recognition even if their own country hasn't adopted the Model Law (2021 Q13).
- **COMI (centre of main interests):** presumed to be the **registered office** unless rebutted (Art 16(3); *Re Zetta Jet*).
- **Main proceeding:** recognition brings **automatic** relief: a stay of proceedings and execution, and a freeze on transferring assets. Secured creditors can still enforce, and set-off survives (Art 20(3)).
- **Non-main proceeding:** relief is at the Court's **discretion**.
- **Public policy:** the Court may refuse to act if that would be contrary to **Singapore's** public policy, not the foreign country's (Art 6).

**If you only remember three things:**

- **Statutory demand: more than S$15,000, left at the registered office, 3 weeks to pay, secure or compound. A genuine dispute or an equal cross-claim (triable issue) stops a winding up.**
- **Preference = a creditor or surety jumps the queue (needs a desire to prefer); undervalue = the company gives value away (3 years; charging your asset for someone else's loan); s 229 = a floating charge without new value (1 year, or 2 if connected).**
- **The 30-day automatic moratorium is s 64 (schemes); JM's s 95 moratorium runs from the application. s 440 protects restructurings, not liquidations.**

---

## 4. Admiralty (Topic 3)

### 4.1 Step one: fit the claim into a head of s 3(1) (3-2)

No head, no admiralty jurisdiction. The heads you'll meet most often:

| Facts | Head |
|---|---|
| Ship mortgage | s 3(1)(c) |
| Collision (damage **done by** a ship) | s 3(1)(d) |
| Cargo lost, damaged or misdelivered | s 3(1)(g) |
| Charterparty dispute, e.g. under a time charter | s 3(1)(h) |
| Bunkers or other supplies | s 3(1)(l) |
| Repairs, construction or dock dues | s 3(1)(m) |
| Master's or crew's wages | s 3(1)(n) |
| Disbursements by the master, a charterer or an agent | s 3(1)(o) |

### 4.2 Step two: which route in s 4 (3-7, 3-8, 3-9)

The head decides the route.

| Route | Which claims | Against what | Ownership test? |
|---|---|---|---|
| **s 4(2)** | (a) ownership, (b) co-owners, (c) **mortgage**, (r) forfeiture | The ship or property in question | **None** |
| **s 4(3)** | Any claim carrying a **maritime lien** or other charge (**wages, salvage, collision**) | That ship, **whoever owns it now** | **None** |
| **s 4(4)** | Everything else in (d)–(q): **bunkers, repairs, cargo, charterparty** | The ship, or a sister ship | **Yes:** the "relevant person" tests |

**Example:** the previous master and crew of a ship that has since been sold go unpaid. That's s 3(1)(n) read with **s 4(3)**, so they can arrest **even though the ship now has a new owner** (SQ p43 Q1, p44 Q2).

### 4.3 s 4(4) and the five Bunga Melati 5 steps (3-9, 3-11)

**The "relevant person"** is the person who would be **liable in personam**, i.e. the party you'd sue personally.

| Step | Ask | Standard |
|---|---|---|
| 1 | Does the claim fit a s 3(1)(d)–(q) head? | Jurisdictional facts on a balance of probabilities; an arguable case that the claim is of that type |
| 2 | Does it arise **in connection with a ship**? | Balance of probabilities |
| 3 | **Who** would be liable in personam? | Identify only; no need to prove liability |
| 4 | When the **cause of action arose**, was that person the owner, **charterer**, or in possession or control of the ship? | Balance of probabilities |
| 5 | When the **action is brought**, is that person the **beneficial owner of all the shares** or the **demise charterer** of that ship, or the beneficial owner of a **sister ship**? | Balance of probabilities |

The source is *The Bunga Melati 5* [2012] 4 SLR 546 at [112].

**Notice the two dates.** At step 4, **any** charterer (even a time charterer) is enough. At step 5, only **ownership or a demise charter** will do.

**Examples:**

- A repair yard was engaged by the owner, who still owns the ship. Steps 4 and 5 are met through the owner (SQ p47 Q10).
- A time charterer sues the **demise charterer**, who is still the demise charterer when the action is brought. That ship can be arrested (SQ p46 Q7).

### 4.4 Sister ships and one-ship companies (3-10)

Under s 4(4)(d) you may arrest **any other ship** that the relevant person **beneficially owns (all shares)** when the action is brought.

**Can arrest:** another ship **owned** by the carrier that issued the bills of lading (SQ p45 Q5).

**Can't arrest:**

- a ship the relevant person only **charters by demise** (it isn't theirs);
- a ship in the **same managed fleet** but owned by a **different one-ship company**;
- a ship belonging to the **manager**, who isn't the person liable.

**Example (KESPAR collision):** KESPAR, on bareboat charter to Brendon Rodder, collides and damages cargo.

- **VARDEE** belongs to a different one-ship company managed by the same managers. It **can't** be arrested.
- **MADDISSON** is **owned** by Brendon Rodder. It **can** be arrested as a sister ship, because Rodder was KESPAR's charterer in possession at the time of the collision (step 4) and owns MADDISSON now (step 5).

**One-ship companies** are treated as separate owners if the structure existed **before** the claim arose (*The Skaw Prince*). Transfers into new companies after the claim may be attacked as shams.

### 4.5 Maritime lien v statutory lien: what survives a sale (3-3, 3-4, 3-12)

| | Maritime lien | Statutory lien |
|---|---|---|
| Which claims | **Salvage, collision damage, master's and crew's wages** | Other s 4(4) claims (bunkers, repairs, cargo, charterparty) |
| When it arises | **Automatically**, when the event happens | Only when the **in rem claim is issued**, once ss 3 and 4 are satisfied |
| Sale **before** the action | **Survives**: it travels with the ship | **Defeats** the claim against that ship (*The Monica S*); look for a sister ship instead |
| Sale **after** the action | Survives | Survives: the claim is protected and the time bar stops running |

**Example:** a bunker supplier is unpaid, and the owner sells the ship before the supplier issues its claim. The supplier **can't** arrest that ship, so it should **issue fast**. A crew member's wage claim would survive the sale.

**SQ p46 Q8 traps:**

- A time charterer's claim carries **no** maritime lien.
- No pre-existing "statutory lien" is needed: issuing the claim **creates** it.
- A demise charter that's only **allegedly** terminated (for repudiatory breach) is treated as still running for s 4(4)(c).

### 4.6 Priorities when the sale price isn't enough (3-6)

1. The Sheriff's commission and expenses.
2. The arresting party's costs of arrest, preservation and sale, which benefit everyone.
3. **Maritime liens.**
4. **Possessory liens**, e.g. a repairer holding the ship.
5. **Mortgages.**
6. **Statutory liens**, shared pari passu among themselves.

**Trap:** **arresting first gives no priority** for the claim itself. A mortgagee is paid ahead of the bunker supplier who arrested the ship.

### 4.7 Full and frank disclosure (3-14)

An arrest is applied for **ex parte**, so the claimant must disclose **all material facts**, including ones that hurt its case.

- **What must be disclosed:** the claimant needn't list every defence the owner might run, because the merits threshold is low. But it **must** disclose anything that would be a **"knock-out blow"** or would make the arrest an abuse (*The Eagle Prestige*), e.g.:
  - an earlier arrest or action for the same claim;
  - doubts whether the defendant contracted as agent or principal;
  - restructuring orders in play.
- **If it fails:** the warrant may be set aside, and damages may follow **only** if the failure was deliberate or malicious (see 4.10).

### 4.8 The security demand: how much, and how (3-18, 3-19)

After the arrest, the owner puts up security to free the ship.

**How much:** the claimant's **reasonably arguable best case**, i.e. principal, **plus interest (usually up to 3 years)** and **costs** (*The Moschanthy*). It's capped at the **value of the ship**. The demand must be quantified with a breakdown (*The H156*).

**Unreasonable demands (2023 Q39):**

- insisting on **one form only**, e.g. "bank guarantee or nothing";
- a take-it-or-leave-it deadline, e.g. **48 hours**, which is oppressive;
- security answerable only to a **foreign court's** judgment;
- asking for the principal only and leaving out interest and costs. That's **inadequate**, not "reasonable".

**Acceptable forms of security:**

| Form | Comment |
|---|---|
| Bank guarantee from a first-class Singapore bank | The best; always accepted |
| Letter of undertaking from a reputable **P&I Club** or H&M underwriter | Fine as such. If the club is in financial difficulty, the claimant may ask for a bank guarantee instead |
| Payment into court | — |
| Bail bond | Rare. One from a foreign club with no Singapore assets was rejected (*The Piya Bhum*) |
| Solicitors' undertaking | Depends on the firm's standing |

The wording must answer to the judgment of the **competent (Singapore) court**.

### 4.9 Setting the arrest aside (3-22)

| Ground | Authority |
|---|---|
| **No admiralty jurisdiction:** the claim doesn't fit s 3(1), or the s 4 tests fail (e.g. the owner isn't the party liable) | *The Bunga Melati 5*; *The Eurohope* |
| **Non-disclosure** of material facts | *The Eagle Prestige* |
| The claim is **legally or factually unsustainable** (struck out) | *The STX Mumbai* |
| The arrest is really **enforcing a settlement** | *The Dilmun Fulmar* |
| The arrest was **outside port limits** | *The Trade Resolve* |

**Traps:**

- "We were only the **demise charterer**, not the owner" is **not** a ground. A demise charterer satisfies s 4(4)(b) and (c).
- **Releasing the ship** doesn't stop the owner challenging the arrest.

### 4.10 Wrongful arrest damages: a high bar (3-23)

**Setting an arrest aside doesn't by itself earn damages.** Not even for non-disclosure.

- **The test:** the claimant acted in **bad faith (mala fides)** or with **gross negligence implying malice (crassa negligentia)** (*The Kiku Pacific*; *The Vasiliy Golovnin*). For example, it arrested knowing it had no factual basis for saying the defendant was liable.
- **Wrongful continuation:** damages can follow from **unreasonably rejecting acceptable security** (*The Evmar*), or from arresting to enforce a settlement (*The Dilmun Fulmar*).
- **Arbitration clause:** it **doesn't bar** an arrest for security (International Arbitration Act ss 6, 7 and 12). Failing to disclose the clause risks the warrant being set aside. Without bad faith or gross negligence, though, damages are **unlikely**.

**If you only remember three things:**

- **Head first (s 3(1)), then route (s 4): mortgage → s 4(2); maritime lien (wages, salvage, collision) → s 4(3), whoever owns the ship; everything else → s 4(4) and the five Bunga Melati 5 steps.**
- **s 4(4) has two dates: any charterer or possessor when the cause of action arose; only owner (all shares) or demise charterer when the action is brought. A sale before issue kills a statutory-lien claim, so look for a sister ship the liable person owns, not one in the same managed fleet.**
- **Security = best arguable case + 3 years' interest + costs, capped at the ship's value, in any acceptable form. Wrongful-arrest damages need bad faith or gross negligence.**
