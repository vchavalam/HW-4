# HW4: Co-Actor Network Scraper

**Name:** Visruth Chavalam
**Course:** DS3500

---

## 1. Project Description

<!-- 
Briefly describe your project:
- Which two actors did you choose?
- Which three websites did you scrape?
- How many rows of data did you end up with? How much data were you able to scrape from each of the three websites?
-->

This project scrapes actor/co-actor relationship data for **Tom Hanks** and **Meryl Streep** from three websites: Wikipedia, IMDb, and Letterboxd. Each row in the dataset represents a co-actor appearance: a film that one of the seed actors appeared in, and a co-star found in that film's cast. The combined dataset is stored in `data/dataset.jsonl`.


## 2. Robots.txt Analysis

<!-- 
For each of your three sites, write 2-3 sentences covering:
- What does the site's robots.txt allow or disallow for scrapers?
- Was your scrape within those bounds? Why or why not?
-->

Wikipedia
Wikipedia's `robots.txt` allows most crawling by general bots, though it disallows some paths like `/w/` (the API/backend). My scraper only accessed public `/wiki/` article pages, which are permitted. I set a 2-second download delay to avoid overloading their servers.

IMDb
IMDb's `robots.txt` disallows nearly all automated access — it explicitly blocks crawlers from most paths including actor and title pages. Because `ROBOTSTXT_OBEY = True`, Scrapy skipped these pages entirely, resulting in an empty dataset for this source. This is expected and handled gracefully.

Letterboxd
Letterboxd's `robots.txt` disallows access to user-specific pages but generally permits access to public film and actor pages. My scraper stayed within those bounds by only accessing `/actor/` and `/film/` paths, with a 2-second delay between requests.

---

## 4. Scraping Reflection

<!--
For each site, briefly describe:
- How easy or hard was it to scrape?
- Did you succeed, partially succeed, or fail? Why?
-->

Wikipedia — Easy. HTML is clean and consistent. Filmography tables are well-structured and straightforward to parse with CSS selectors. Successfully extracted cast data for both actors.

IMDb — Failed. IMDb enforces strict bot-detection and its pages rely heavily on JavaScript rendering, which Scrapy (a static HTML scraper) cannot handle. The `robots.txt` also disallows scraping. The spider returned empty results, which is handled without crashing.

Letterboxd — Moderate. Public actor and film pages are accessible and reasonably structured. Pagination needed to be handled to get the full filmography. Cast data was available in a dedicated tab section.


## 5. AI Usage

<!-- 
If you did NOT use generative AI, write: "I did not use generative AI for this assignment."
If you DID use generative AI, complete all four subsections below.
-->

"I did not use generative AI for this assignment."

### Prompt Log

<!--
Summarize the prompts you used, in order.
You don't need to copy-paste exact prompts -- a sentence or two describing each is fine.
-->

[Your response here]

### What Broke

<!--
What did the AI get wrong? How did you identify it? How did you fix it?
-->

[Your response here]

### Code Ownership

<!--
For each major component of your project, note whether you:
- Wrote it yourself
- Accepted it from AI output with no changes
- Modified AI output

A table works well here. Example:

| Component            | Ownership                        |
|----------------------|----------------------------------|
| Scrapy logic         | Modified from AI output          |
| Website parse logic  | AI for all three sites           |
| Pipeline / output    | Accepted from AI                 |
| settings.py config   | Wrote myself                     |
-->

| Component | Ownership |
|---|---|
| | |

### Reflection

<!--
In 3-5 sentences: What would you have done differently if you couldn't use AI?
Do you feel like using AI cost you in terms of understanding?
-->

[Your response here]