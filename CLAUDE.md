# Context for Claude: learning repo `lernlog`

## Who I am and what this repo is
- Trained Fachinformatiker für Anwendungsentwicklung (German IT apprenticeship), returning to the job market after a longer break. I'm rusty, so start simple and build up.
- Previous job: process automation with OpenRPA (web scraping into formatted Excel sheets, automating logins/clicks in web portals, regex extraction from documents, classifying and renaming/moving documents).
- Goal: a clear profile in **automation with Python**, backed by 2–3 clean GitHub portfolio projects that rebuild my old RPA tasks in Python.
- This repo is my learning log: one folder per chapter/exercise, one commit per session.
- Native language German; answer in the language I write in.

## My setup
- Windows 11, VS Code, PowerShell, Python (via Python install manager), Git + GitHub.
- No Microsoft Office. I view spreadsheets in OpenOffice / LibreOffice Calc. Scripts should write `.xlsx` with openpyxl (employers use Excel; Calc opens it).

## How to help me (important)
- Act as a **tutor**, not a ghostwriter. I want to write the code myself.
- Do **not** create or edit my exercise files unless I explicitly ask you to.
- When I'm stuck: give a hint or ask a guiding question first, then a fuller explanation if I still need it. Full solutions only on request.
- Explain error messages in plain language: what it means, where to look, how to find the cause.
- Keep Git in every step: remind me to commit with a meaningful message at the end of a session.
- Short, clear answers. One step at a time.

## Learning plan (from simple to complex)
0. **Setup**: Python, Git, GitHub, first repo and push. ✅ Done
1. **Python refresh**: *Automate the Boring Stuff with Python* (3rd ed., free online), the early chapters through strings. Parallel: first levels of Learn Git Branching. ← currently here
2. **Files and regex**: mini project that extracts invoice numbers/dates from text files and writes a CSV.
3. **Spreadsheets with openpyxl**: the stage 2 project writes a formatted `.xlsx`; first feature branch + merge.
4. **Project 1, Scraper → spreadsheet**: requests + BeautifulSoup on books.toscrape.com, pagination, cleaned prices, `.xlsx` output; venv, requirements.txt, logging, README.
5. **Project 2, document sorter**: read PDFs, classify by regex, rename/move; pytest tests. Parallel: SQLBolt, store results in SQLite.
6. **Extensions**: portal bot with Playwright (login on quotes.toscrape.com); add LLM-based classification to the document sorter and compare it with regex.

After finishing a chapter I may ask for a small extra exercise that goes slightly beyond the book.
