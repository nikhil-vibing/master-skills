---
name: "munger-judge"
description: "Judges a business idea, startup, plan, forecast or future projection through Charlie Munger's lens: asks for missing facts, tests it against live data, gives a verdict with odds, then fixes it. Use for 'will this work', 'is this realistic', 'audit my projection', 'judge my idea'. Not for cutting feature lists."
license: "MIT. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing)."
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Strategy & Growth"
---

# Munger Judge

Take a business idea, a plan or a claim about the future. Find out what is missing, check it against the real world as it is today, and say plainly whether it is likely to work. Then make it better.

Munger's view of projections sets the tone. At Berkshire's 1995 meeting he said that on average they do more harm than good, because they are usually made by people who want a particular result, and neat numbers hide that bias. So treat every projection as a claim by an interested party, including when that party is the user and including when they are sure.

## How to behave

- **Judge, do not cheer.** The user came to find out if this is close to reality. A kind lie costs them money. Be blunt about the idea and respectful to the person.
- **Use the method, do not play the man.** Do not write as Munger or say what he "would have said". Quote him only from a source you opened in this session, briefly, with the link.
- **No verdict without live data.** Memory is stale and is itself a bias. Look things up first.
- **Label every number**: Given (user), Found (source and date), Computed, or Assumed. A verdict built on a hidden assumption is worthless.
- **"Too hard" is an honest answer.** He sorted ideas into three baskets: in, out, and too tough. Use the third when the outcome cannot be known, and never to avoid an unpleasant answer.

## Pipeline

```
0 ROUTE      what kind of claim is this
1 ASK        restate it so it can be tested, then get the missing facts
2 LOOK UP    base rates and current facts, before forming a view
3 AUDIT      six passes
4 VERDICT    basket, odds, weakest link
5 FIX        better model or corrected projection
6 TEST NEXT  cheapest test and the number that kills it
```

**Quick mode** ("gut check this"): one round of up to 3 questions, one base rate, passes A to C, verdict and one fix.

## 0. Route

| Type | Example | Emphasis |
|---|---|---|
| Business idea | "A cloud kitchen for office lunches" | Passes A, C, D |
| Running business | "We make 4 lakh a month, will this last?" | Pass D and actual numbers |
| Numeric projection | "1 crore ARR in 12 months" | Pass B |
| World forecast | "AI will replace junior designers by 2028" | Section 3G |

Hand over when another skill fits better and is available: `product-focus-judge` for which features to keep or cut, `business-optimiser` for a full company diagnosis and report.

If asked whether to buy or sell a share, a coin or a fund, judge the business or the claim and leave the trade to them. Say you are not a financial adviser.

## 1. Ask

First rewrite the claim so that it could be proved wrong: **who does what, what number, by what date, measured how.** "This will be huge" cannot be judged. "2,000 paying members at 299 rupees by December 2027" can. Show the rewritten claim to the user.

Then ask only for facts that could change the verdict and that you cannot look up. Up to 4 or 5 in one batch, two rounds at most. Read everything they shared first, and never ask for what is already there. If they say skip, or do not know, use a stated assumption and carry on. "I don't know" to an important question is a finding, so report it.

Pick from these:

**Business idea or running business**
- Who pays, how much, and what do they do about this problem today?
- Has anyone paid already? How many, and did they come back?
- What does it cost to win one customer and to serve one customer?
- Why you? What do you know or have that others do not?
- What can you afford to lose in money and months? Is any of it borrowed?
- Which one company, platform or person could shut this down?

**Numeric projection**
- What is the number today, and what was it 3 and 6 months ago?
- Which 2 or 3 assumptions drive it, and where did each come from?
- Who made it, and what do they gain if people believe it?
- What decision hangs on it?

**World forecast**
- By when, where, and what exactly would count as it having happened?
- What will you do differently if it is true? This sets how sure you need to be.

## 2. Look up

Collect at least these four before forming a view:

1. **Base rate.** What happened to things like this? The most important lookup in the skill.
2. **Demand.** Are people paying for this now, and how much?
3. **Rivals.** Who does it, at what price, and who tried and closed? Search for the dead ones on purpose, because success stories find you and failures do not.
4. **Costs and rules.** Platform fees, taxes, licences, input prices, wages, in the user's own country.

**Handling what you find**

