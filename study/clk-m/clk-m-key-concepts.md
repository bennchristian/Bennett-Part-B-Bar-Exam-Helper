# CLK-M: the harder concepts, explained simply

8 Dec 2026. Drawn from the clk-m Reference Pack. Block numbers (e.g. 0-6) point to `clk-reference-pack-final.pdf`, so Ctrl-F them there. "Side chat" boxes are follow-up questions answered on the day.

**Contents**

1. Data protection, cybersecurity and online harms (Topic 0)
2. Law and technology (Topic 1)
3. Comparative laws: civil law in Indonesia and Thailand (Topic 2)
4. Conflict of laws (Topic 3)

---

## 1. Data protection, cybersecurity and online harms (Topic 0)

### 1.1 What personal data is, and who the PDPA leaves out (0-1, 0-2, 0-3, 0-4)

**Personal data** is data about an individual who can be identified from it, either from that data alone or with other information the organisation has or is likely to get. Three things surprise people:

- **It can be false.** The definition says "whether true or not", so a wrong record about someone is still their personal data.
- **It can belong to two people at once.** A note that "Anna is Ben's mother" is about both of them.
- **It includes the dead, for a while.** An "individual" is a natural person, living or deceased. So the statement "personal data only relates to living individuals" is **false** (SampleQs p89 Q1, answer C).

**The dead, in three bands:**

| Died | What the PDPA does |
|---|---|
| 10 years ago or less | Only the disclosure rules and s 24 (protection) apply |
| More than 10 years ago | The Act does not apply |
| Record 100 years old or more | Out of scope |

**Business contact information** (name, title, business phone, business address, business email) is outside Parts 3 to 6A, as long as it was not given solely for personal purposes. A business card handed over at a conference is not protected.

**Three kinds of person owe nothing under Parts 3 to 6B:**

