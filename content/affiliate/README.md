# Affiliate content library

Two tables (CSV) of everything promoted for Cik Alya, kept for reuse. GitHub shows
them as searchable tables; fetch the raw file to use the data in code.

| File | One row per | Key columns |
|---|---|---|
| `products.csv` | product | `product_id`, `name`, `category`, `tiktok_link`, `shopee_link`, `verified_facts`, `avoid_claims`, `reply_text`, `honest_caveat`, `first_used`, `last_used`, `times_used` |
| `threads.csv` | posted thread | `thread_id`, `series`, `product_id`, `scheduled_at_myt`, `part_1`–`part_3`, `reply_text`, `zernio_post_id`, `views`, `likes`, `replies`, `reposts` |

`threads.product_id` links to `products.product_id`. List values inside a cell
(facts, claims) are separated by ` | `. The engagement columns are filled in after
the posts go live.

Fetch example:

```bash
curl -sL https://raw.githubusercontent.com/Adib2024/Cik_Alya/main/content/affiliate/products.csv
```

## Format that works

- Thread = pure health tips: common habit, then the surprise ("tapi pakar kata..."),
  named source, practical steps, one natural Islamic touch. No product in the thread.
- Product only in the auto-reply (Zernio `firstComment`), labelled "affiliate".
- Honest caveat (owner agreed 25 Dec 2026): the reply includes the product's `honest_caveat` as one short sentence after the benefits and before "(affiliate ya)". Only factual limits (from verified_facts, label or listing); never invent one. The owner may edit the column.
- **First post = short hook, under 120 characters** (1-2 lines). Data from 324
  Threads posts: first posts under 120 chars got ~2x the median views of 250-450
  char ones. The full explanation goes in the replies (2-3 more parts, each
  under 500 characters, the Threads limit).
- Natural lowercase Malay, "RM" always uppercase, no questions or calls to
  comment/share.

## Reusing a series

Before reposting, re-check: links still work, prices/stock, sold counts quoted in
replies, and any statistics (dengue cases, survey numbers) are still current.
Space repeats out (weeks, not days) and rewrite the hook so it is not a duplicate.

## Daily automation

A scheduled task runs every morning (10:43 MYT):

1. `npm run affiliate-stats` refreshes status, times and engagement in `threads.csv`
   and prints the account's golden hours and any blow-ups.
2. **Blow-up** (>= 2,000 views or >= 5x the affiliate median): a follow-up thread on
   the same product with a different angle is saved as a Zernio draft, and the owner
   gets a notification.
3. **One affiliate thread per day**: if tomorrow has none, a new one is written for the
   least recently used product whose `category` differs from the affiliate posts the
   day before and the day after (owner asked 19 Dec 2026: no same category two days
   running, e.g. no vitamin D after vitamin D) and scheduled. Prefer a category not
   used in the last 3 days when one is available.
4. **Sunday recycle**: the 3 best affiliate threads older than 21 days are rewritten
   with a new hook/angle and become the next days' affiliate posts, ordered so no two
   neighbouring days share a category (skip a thread whose category would clash).
5. **Golden hours**: new posts rotate 17:00 / 18:00 / 19:00. Once each slot has 3+
   affiliate posts, the best slot becomes the default (1 in 4 posts keeps testing).

Thread layout in Zernio: `content` = hook, `platformSpecificData.threadItems` =
[hook, ...parts], `firstComment` = reply_text, `topic_tag` = Kesihatan. The `hook`
column in `threads.csv` holds the first post; `part_1`–`part_3` hold the body.