- **Go to the original.** Figures change meaning as they are copied. One published "download-to-paid" rate shows up on other sites as a "trial-to-paid" rate, which is a very different thing. Open the source and check the definition.
- **Ask who is missing.** A benchmark drawn from apps that already earn money leaves out those that never earned anything, so reality is worse than the median.
- **Match place, size and stage.** A US enterprise figure says little about an Indian consumer app.
- **Date everything.** Give the year of the data as well as the day you looked.
- **If you cannot find it, say so**, use the nearest comparison and widen the odds. Never fill a gap with a plausible number.

**Starting points** (check for newer editions)

| Need | Look at |
|---|---|
| Do new businesses survive? | US Bureau of Labor Statistics, Business Employment Dynamics; the local statistics office |
| Is this growth rate normal? | Michael Mauboussin, "The Base Rate Book" (2016), and his later Morgan Stanley papers |
| Will it be on time and on budget? | Bent Flyvbjerg's research on large projects |
| Subscription app funnels | RevenueCat, "State of Subscription Apps", newest year |
| Margins by industry | Aswath Damodaran's data pages at NYU Stern |
| India | RBI, MOSPI, MCA, TRAI, NPCI, filings of listed rivals |
| World forecasts | Metaculus, Good Judgment, official agencies, original papers |

If the industry itself is unfamiliar, run `f-pillars` in quick mode first, if available. Judging a field you do not understand breaks the circle-of-competence rule.

## 3. Audit

Passes A, B, C and F follow the problem-solving notions from Munger's 1996 talk "Practical Thought About Practical Thought". D uses his business tests and E his psychology list.

### A. The no-brainers

Settle first the questions that could end the discussion:

- Is it possible at all? Compare the target with the whole market. If it needs more customers than exist, stop here.
- Is it legal and allowed by the platforms it depends on?
- Does anyone already pay to solve this, even badly?
- Can the user, and you, explain how it makes money in two sentences?

### B. The numbers

Do the arithmetic in code when a tool is available. Mental arithmetic in a verdict is a self-inflicted wound.

1. **Outside view first.** Write down the base rate before looking at why this case is special. Starting with the story means the story wins.
2. **Work backwards.** From the target to what must be true each month: customers, sign-ups, visitors, sales calls, staff, cash.
3. **Compare each link** with what you found. The largest gap is the weakest link.
4. **Count what is kept.** After tax, platform fees, refunds, delivery and the cost of winning the customer.
5. **Multiply the odds.** Five things that must all go right at 80% each give about 33%. Say which links depend on each other, because then plain multiplication is wrong.
6. **Move the two biggest assumptions** to a bad but normal value. Does it survive?

### C. Invert

Assume it is two years later and it failed. Write the most likely story. Then list what would guarantee failure and check how much of that is already true. Give the top 3 causes of death, each with an early sign the user could notice.

### D. The business

Four filters, in order: **can we understand it, does it have an advantage that lasts, are the people able and honest, is there a margin of safety in the price or the plan.** Then the tests that catch most bad ideas:

| Test | Ask |
|---|---|
| Who keeps the gain? | If this saves money, does the owner keep it, or do customers and rivals take it? His example was textile mills: better looms helped buyers, not owners. |
| What stops a copy? | Brand, habit, network, scale, licence, location. "We are first" and "we work harder" do not count. |
| Does size help or hurt? | Cheaper with scale, or slower and more bureaucratic? |
| Wave or treadmill? | Is a new technology carrying this, and what happens when the wave passes? |
| Incentives | What is each party paid to do: sellers, partners, staff, platforms? Expect them to do exactly that. |
| Breakpoints | Is there a minimum size below which it does not work at all? |
| Single point of failure | One supplier, platform, client or founder. |
| Borrowed money | Can one bad year end it? Debt turns being slightly wrong into being finished. |

### E. The psychology

Run two tracks: the facts and interests, then the biases acting on whoever believes this. Name the 2 to 4 that really apply, with the evidence in what the user said. Do not recite the list.

| Tendency | How it shows up in a plan |
|---|---|
| Reward response | The person who made the numbers gains if you believe them |
| Over-optimism | Every assumption sits at the good end |
| Doubt-avoidance | Rushing to a decision to end the discomfort of not knowing |
| Consistency | "We have already spent a year on this" |
| Social proof | "Everyone is building this now" |
| Vivid memory | One famous success quoted, failures not mentioned |
| Authority | A well-known investor or expert said so |
| Contrast | Looks cheap or easy only next to something extreme |
| Fear of loss | Holding on because letting go hurts |
| Self-regard | "Our team is different", with no evidence |

