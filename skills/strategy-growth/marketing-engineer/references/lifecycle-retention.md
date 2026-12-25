# Keeping customers: onboarding, activation, retention, referrals

Read this for anything after the signup: onboarding flows, activation, churn, lifecycle email, reviews and referrals.

## Why this is marketing's job

Most marketing teams stop at the signup. That is a mistake, because a customer who leaves in the first 60 days cost money to acquire and returned none of it. Fixing the first week is often the cheapest growth available: it raises the payback of every channel at once without buying a single extra click. Brian Balfour's "retention is the king of growth" argument makes the same point. Acquisition poured into a product people leave is a leak with a bigger tap.

## 1. Define activation

**Activation** is the first moment a new customer gets what they came for. Name it as one observable event (first report generated, first payment received, first message answered). Every later stage reads from it. Ramli John and Wes Bush's product-led onboarding work makes the same point: set the success criteria first, then shorten the time it takes to reach value.

If the user cannot name the event, propose two candidates and say how to check which one correlates with customers who stay.

## 2. Map the path and find the gap

Draw the path a new customer walks, for example:

```
signs up -> completes setup -> FIRST VALUE -> comes back regularly -> tells someone
```

Under each arrow, write where people get stuck and what is sent when they do. To find the stuck points, read every support ticket from customers in their first 14 days. The same two or three problems will come up. Fix the most common one before making another ad.

Use Hormozi's value equation here too: the fastest retention wins usually come from cutting the time delay and effort between signup and first value (do the setup for them, import their data, remove steps).

## 3. Send messages when something happens

Calendar drips ("day 3, day 7") ignore what the customer did. Behaviour-triggered messages respond to it. Every trigger needs a stop condition, or people who already did the thing keep being nagged.

| When they | Send | Stop when |
|---|---|---|
| Sign up but have not set up within a day | One step, with a short video | They complete setup |
| Get their first result | What happened, and what to do next | They have seen it |
| Go quiet for about ten days | A real question from a real person | They reply or return |
| Have a great week | A request for a review or referral | You have asked once |
| Cancel | A question about what they were hoping for | They answer |

Evidence, with its limits: Customer.io's case study of Hey Jude, a subscription assistant service, reports trial-to-paid conversion going from about 6% to about 22% after moving to behaviour-triggered messaging. That is a vendor-reported result from one company. Use it as an illustration of direction, not a benchmark to promise.

## 4. Show them it is working

People cancel things they forget about. Send a regular summary built from their real numbers: what the product did for them this week, in the terms of the original promise. It retains customers, and they show it to others, which is free distribution. An agent can write it, but only from actual data. If the numbers are not available, the summary is not sent.

## 5. Ask at the right moment

Referrals and reviews come from good weeks. Ask straight after one, once, and make it easy: a link, a sentence they can forward, the partner's or friend's benefit stated plainly. For products with in-app loops (streaks, community, shared artifacts) hand the loop design to `engagement-loop-architect`.

## 6. Send what is learned upstream

This closes the system. What happens after the sale changes what gets said before it.

- Store cancel reasons and early-churn flags next to the idea ID that brought the customer in.
- If customers from one idea keep leaving, the promise was wrong. Retire or rewrite the angle, and record it in `failed.md`.
- Feed first-14-day tickets into `customers.md` as quotes. They are the most honest research available.
- Run the Sean Ellis question on active users ("how would you feel if you could no longer use this?"). The customers who answer "very disappointed" describe the real value better than any workshop. Their words go back into positioning.

## Deliverable for a retention request

1. The activation event, stated as one observable action.
2. The path, with where people stall and the evidence.
3. The trigger table for this product, each row with its stop condition.
4. The "it is working" summary: what it contains and where the numbers come from.
5. What flows back to research and to the idea ledger.
6. The one fix to make first, and the number that will show it worked.