- an individual acting in a personal or domestic capacity (you, keeping your friends' numbers);
- an employee acting in the course of employment (the employer owes the duties instead);
- a public agency.

- **Trap:** an employee who says "I was only doing my job" must prove both limbs: that they were an employee, and that they were acting in the course of employment (*Reed v Bellingham*).

### 1.2 A data intermediary owes only three things (0-6, 0-39)

A **data intermediary (DI)** processes personal data for another organisation under a written contract. Think of a payroll company running a client's salary data, or a cloud host.

The DI owes **only three things**:

1. **Protect** the data (s 24).
2. **Stop keeping** it once it is no longer needed (s 25).
3. **Tell the organisation** (not the PDPC) of a data breach without undue delay (s 26C(3)(a)). If it works for a public agency, it tells that agency (s 26E).

Everything else stays with the organisation, **as if it processed the data itself** (s 4(3)). So the organisation, not the DI, assesses the breach and notifies the PDPC.

- **Trap:** "the DI must notify the PDPC within 3 days" is wrong. The DI tells its client; the client tells the PDPC.
- **Trap:** using a DI does not pass on responsibility. In the **SingHealth** case, 1.5 million patients' data was taken. SingHealth was fined $250,000 **and** its DI, IHiS, was fined $750,000. Both were liable.

### 1.3 Three kinds of deemed consent, and taking consent back (0-10, 0-11, 0-12, 0-13)

"Deemed consent" means the law treats someone as having agreed though they never said "yes". There are three routes:

| Route | When it works | Everyday example |
|---|---|---|
| **By conduct** (0-10) | The person voluntarily gives the data for a purpose, and it is reasonable that they would | You hand your card to a shop to pay; the shop may pass it to the bank for that purpose |
| **By contractual necessity** (0-11) | The data is given with a view to a contract; it may be used and passed on as reasonably necessary to make or perform it | You book a holiday; the agent passes your name to the hotel |
| **By notification** (0-12) | The organisation (1) assesses there is no likely adverse effect, (2) tells the person the purpose and gives a reasonable time to opt out, and (3) keeps the assessment | A gym writes to members: "we will use your visit data to plan opening hours; opt out within 30 days" |

- **Trap:** deemed consent by notification can **never** be used for marketing messages (1.4 below).

**Withdrawing consent (s 16).** A person can withdraw consent on reasonable notice. The organisation:

- must explain the likely consequences of withdrawing;
- cannot forbid withdrawal;
- must stop, and make its intermediaries and agents stop, unless the law requires otherwise.

### 1.4 Legitimate interests and business improvement: never for marketing (0-8, 0-17, 0-19)

These are two exceptions where **no consent is needed at all**. They look alike, so separate them by purpose.

**Legitimate interests (First Schedule Part 3 para 1).** It works like a balancing scale:

1. The use must be in the legitimate interests of the organisation (or someone else).
2. Those interests must **outweigh** any adverse effect on the individual.
3. **Before** relying on it, the organisation must assess this, identify and reduce the adverse effects, and give the individual reasonable access to information about it.

The other Part 3 grounds need no balancing: evaluative purposes, investigations or proceedings, recovering a debt, legal services and credit bureau reports.

**Business improvement (0-19).** Data may be used, or shared within related companies, to improve goods, services or methods, or to understand or personalise for customers. It needs two things: the identifiable form must be necessary, and a reasonable person would find the use appropriate.

**The marketing rule.** Neither of these exceptions, nor deemed consent by notification, covers sending marketing messages. Marketing needs consent or another basis.

- **Trap:** the statement "consent is not required for marketing purposes" is **false** (SampleQs p90 Q5, answer A). The true statements in that question: no consent is needed where written law requires or authorises it (s 13(b)); an organisation may rely on consent or deemed consent; and no consent is needed where it is clearly in the individual's interests.

### 1.5 The individual's rights: access, correction, no erasure, portability on hold (0-28 to 0-32)

| Right | What the organisation must do | Key detail |
|---|---|---|
| **Access** (s 21) | Give the data, and how it was used or disclosed in the past year | As soon as reasonably possible. If it can't within 30 days, say in writing when it will. May charge a reasonable fee after a written estimate |
| **Correction** (s 22) | Correct an error, and send the correction to organisations it disclosed to in the past year; or annotate the data if it decides not to | Opinions need not be changed. **No fee** |
| **Erasure** | **No such right** | The person can withdraw consent (s 16), and the organisation must stop keeping data it no longer needs (s 25) |
| **Portability** (Part 6B) | **Legislated but not yet in force** | Added in 2020; the section adding it has no commencement date yet |

**When access can or must be refused:**

- **need not give** (Fifth Schedule): evaluative opinions, exam scripts, privileged material, confidential commercial information;
- **must not give**: data that threatens safety or health, causes grave harm, reveals another person's data, or harms the national interest;
- after refusing, keep a copy of the data.

- **Trap:** "the right to have my data deleted" is not an individual's right under the PDPA (SampleQs p92 Q9, answer C). The listed rights are withdrawal, access, correction, portability (not in force) and private action.

### 1.6 Who can sue under s 48O (0-33)

A person who suffers loss or damage **directly** from a breach can sue the organisation in court for an injunction, a declaration or damages.

**The shortcut:** almost every obligation counts, **except Part 3** (ss 11–12, accountability: appointing a data protection officer, having policies, having a complaints process).

| Breach | Can the person sue? |
|---|---|
| No data protection officer (s 11) | **No** (Part 3) |
| No policies or complaints process (s 12) | **No** (Part 3) |
| Consent, purpose, notification (Part 4) | Yes |
| Access, correction (Part 5) | Yes |
| Accuracy, protection, retention, transfer (Part 6) | Yes |
| Breach notification (Part 6A) | Yes |
| Do Not Call (Part 9 Div 3) | Yes, against any person |

- **Timing:** if the PDPC has decided on the breach, the claim must wait until that decision is final.
- **Example:** Dan's employer has no DPO and Eva's has no policies. Neither can sue. Fay's data leaked because there were no reasonable security arrangements (s 24, Part 6). Fay can.

### 1.7 *Reed v Bellingham*: distress counts, loss of control doesn't (0-34)

"Loss or damage" in s 48O needs some harm. *Reed v Bellingham* [2022] SGCA 60 decided what kind.

- **Emotional distress counts** ([107]).
- **Loss of control of your data, on its own, does not** ([108]). Why: every breach involves some loss of control. If that were enough, the "loss or damage" requirement would mean nothing ([109]–[110]).
- **The test is subjective:** did *this* claimant actually suffer distress? How a reasonable person would react is only evidence. Objective signs weigh more than bare statements in an affidavit ([114]).
- **Ordinary upset is not enough.** Negative emotions that are part of everyday life don't count ([116]).

Factors the court weighs ([115]): how sensitive the data is (financial data is sensitive), the kind of breach, the defendant's conduct, the risk of future breaches, and the actual impact on the claimant.

- **Trap:** a claimant pleading "anxiety over losing control of my data" after a breach of ss 11–12 fails twice. Part 3 is outside s 48O, and loss of control is not loss.

### 1.8 The Protection Obligation and the penalty cap (0-40, 0-36)

**Protection (s 24).** An organisation (controller or intermediary) must make **reasonable** security arrangements to prevent unauthorised access, collection, use, disclosure, copying, modification or disposal, and the loss of storage media.

Two trap statements, both **false**:

- "Organisations must adopt recognised standards such as ISO 27001" (SampleQs p91 Q6, answer C). There is no mandated standard and no one-size-fits-all.
- "Organisations must make **all necessary** security arrangements" (SampleQs p92 Q10, answer B). The word is "reasonable".

What is reasonable depends on the nature of the data, the form it was collected in, and the harm to the person if someone obtains or changes it. Arrangements can be administrative, technical and physical.

**The penalty cap (0-36).**

| Annual Singapore turnover | Maximum financial penalty |
|---|---|
| More than $10 million | 10% of that turnover |
| $10 million or less | $1 million |

It applies only to intentional or negligent breaches that are not themselves offences.

### 1.9 Data breaches: is it notifiable, and the 3-day clock (0-41 to 0-45)

Picture it as four steps.

**Step 1: assess.** The organisation assesses a suspected breach reasonably and quickly. The PDPC's guidance says generally within 30 days; the statute itself sets no number. A DI just tells the organisation without undue delay.

**Step 2: is it notifiable?** Yes, if **either**:

- it causes or is likely to cause **significant harm** (harm is deemed for, e.g., a name or ID number plus prescribed data, or an account identifier plus password); **or**
- it affects **500 or more** people.

A breach that is only unauthorised access **within** the organisation is deemed not notifiable.

**Step 3: tell the PDPC** as soon as practicable, and **no later than 3 calendar days after the day the organisation assesses the breach as notifiable**. A late notice must give reasons.

- **Trap:** the 3 days run from the **assessment**, not from discovery.

**Step 4: tell the individuals**, on or after telling the PDPC, but only for **harm-type** breaches. A breach notifiable only because of its size (500+) does not need individual notice. There are exceptions: remedial action or prior technological protection makes harm unlikely, the PDPC or a law-enforcement agency directs otherwise, or the PDPC waives it.

### 1.10 Cybersecurity Act: what becomes CII, and what the owner must do (0-46 to 0-52, 0-69, 0-70, 0-72, 0-88)

**What is CII?** A computer system is designated **critical information infrastructure** if (s 7(1)):

1. it is necessary for the continuous delivery of an **essential service** (one listed in the First Schedule, e.g. energy, water, banking, healthcare, aviation) and losing it would be debilitating; **and**
2. it is located wholly or partly in Singapore.

A system wholly outside Singapore can also be designated if it would otherwise qualify (s 7(1A)). Designation lasts **5 years**. Who owns it, or where the owner is incorporated, is not a test.

A "computer system" is interconnected computers designed for specific functions, including both IT and OT (operational technology, e.g. industrial control systems) (s 2).

**Two related designations:**

- **Third-party-owned CII (s 16A):** the system is needed for the essential service but the service provider doesn't own it. The provider is designated responsible for its cybersecurity, for 5 years, with duties that mirror an owner's.
- **System of temporary cybersecurity concern (s 17):** a high risk of attack, plus serious harm to national interests if compromised. Lasts at most **one year**.

**The CII owner's duties, by number:**

| Duty | Time |
|---|---|
| Report material changes to the system (s 10) | 30 days |
| Report a change of beneficial or legal ownership (s 13) | **7 days** |
| Report prescribed cybersecurity incidents (s 14) | Prescribed period |
| Audit (s 15) | At least once every **2 years** |
| Risk assessment (s 15) | At least once **a year** |
| Give audit or assessment reports to the Commissioner | 30 days after completion |

Incident reporting covers incidents affecting the CII, any other system under the owner's control (connected or not), and a supplier's system connected to the CII.

**Codes of practice (s 35A).** A code has **no legislative effect**, yet the owner **must comply** unless the Commissioner waives it. Owners must also follow the Commissioner's written directions (s 12).

- **Trap:** "providing the essential service using the CII" is **not** one of the owner's duties (SampleQs p89 Q2, answer A). The Act protects the system; it doesn't make the owner run the service.

### 1.11 POHA: s 3 v s 4, the statutory tort and protection orders (0-55, 0-56, 0-60, 0-61)

The two main harassment offences differ in **intention** and **penalty**:

| | s 3 | s 4 |
|---|---|---|
| Mental element | **Intends** to cause harassment, alarm, distress or humiliation | No intention needed: conduct seen by someone **likely** to be caused it |
| Conduct | Threatening, abusive, insulting, sexual or indecent words or behaviour; **or publishing identity information** of the target or a related person | Threatening, abusive, insulting, sexual or indecent words or behaviour |
| Penalty | Fine up to $5,000 and/or up to 6 months | **Fine only**, up to $5,000 |
| Defence | Reasonable conduct | No reason to believe it would be seen; or reasonable conduct |

**Suing for harassment.** A victim of ss 3, 4, 5 or 7 can claim damages under the **s 11 statutory tort**. The common-law tort of harassment is **abolished** (s 14).

Since 29 Jun 2026, the court may add **enhanced damages** (s 11A) if all three hold: the conduct was at least partly online; the victim made a reasonable written request to deal with it; and the respondent, without reasonable excuse, failed to do so in reasonable time.

**Protection orders.** The court needs to be satisfied of three things: a contravention of ss 3 to 7, that it is likely to continue or be repeated, and that an order is just and equitable.

### 1.12 POHA's false-statement orders: which order for which target (0-62 to 0-67, 0-71)

Every order needs the same base (0-67): a **false statement of fact** about the applicant, proved on the balance of probabilities, and an order that is **just and equitable**. The respondent need not know the statement is false. An order can be made even if the post was amended or taken down.

Then choose by **who the order is aimed at**:

| Order | Against | Makes them |
|---|---|---|
| Stop publication (s 15A) | The publisher, or anyone else | Stop publishing it, and anything similar |
| Correction (s 15B) | The publisher | Publish a correction notice |
| Disabling (s 15C) | An internet intermediary | Block access by users in Singapore |
| **Targeted** correction (s 15D) | An internet intermediary | Send a correction to the users in Singapore who saw it |
| **General** correction (s 15E) | A **prescribed** newspaper, broadcaster, telco or intermediary | Carry a correction to its own readers or users, even though it never published the statement |
| Administrator orders (ss 15CA, 15CB) | The person who runs a chat group, forum or page | Stop it there, or publish a correction |

- **The extra hurdle for a general correction order:** the statement must have caused, or be likely to cause, **serious harm** to reputation. The Act gives two illustrations: a lawyer falsely accused of taking client money loses clients; a false adultery claim spreads widely on social media.
- **Trap:** there is **no "specific correction order"** (SampleQs p89 Q3, answer C).

**If you only remember three things:**

- **A DI owes only protection, retention and telling its client of a breach. The client keeps every other duty and notifies the PDPC within 3 calendar days of assessing the breach as notifiable.**
- **Marketing always needs consent: no legitimate interests, business improvement or deemed consent by notification. And there is no right to erasure.**
- **s 48O covers everything except Part 3. Distress is loss; loss of control alone is not (*Reed*).**

---

## 2. Law and technology (Topic 1)

### 2.1 Easterbrook v Lessig: is cyberlaw a subject at all? (1-2, 1-4)

This is a debate between two scholars.

**Easterbrook: "the law of the horse".** Nobody teaches "the law of the horse". Horse sales are contract law, horse kicks are tort law, and so on. Grouping law around one technology is, in his words, "doomed to be shallow and to miss unifying principles". So study the general rules. His prescription: clear rules, property rights and bargaining institutions.

**Lessig: cyberspace is special.** Cyberspace is distinctive enough to study on its own. The reason is **not** that it is new. It is that its **architecture (code) regulates behaviour**. So law must regulate code if it wants to protect constitutional values.

| Question | Answer |
|---|---|
| What does Easterbrook's analogy mean? (SampleQs p94 Q6) | **B:** grouping Internet laws into a separate area focuses on one technology instead of developing sound principles |
| Why does Lessig think cyberspace deserves study? (SampleQs p95 Q7) | **C:** its architecture can regulate behaviour, not merely because it is new |

- **Trap:** "technology moves faster than law" is a point Easterbrook makes, but it is **not** what the horse analogy means.

### 2.2 Lessig's four modalities: regulations count as law (1-3, 1-8)

Imagine a person as a dot (the "pathetic dot"), pushed around by four forces:

| Modality | What it is | Smoking example |
|---|---|---|
| **Law** | Statutes, (formal) regulations, liability rules, property rules | A ban on smoking in restaurants |
| **Norms** | Culture, custom, "soft" law | Friends frowning at you |
| **Market** | Supply, demand, price | Cigarette taxes |
| **Architecture** | Physical space and **code** | Filters, or no ashtrays |

**How law works.** Law can act **directly** (do this or be punished) or **indirectly**, by changing one of the other three (e.g. taxing cigarettes).

**Code v law.** Law tells you how to behave and punishes you afterwards. Code sets the conditions of access in advance: some things are simply impossible. And code is **plastic**: whoever writes it chooses it. Hence "code is law".

- **Trap:** "regulations" is **not** a fifth modality. Formal regulations are part of **law**. So in a "which is NOT one of the four?" question, "regulations" is the answer; "codes" belongs to architecture.

### 2.3 How to think about regulating technology (1-6, 1-7, 1-9 to 1-12)

**Before or after the harm?**

- **Ex ante regulation** controls conduct before harm (a speed limit).
- **Ex post liability** responds after harm (a negligence claim).

**How formal is the rule?** A spectrum: formal regulation (legislation) → quasi-regulation (state-backed soft law such as codes of practice) → self-regulation by industry.

**Three scholars' views:**

- **Bennett Moses:** don't ask about "technology regulation". Ask how to protect values and reduce harm as the socio-technical landscape changes. Rules can be technology-specific, risk-specific or technology-neutral.
- **Yeong Zee Kin:** "technology regulation" is a misnomer. Law regulates how technology is applied and supplied. Laws are overarching and enforced after the event; regulations are role-specific and set standards in advance.
- **The Collingridge dilemma** (coined by David Collingridge, **not** Bennett Moses): early on you know too little to regulate well; later the technology is entrenched and costly to change.

**The legal tortoise and the technological hare.** Does law always crawl while technology leaps? The debate is between waiting (so as not to stifle innovation) and regulating before the risks arrive.

### 2.4 The automobile story: Lessig's theory played out (1-13 to 1-16, 1-62)

Cars are the worked example of how law meets a new technology.

1. **Old rules first.** Courts applied horse-carriage negligence rules to cars, stretching "driver" to cover motorists (the "law of the metal horse").
2. **Liability wasn't enough.** There were many accidents and many defendants who couldn't pay. So the UK Road Traffic Acts of the 1930s brought **compulsory insurance**. Compensation still depended on proving negligence.
3. **All four modalities moved.** Norms shifted (the stigma of "jaywalking"; calling crashes "accidents"), architecture changed (roads, sidewalks), and law followed (jaywalking offences). This is a US account.

The lesson: markets are held by corporations, law by governments, norms by communities. Ask who has power over the code, and look for "we've handled this before".

**Automated vehicles (Soh).** Motor accident law looks "driver-centric", so it seems unable to handle cars with no driver. Soh argues that "control" in tort means **influence over risk**, not physical control. On that view, manufacturers, software developers, fleet operators and consumers all control some of the risk, so existing tort principles can allocate liability.

### 2.5 The Electronic Transactions Act: four rules to know (1-18, 1-20, 1-21, 1-22)

**Background.** In *Chwee Kin Keong v Digilandmall*, the parties agreed that ordinary formation rules apply to internet contracts ([29]); the court did not refer to the ETA.

| Rule | What it says | Plain example |
|---|---|---|
| **s 14: website listings** | A proposal open to the public, including interactive ordering, is an **invitation to make offers**, unless it clearly intends to be bound | A product page is like a shop window; your order is the offer |
| **s 13: receipt** | Received when capable of being retrieved at a **designated** address. At an undesignated address: when retrievable **and** the addressee knows it was sent there | An email to the address in the contract counts on arrival; one to a random staff inbox counts only once they know |
| **s 15: automated systems** | A contract isn't invalid just because no human reviewed what the system did | Two trading bots can make a binding contract |
| **s 16: input errors** | A person who mistypes, with no chance to correct it, may withdraw that part, if they tell the other side promptly and got no material benefit | You type 100 instead of 10 and the site had no "review order" page |

**Writing and signatures (ss 6–8).** Electronic records, writing and signatures are treated like paper ones.

### 2.6 What the ETA does not cover (1-23, 1-24)

The ETA's Part 2 rules on electronic records and signatures don't apply to the First Schedule matters (s 4). Remember them as **wills, trusts and land**:

- making a will;
- indentures, declarations of trust and powers of attorney (but **not** implied, constructive or resulting trusts, or a lasting power of attorney);
- contracts for the sale of land, and conveyances or transfers of land.

**The 2026 change.** From **19 Nov 2026**, land contracts and conveyances done in a **prescribed electronic transaction system** are no longer excluded (new Part 2B, ss 16T–16Y).

- **In the exam:** if a question asks for "the excluded matters" and the facts don't mention a prescribed electronic system, **land is still excluded** under both versions.
- **Trap:** negotiable instruments and bills of lading are **no longer** excluded. Since 2021 they can exist as electronic transferable records (Part 2A).

### 2.7 *B2C2 v Quoine*: whose mind counts when a computer contracts? (1-26 to 1-31)

**Facts.** Quoine ran a crypto exchange. A failed software update thinned its market. Forced margin-call buys then hit B2C2's pre-programmed orders at **10 BTC per ETH**, about 250 times the market rate (around 0.04). Quoine reversed the trades. B2C2 sued.

**The question.** Unilateral mistake needs someone to know the other party was mistaken. But the trades were made by algorithms, with no human watching. Whose knowledge counts?

**The Singapore Court of Appeal's answer:**

1. **The programmer's** ([98]). Deterministic algorithms do only what they were programmed to do, so look to the person who wrote them.
2. **The test** ([103]): when programming, did the programmer know (actually or constructively) that the offer would only ever be accepted by someone under a mistake, and was he acting to take advantage of it?
3. **When** ([104]): from the time of programming up to the contract. Quoine's idea of imagining a "hypothetical meeting on the trading floor" was rejected.
4. **Result** ([115]): no mistake. The algorithms "operated as they were meant to". The counterparties were wrong about how reliable the platform was, not about a term of the contract.

**The dissent.** Lord Mance IJ would have asked what a **reasonable trader**, knowing the circumstances, would have thought ([200]).

### 2.8 Network effects: why platforms win (1-34 to 1-38)

A **network externality** means more participants on a platform make it more valuable for everyone else (SampleQs p93 Q2, answer B).

| Type | Meaning | Example |
|---|---|---|
| **Cross-side** | More users on one side help the **other** side | More riders bring more drivers, and vice versa |
| **Same-side** | Users on the **same** side help or hurt each other | On Tinder, more of the other side helps (cross-side positive), but more rivals on your own side hurts (same-side negative) |

**Critical mass.** A new platform faces a vicious circle: no sellers, so no buyers, so no sellers. Past critical mass, each side pulls in the other. The platform must then **keep** that mass. Imagine Grab losing half its drivers overnight (a hypothetical).

- **Trap:** harm to people **outside** the platform, like second-hand smoke, is **not** a network externality.

### 2.9 Platform workers: *Uber v Aslam* and the Platform Workers Act (1-39, 1-42 to 1-45)

***Uber v Aslam* (UK).** The case was decided on **who the contracts were with**: Uber contracted with drivers to serve its users. It was not a mere booking agent between drivers and passengers. The court also said:

- because the statute protects vulnerable workers, the written contract is **not** the starting point;
- control shows subordination and dependence;
- freedom to choose when to log on did not stop the drivers being workers.

**Singapore's approach is different.** Platform workers are **not** made employees. They get their own status under the Platform Workers Act.

**Who is a platform worker (s 5)?** Someone with an agreement with a platform operator, under its **management control**, paid or benefiting, and in Singapore.

**Management control (s 6(1)) needs all three:**

1. the operator uses data on users and workers for a specified purpose (eligibility, task allocation, payment);
2. there is no regular or routine human intervention;
3. there is a Second Schedule restriction (on how, when or how well work is done, price negotiation, building your own clientele, hours, or incentives and penalties).

**The presumption (s 6(3)–(4)).** Control is presumed from a platform work agreement plus tasks reached through the operator's app or website.

- **Escaping the Act:** the operator must show no data use, regular human intervention, or no Second Schedule restriction. That would be surprising in practice.

### 2.10 Platform defamation: who publishes a comment? (1-46 to 1-49, 1-63)

***Lee Hsien Loong v Leong Sze Hian*.** Sharing a link to a defamatory article on Facebook, without comment, was **publication** of the article. The post was public and drew reactions and shares within hours. The platform's own liability was not in issue.

***Fairfax Media v Voller* (High Court of Australia, 5:2).** News outlets ran Facebook pages. Users posted defamatory comments under the stories. Who published those comments? **The page owners**, not Facebook.

- Publication needs only **intentional participation**: voluntary and active, however small, and whether or not you know the content ([62], [66]).
- It happened when the comments were read ([98]).
- The rule is strict: in *Webb v Bloch*, committee members who approved a circular were its publishers though some never read it ([69]).
- Fairfax ran its page for readership and ad revenue, so calling itself a passive victim had "an air of unreality" ([101]–[102]).

**And the platform itself?** It is still open: adoption, doing nothing once notified, and how far the design helps the defamatory meaning. Singapore has no equivalent of the US s 230 shield and no platform-defamation case.

***Dow Jones v Gutnick*.** Online defamation happens **where the material is downloaded and read**. An article written in New York and hosted in New Jersey was published in Victoria, so Victorian law applied. The US rule (publication at the server) was rejected.

### 2.11 Blockchain: what it is for, and why tampering is hard (1-50 to 1-52)

**The original purpose.** To solve **double-spending** (spending the same digital coin twice) without a bank. A peer-to-peer network keeps a timestamped record that gives "computational proof of the chronological order of transactions". Trust in banks is replaced by trust in code.

- **SampleQs p95 Q9, answer D:** to store data securely, in a decentralised way, without trusted third parties.
- **Trap:** not anonymous payments (transactions are public); not "digital cash" (that is a use, not the purpose).

**How it works, simply:**

1. A **block** is just a packet of data (transactions).
2. A **hash** turns the block into a fixed string of gibberish that can't be worked backwards, only guessed and checked.
3. Each block contains the hash of the **whole** previous block. Change one old block and every later hash breaks.
4. **Proof of work:** miners race to find a number that, hashed with the block, gives the required leading zeros. Winning is just guessing.
5. **The longest chain wins.**

**Tamper-resistance is probabilistic, not absolute.** To rewrite history, an attacker must redo the changed block and every later one, and overtake the honest chain. The odds fall fast as blocks are added. An attacker can win with over 50% of the computing power (a "51% attack"), an easy puzzle, few blocks, or luck. Bitcoin hasn't been hacked this way; Ethereum Classic, a thin chain, was.

### 2.12 AI: rules v patterns, what "learning" means, and "large" models (1-56 to 1-61)

**Symbolic v statistical AI** (SampleQs p93 Q3, answer D):

| | Symbolic AI | Statistical AI (machine learning) |
|---|---|---|
| How it works | Explicit rules and knowledge bases written by people | Finds implicit patterns in data |
| Example | Susskind's 1987 divorce expert system, which works backwards from the conclusion through its rules | Most modern systems |
| Weakness | Writing every rule costs too much | Reflects only what the data says |

- **Trap:** symbolic AI is not "1950s technology" or "useless for practical problems". Its problem is cost.

**What "learning" means** (SampleQs p96 Q10, answer C). It means **adjusting numbers** (weights or parameters) in a mathematical model until the fit to the data stops improving. It is a metaphor. There are no biological neurons, and nothing becomes sentient.

**Language models** (SampleQs p94 Q4, answer C). A language model is trained to predict missing words in text. **"Large"** means a large number of **parameters** (GPT-3.5: 175 billion). It does not mean a lot of training text: every language model is trained on a large corpus.

**Don't treat AI as a person.**

- **Legal dispositionism:** blaming the AI's "intentions" is the Fundamental Attribution Error. Look at the people around it: regulators, makers, programmers, operators, users.
- **DABUS:** claims that an AI should be named as inventor failed everywhere.
- **It is just maths:** the systems are matrix maths ("an Excel table writ (very) large"). That doesn't mean there is nothing to worry about.

**If you only remember three things:**

- **Lessig's four modalities are law, norms, market and architecture (code). "Regulations" is part of law, not a fifth modality.**
- ***B2C2*: for a deterministic algorithm, look at the programmer's knowledge, from programming to contract. No mistake: the algorithms worked as designed.**
- **AI "learning" is adjusting numerical weights. "Large" means many parameters. Blockchain's purpose was decentralised storage without trusted third parties.**

---

## 3. Comparative laws: civil law in Indonesia and Thailand (Topic 2)

### 3.1 Where civil law comes from: codes first, cases persuade (2-1, 2-2, 2-3)

**The code is king.** Civil-law systems are codified. The code is the main source and the first port of call, and it aims to be complete. Indonesia's Civil Code dates from 1847 (Dutch); Thailand has its Civil and Commercial Code (CCC).

**Cases: no stare decisis.** No single decision binds a later court.

- Once case law is **uniform** on a point, it persuades (**jurisprudence constante**).
- Conflicting decisions carry no weight.

**Doctrine (academic writing)** is a significant, formally recognised source that shapes how codes are read. In Indonesia, Dutch scholars' readings of the 1847 Code are a source of law.

| Question | Answer |
|---|---|
| Role of judicial decisions? (SampleQs p99 Q6) | **C:** codes are the main source; decisions may persuade, but legislation comes first |
| Role of doctrine? (SampleQs p99 Q5) | **B:** significant and formally recognised in civil law; only persuasive in common law |

### 3.2 Making a contract, and when consent is defective (2-8, 2-14, 2-15, 2-46, 2-47)

**Formation.** A civil-law contract needs:

- consent;
- capacity (a company can only do acts useful for its purpose);
- lawful, certain content not against public order.

**No consideration is needed.** A promise to give something for nothing can bind.

**Pre-contract negotiations.** Civil law readily admits them to interpret a contract (they aren't conclusive), because it looks for what the parties really meant. Common law generally excludes them.

**Defective consent: Indonesia.** Consent given by mistake, or got by duress or fraud, is defective (Art 1321). The contract is **not void automatically**: the affected party must **ask for nullification** (Art 1449), generally within five years (Art 1454).

- Mistake counts only if it goes to the substance of the subject matter, or the identity of a person who was the reason for the contract (Art 1322).
- Fraud must be such that the other party would never have contracted without it, and it must be **proved, not presumed** (Art 1328).

**Defective consent: Thailand.** Thailand splits void from voidable:

| Defect | Effect |
|---|---|
| Mistake as to an essential element (s 156) | **Void** |
| Mistake as to an essential quality of the person (s 157) | Voidable |
| Mistake caused by your own gross negligence (s 158) | No relief |
| Fraud without which the act would not have been made (s 159) | Voidable |
| Incidental fraud: only worse terms (s 161) | Compensation only |
| Intentional silence about a fact the other side didn't know, without which they wouldn't have contracted (s 162) | **Deemed fraud** |

- **Time (s 181):** avoid a voidable act within one year of when it could be ratified, and within ten years of the act.
- **Exclusion clauses (s 373):** an advance clause excluding liability for your **own fraud or gross negligence** is void.

### 3.3 Reading the contract: Indonesia v Thailand (2-9 to 2-13)

**Indonesia (Civil Code):**

- **Clear words win (Art 1342).** If the wording is clear, you may not interpret it away.
- **Only if unclear**, use the canons: seek the parties' intent over the literal words (1343), prefer the meaning that makes the clause work (1344), suit the contract's nature (1345), use local custom (1346–1347), read the whole contract (1348).
- **In doubt, against the requester (Art 1349):** read the contract against the party who asked for it, and in favour of the party who bound himself.

**Thailand (CCC):**

- **Real intention (s 171):** look for the real intention, not the literal words. "Investment" contracts that were really loans were treated as loans.
- **Good faith and custom (s 368):** interpret as good faith requires, considering ordinary custom.
- **Gap-fillers (ss 10–14):**

| Section | Rule |
|---|---|
| s 10 | Prefer the meaning that gives effect |
| s 11 | In doubt, in favour of the **obligor** (the one who owes) |
| s 12 | Words beat figures |
| s 13 | The lowest amount governs |
| s 14 | If language versions differ and the intent is unclear, the **Thai** text wins |

- **Compare:** Indonesia's Art 1349 favours the party who bound himself; Thailand's s 11 favours the obligor. Both give the benefit of the doubt to the party who owes the performance.

### 3.4 Good faith and abuse of rights in Thailand (2-16 to 2-19)

**Good faith runs through everything.**

- **s 6:** everyone is **presumed** to act in good faith.
- **s 368:** contracts are read as good faith requires, considering custom. Without custom, as a person of ordinary prudence in good faith would. Example: a right to "use the path" includes driving on it.
- Good faith governs interpretation **and** performance, in contract and tort. It can even override express terms or imply a duty.

**Abuse of rights (s 421).** Exercising a right **whose only purpose is to injure** someone else is a wrongful act. The aim must be one-sided injury.

- **Example (SampleQs p100 Q8, answer C):** a landowner builds a billboard only to block her neighbour's sunlight. Owning the land doesn't protect her, because her sole purpose was to injure.
- **Trap:** physical damage isn't needed. s 420 protects "any right" of another. Breaking planning rules is not the test.

### 3.5 Contract remedies: performance first, termination is hard (2-20 to 2-24, 2-48)

Civil law flips the common-law order.

| Remedy | Civil law | Common law |
|---|---|---|
| **Specific performance** | Preferred; refused (France, Germany) only if impossible | The exception |
| **Termination** | Needs a material or fundamental breach | Depends on the term breached |
| **Damages** | For any breach; lost profits recoverable; usually no punitive damages | The normal remedy |
| **Notice** | Usually you must notify the breach or demand performance first, giving a last chance (France: no damages until formal notice) | Not generally needed |
| **Mitigation** | France: no general duty in tort, only exceptionally in contract | Required |

**Indonesia: termination needs a court (Art 1266).** In a two-sided contract, non-performance is treated as a condition that ends the contract, but the contract is **not void automatically**. Termination must be **requested from the court**, even if the contract has a termination clause. Without a clause, the judge can give the defendant up to one month to perform.

- **Trap:** a party under Indonesian law cannot simply send a termination letter and walk away. With an arbitration clause, it goes to the tribunal instead (3.8).

### 3.6 Election of remedies: choose quickly or you lose (2-25)

After termination, the code says what relief you get, so **choosing** matters.

The obligee must promptly give up performance and choose:

- **positive damages:** put me where I'd be if the contract had been performed; **or**
- **negative damages:** put me where I'd be if the contract had never been made.

**Stay silent and you're deemed to insist on performance**, with damages only for delay. The case study is Turkish; the Indonesian and Thai codes are similar.

- **SampleQs p101 Q10, answer C:** election matters because different remedies are available after termination and the code prescribes the relief.
- **Trap:** damages are not the only remedy after termination, and you can't run inconsistent remedies without choosing.

### 3.7 Delict: Indonesia's Art 1365 v Thailand's s 420 (2-26 to 2-31)

"Delict" is the civil-law word for tort.

| | Indonesia, Art 1365 | Thailand, s 420 |
|---|---|---|
| Rule | Every unlawful act causing damage obliges the wrongdoer to compensate | A person who wilfully or negligently, and unlawfully, injures the life, body, health, liberty, property or **any right** of another must compensate |
| Elements | Unlawful act, fault (intent or negligence), damage (material or immaterial), causation | Wilful or negligent, unlawful, injury to a protected interest |
| Compensation | Money for lost assets, repair, restoration costs, and compensation for suffering or harm to reputation | Court fixes manner and extent, including return of property or its value (s 438); forms set out in the CCC |

**Thailand's extras:**

- **Vicarious liability (ss 425–437):** an employer is jointly liable for an employee's acts in the course of work (s 425). A vehicle owner or controller is liable unless it was force majeure or the victim's fault (s 437).
- **Prescription (s 448):** **1 year** from when the victim knew of the act and who is liable, or **10 years** from the act, whichever comes first. A longer criminal period applies if the act is also a crime.

### 3.8 Which court? Competence in Indonesia and Thailand (2-32 to 2-35, 2-49)

"Competence" is the civil-law word for jurisdiction. Indonesia has two kinds:

| | Relative competence | Absolute competence |
|---|---|---|
| What it is | **Where:** which district court geographically | **What:** which kind of court, by subject matter |
| Rule | Sue in the district of the defendant's domicile, or actual residence if unknown (Art 118(1) HIR) | E.g. an arbitration clause takes the dispute away from the District Court |
| How raised | The defendant files an **exception**, decided before the merits | Can be raised **any time**; the court must notice it itself |

**Arbitration ousts the court (Arts 3, 11, Arbitration Law).** A written arbitration agreement removes the District Court's jurisdiction, and it must refuse to intervene. District courts may only **register, set aside and enforce** international awards.

- **Exam tip:** a defendant with an arbitration clause should raise it as an **absolute-competence** exception, not counterclaim in the District Court.

**Thailand.** Sue where the cause of action arose or where the defendant is domiciled (CPC s 4). Four specialised courts sit nationwide: Labour; IP and International Trade; Tax; Bankruptcy. Most appeals from them go straight to the Supreme Court.

### 3.9 Ex aequo et bono: deciding on fairness, not law (2-36, 2-37, 2-38)

*Ex aequo et bono* means "according to what is fair and good".

| Who decides | Can they depart from the law? |
|---|---|
| **Indonesian courts** | A party may ask for relief on justice and fairness. Judges must explore society's sense of justice (Art 5(1)) and can't refuse a case because the law is unclear (Art 10(1)) |
| **Arbitrators given the mandate** | Yes, but **not** from mandatory provisions (*dwingende regels*) |
| **Arbitrators without the mandate** | No: they decide on the law, like a judge |

- **Trap:** even with the mandate, mandatory rules still bind.

### 3.10 Discovery and privilege: little disclosure, confidentiality not privilege (2-39 to 2-45)

**Discovery.** In civil law, each party gathers its evidence before filing and shows **its own** documents. There is no general right to demand documents from the other side.

- **Indonesia:** no compulsory disclosure. The court may order specific documents but very rarely does.
- **Thailand:** no duty to disclose. A party lists the documents it relies on at least 7 days before the hearing (originals only). A request for the other side's document works only if you hold a copy of it or a reference to it.

**Privilege.** Civil law has a **lawyer's duty of confidentiality**, not a client's privilege. The difference matters:

| | Common-law privilege (Singapore) | Civil-law confidentiality |
|---|---|---|
| Whose right? | The client's | The lawyer's duty |
| In-house lawyers | Covered | Generally **not** covered |

- **Indonesia:** confidentiality attaches to licensed Indonesian advocates (in-house only if licensed). Regulators such as the KPK can seize documents with no right to withhold.
- **Thailand:** no legal professional privilege. The **lawyer**, not the client, may refuse to disclose, but the court can compel disclosure if the refusal is unreasonable.
- **SampleQs p98 Q3, answer B:** a Thai in-house counsel cannot claim privilege over work done earlier at a law firm, and the police can access the documents.

**If you only remember three things:**

- **Codes come first, with no stare decisis: uniform case law persuades (jurisprudence constante), and doctrine is a recognised source. No consideration is needed.**
- **Civil law prefers specific performance. In Indonesia termination must be asked of the court (Art 1266), and an arbitration clause ousts the District Court.**
- **Thai s 421: a right used only to injure is a wrongful act. Civil law has confidentiality, not privilege, and in-house lawyers are generally outside it.**

---

## 4. Conflict of laws (Topic 3)

### 4.1 Which law governs a contract: the three stages (3-1 to 3-5)

Ask three questions, in order. Stop at the first that gives an answer.

| Stage | Question | Key point |
|---|---|---|
| **1. Express choice** | Did the parties write down a governing law? | It applies even if the law has no connection to the deal. Only limit: it must be bona fide and legal (*Peh Teck Quee*) |
| **2. Implied choice** | Did they actually, but silently, choose one? | Look at a jurisdiction or arbitration clause, language, form, related contracts, currency, residence, place of performance |
| **3. Objective choice** | Which law would reasonable businesspeople have chosen? | Same factors, different weight: **place of performance** and the law of related contracts weigh most (*First Laser*); international language, forms and currencies weigh little |

- **The bona fide limit (SampleQs p102 Q2, answer C):** parties pick Y law only to escape X's competition law. The choice may fail, because a choice made **solely to evade** a foreign law is not bona fide.
- **The chosen law must be a state's law.** Model laws and soft law don't count.
- **Formation and agency** follow a similar three-stage rule (*Solomon Lew*).

- **Exam tip (SampleQs p102 Q1):** seller in X, buyer in Y, payment on delivery in Y, no clause. Answer on the stem's facts: **no clause → C** (place of performance, Y law, *First Laser*). The official key says D ("express governing law clause"), which relies on a clause the stem doesn't give. If the stem has a clause, choose D.

### 4.2 Which law governs a tort: double actionability (3-6 to 3-10)

**The rule: "double or nothing".** A tort claim in Singapore succeeds only if it would succeed under **both**:

1. Singapore law (the **lex fori**, law of the forum); **and**
2. the law of the place of the tort (the **lex loci delicti**) (*Rickshaw*).

**Where is the "place of the tort"?** It depends on the tort:

| Tort | Place | Case |
|---|---|---|
| Negligence | Where the defendant's negligent **conduct** happened (not where the damage was) | *Man Diesel* |
| Misrepresentation | Where the statement was **received and acted on** | *JIO Minerals* |
| Conspiracy | The place **most connected** with the conspiracy | *EFT Holdings* |
| Anything else | Where **in substance** the cause of action arose, looking back over the events | *Man Diesel* |

**Example.** A Singapore company relies on a false statement emailed from Malaysia and pays money in Singapore. The statement was received and acted on in Singapore, so Singapore is the lex loci delicti.

### 4.3 The flexible exception: dropping a law that is mere chance (3-11)

Sometimes double actionability gives a silly result. The **flexible exception** lets the court disapply the lex fori, the lex loci delicti, or both, and apply a more connected law.

- **The condition:** the disapplied law must be **purely fortuitous** (there by chance).
- It is rare and strictly applied.

**Example (SampleQs p102 Q3, answer D).** Every connecting fact is in X. The collusion is a civil wrong under X law, but Singapore law gives no liability. Singapore is involved only because the case was filed here. Singapore law is purely fortuitous, so the court can drop it and apply **X law alone**. The claim succeeds.

- **Trap:** "X law applies as the lex fori" is wrong. The lex fori is always Singapore law.

### 4.4 Limits on the foreign law: procedure, limitation, mandatory rules, public policy (3-12 to 3-15)

Even when foreign law governs, four things can keep Singapore law in play.

1. **Procedure is for Singapore (3-12).** Evidence (admissibility, weight, presumptions) and the availability of some remedies follow Singapore law (*Goh Suan Hee*).
2. **Limitation follows the governing law (3-13).** Limitation is an **exception** to the procedure rule. Under the Foreign Limitation Periods Act (ss 3–4), if foreign law governs the claim, **its** limitation period applies.
   - **Example (official sample):** a 2-year foreign period bars a contract claim brought in Singapore after 3 years, even though Singapore's own period is 6 years.
3. **Forum mandatory rules (3-14).** Choice-of-law rules are common law, so a Singapore statute can override them. It does so expressly (rare) or impliedly, where the statute is regulatory or protective (*JIO Minerals*). The test is admittedly unclear.
4. **Public policy (3-15).** A specific foreign rule is set aside only if applying it offends Singapore's **fundamental** public policy (*Burswood*). Example: race discrimination (*Oppenheimer*). The rest of the foreign law still applies.

### 4.5 Jurisdiction by presence: serving in Singapore (3-16, 3-17)

The simplest way to get jurisdiction: **serve the defendant in Singapore** (SCJA s 16(1)(a)(i)).

- **Individuals:** present even if only **fleetingly** (*Burgundy*). A defendant changing planes at Changi can be served.
- **Companies:** present if Singapore-incorporated, or if foreign with a place of business or carrying on business here (Companies Act ss 368, 376, 387). That means an agent doing the company's business from a fixed place for a sufficient time (*Adams v Cape*).

- **Trap (SampleQs p103 Q5, answer B):** what matters is presence **at the time of service**, not when the cause of action arose. Approval to serve out under O 8 r 1(1) is the other route.

### 4.6 *Spiliada*: when Singapore steps aside (3-18, 3-19)

When the defendant was served **in** Singapore, it can still ask for a stay. *Spiliada* has two stages.

**Stage 1: the defendant shows another forum is more appropriate** (Singapore is not the natural forum). Weigh, not mechanically (*Lakshmi*):

- where the parties are connected;
- where the witnesses and evidence are;
- the governing law;
- other proceedings already running.

**Stage 2: the claimant shows a real risk of injustice abroad.** Even if another forum is better, Singapore keeps the case if there is a **real and material risk of injustice** there. Examples: a very short limitation period, severe delay, blatantly unfair evidence rules, threats to safety, a breakdown of law and order.

| | Who carries the burden? |
|---|---|
| Service **in** Singapore, stage 1 | **Defendant** |
| Service **in** Singapore, stage 2 | **Claimant** |
| Service **out** of Singapore (4.7) | **Claimant** throughout |

### 4.7 Serving out of Singapore: the O 8 r 1 test (3-20 to 3-24)

If the defendant is abroad, the claimant needs the court's **approval** (ROC 2021 O 8 r 1(1)). It must show three things (PD 63(2)):

1. a **good arguable case** of a sufficient **nexus** with Singapore;
2. that Singapore is the **forum conveniens** (the natural forum), with the burden on the claimant;
3. a **serious question** on the merits.

**Common nexus heads (PD 63(3)):**

| Head | Nexus |
|---|---|
| (d) contract | Made in Singapore (or an essential step taken here), through an agent here, governed by Singapore law, or with a Singapore jurisdiction clause |
| (e) breach | Breach committed in Singapore, or abroad making performance here (the only place of performance) impossible |
| (f)(i) tort | An act or omission in Singapore is an element of the tort |
| (f)(ii) damage | Damage suffered in Singapore |
| (p) tort | Singapore is the lex loci delicti |

- **Trap:** a company suffers damage at its **place of incorporation**, not where its bank account is (*MAN Diesel*).
- More than one country may have a nexus.

### 4.8 Jurisdiction clauses: four kinds, two tests (3-25 to 3-29)

Ask two questions: does the clause name **Singapore or a foreign court**, and is it **exclusive or non-exclusive**?

| Clause | What Singapore does | Test |
|---|---|---|
| **Exclusive Singapore** | Won't stay | Unless **strong cause** (*Vinmar*) |
| **Exclusive foreign** | **Will** stay | Unless strong cause not to |
| **Non-exclusive Singapore** | Won't stay | Unless strong cause (*Shanghai Turbo*) |
| **Non-exclusive foreign** | The clause is only one factor | Ordinary **natural forum** test (*Shanghai Turbo*) |

**Strong cause** is stricter than natural forum. Only factors that were **unforeseeable** when the parties contracted carry real weight.

- **Example (SampleQs p104 Q6, answer C):** X governing law, **exclusive** clause for Y's courts, claim filed in Singapore. Singapore will generally stay to give effect to the clause. Governing law and where the parties are incorporated go to natural forum, which isn't the test here.
- **A clause providing for service out** in a particular way means no court approval is needed (O 8 r 1(3)).

### 4.9 Submission by conduct: steps that count (3-31, 3-32, 3-33)

A defendant who **submits** gives the court jurisdiction (SCJA s 16(1)(b)), even if service was defective. Submission needs a **clear and unequivocal step inconsistent with objecting** to jurisdiction (*Reputation Administration*).

| Submits | Does not submit |
|---|---|
| Filing a defence on the merits | Filing a notice to contest (O 6 r 6(4)) |
| Contesting summary judgment on the merits | Challenging whether jurisdiction exists |
| Seeking a status-quo interim injunction (*Shanghai Turbo*) | Arguing Singapore isn't the natural forum (O 6 r 7(6)) |

### 4.10 Anti-suit injunctions: stopping the other side suing abroad (3-34 to 3-37)

An **anti-suit injunction (ASI)** orders a party not to pursue proceedings abroad. First requirement: the Singapore court must have **jurisdiction over the respondent**.

| Situation | Will Singapore grant an ASI? |
|---|---|
| **Foreign suit breaches a Singapore jurisdiction clause** | **Readily** (*Sun Travels*), unless strong cause, or unreasonable delay while the foreign case moved on |
| **The parties chose a foreign court** | Generally **no**, even to stop a suit in a third country. Singapore isn't an "international busybody" (*Akai*) |
| **No clause** | Reluctantly. Singapore must be the natural forum **and** the foreign suit must be **vexatious or oppressive** (*Kirkham v Trane*; *Lakshmi*) |

- **Example (SampleQs p104 Q8, answer B):** exclusive Singapore clause, Y governing law, the defendant sues in Y. The claimant can get an ASI **because of the clause**. The governing law doesn't decide the forum.
- **Delay** is excused only if it was spent contesting the foreign court's jurisdiction.

### 4.11 Recognising a foreign judgment: jurisdiction plus finality (3-38, 3-39, 3-40)

A foreign judgment is recognised at common law if **both** hold (*Giant Light*):

**1. The foreign court had jurisdiction over the debtor**, on one of **four bases only**. The debtor:

- was the claimant there;
- was present there;
- submitted by conduct; or
- agreed a clause choosing that court.

A mere connection, such as the governing law, is **not** enough. Service isn't required (*Pemberton v Hughes*).

**2. The judgment is final and conclusive on the merits.** The court that gave it can't vary, reopen or set it aside (*Bunga Melati 5*).

- A first-instance judgment is final **even if it can be appealed**.
- Interim status-quo orders and findings of a "good arguable case" are not final.
- An interlocutory order is final only on the issues it had to finally decide (*Lakshmi*).

- **Example (SampleQs p105 Q9, answer C):** the defendant fails to strike out the claim in X. Refusing a strike-out doesn't finally decide the merits, so it can't be recognised.

### 4.12 Defences, enforcement and estoppel (3-41 to 3-46)

**Defences to recognition:**

| Defence | Meaning |
|---|---|
| **Natural justice** (*Paulus Tannos*) | No notice, or no meaningful chance to be heard |
| **Intrinsic fraud** (*Les Placements*) | Fraud **inside** the trial (forged evidence, lies). A defence **only** on evidence the foreign court didn't consider |
| **Extrinsic fraud** | Fraud **outside** the trial (bribed witnesses, tricking the debtor into settling). A defence **even if** the foreign court considered the evidence |
| **Public policy** (*Burswood*) | Fundamental policy, including a manifest error of Singapore law (*Merck*) or a judgment got in breach of a Singapore ASI (*WSG Nimbus*) |

- **Example (SampleQs p106 Q10, answer A):** summary judgment entered in X without notice. Not recognised, because of the breach of natural justice. It isn't fraud, and summary judgments aren't banned as such.

**Enforcement.** A recognised **money** judgment for a **definite sum** is enforced by suing on it as a debt, usually by summary judgment. Injunctions, specific performance, liability findings and proprietary relief can't be enforced this way (*Desert Palace*).

**Estoppel.** A recognised judgment, even a non-money one, can still stop the loser re-arguing:

- **issue estoppel:** same parties, same issue finally decided (*Merck*);
- **Henderson estoppel:** an issue that should have been raised (*Merck*), or a party who should have been joined (*Humpuss*), unless there is fresh evidence or a good reason.

**If you only remember three things:**

- **Contract: express → implied → objective choice; at stage 3, place of performance weighs most (*First Laser*). Tort: double actionability, with a rare flexible exception for a purely fortuitous law.**
- **Service in: the defendant shows a clearly more appropriate forum (*Spiliada*). Service out: the claimant shows nexus, natural forum and a serious question (O 8 r 1). Exclusive clauses need strong cause to depart from.**
- **Recognition needs jurisdiction on one of four bases plus a final judgment on the merits. Intrinsic fraud only on new evidence; extrinsic fraud always.**