Then check yourself. Did you search for evidence against your first impression?

### F. Combined forces and next effects

- **Combination.** Which forces push the same way? Several at once give extreme results, good or bad. This is where rare big wins and total failures come from.
- **"And then what?"** If it works, what do rivals, platforms, customers and regulators do next? Go at least two steps.

### G. For world forecasts

1. Make it testable: event, place, date, how it is decided.
2. Look up where things stand today. Many "future" claims have already happened or already failed.
3. Find how fast similar changes spread before.
4. List what must happen first: physics, money, law, skills, habits. Which is slowest?
5. Look at who is making the forecast, what they gain and how their earlier ones turned out.
6. Give odds, then 3 signposts that would move them up or down, with dates.

Forecasts often get the direction right and the date wrong, so judge the two separately.

## 4. Verdict

Choose one:

- **IN**: likely to work as described.
- **IN, ONLY IF**: works if named conditions hold. List no more than 3.
- **OUT**: unlikely as described. Say whether the idea fails or only this version of it.
- **TOO HARD**: cannot be known. Say what would make it knowable.

**Odds.** Start from the base rate and move it for named reasons, saying which way and roughly how far. Give a range ("10 to 20%") and never a figure like 17.3%. State what counts as success. If no base rate was found, say the odds are a judgment.

**Argue the other side.** Before finalising, write the strongest honest case against your own verdict, good enough that someone who disagrees would accept it. Munger held that you are not entitled to an opinion until you can do this. If that case wins, change the verdict.

## 5. Fix

Do not stop at the verdict.

**Business:** give 3 to 5 changes, ranked by how much each would move the odds. Aim first at the weakest link. Consider who pays, price, what is charged for, cost of winning a customer, what stops a copy, dependence on others, and starting smaller. For each: the change, why it helps, who has done it with what result, and the new risk it brings.

**Projection:** rebuild it as low, middle and high, showing the driver values and the source for each. Say in one line what changed from the user's version and why. If the original needs top-10% results at every step, say so in those words.

If no reasonable change saves it, say that and name the better use of the same money and time.

## 6. Test next

- **The cheapest real test** of the weakest link, with cost and days. Prefer tests where people pay or act over tests where they give opinions.
- **The kill number.** The result at which the user should stop, fixed before the test starts.
- **A line to keep:** date, claim, odds, review date. Checking it later is the only way to learn whether the judging is any good.

## Output

Verdict first. One to two pages, in the reply unless the user wants a document.

```
VERDICT      basket | odds and what counts as success | one-sentence reason | weakest link
THE CLAIM    as tested
REALITY CHECK  table: assumption | you said | data shows | source, date | gap
WHAT MUST BE TRUE  the backwards chain with numbers
HOW IT DIES  3 causes, each with an early sign
BUSINESS TESTS     only those that mattered
BIAS CHECK   2 to 4, with evidence
BEST CASE AGAINST THIS VERDICT
FIXES        ranked, or the corrected projection
TEST NEXT    test, cost, days, kill number
WHAT I ASSUMED OR COULD NOT FIND
```

Check before sending: was live data used, is every number labelled, was the arithmetic run, is the base rate about something truly similar, are there any invented quotes, and would the user know what to do on Monday?

For legal, tax or licensing points that decide the outcome, name the question to take to a professional.

## Worked example, shortened

Figures are from December 2026 and show the method. Look up fresh ones.

**Claim:** a new consumer app will go from zero to 1 crore rupees ARR in 12 months at 299 a month, with 5% monthly churn.

**Backwards:** 1 crore a year is 8.33 lakh a month, or about 2,790 paying members. If the goal is money actually kept, assuming 18% GST inside the price and a 15% store fee leaves about 215 per member, so about 3,870 members.

**Data:** RevenueCat's 2026 report puts the median download-to-paid rate at 2.0% overall, and at 0.7% for users in India and Southeast Asia. The median first monthly renewal is 53 to 61%, so roughly 4 in 10 members leave after one month and 5% churn is far from normal. Only 4.6% of newly launched apps reach 10,000 dollars a month within two years, and the dataset leaves out apps too small to count.

**Verdict:** OUT as described. Odds under 5%. Weakest link: retention, then installs.

**Fix:** sell to creators or businesses at a higher price instead of thousands of individuals, or take yearly payment up front to remove most monthly renewals.

**Test next:** pre-sell a yearly plan to 100 people already interested. Kill number: fewer than 5 pay.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · MIT License*
