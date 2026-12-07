# Slay the Spire 2 Card Codex

A Python CLI application that connects to the Spire Codex API to inspect card details, find cards sharing keywords, and discover synergy cards based on shared powers, tags, and mechanics.

## How to Run
1. Install dependencies: pip install requests
2. Run the application: python main.py

## Issues

Issue 1: API Endpoint 404 Error
 Problem: Querying /api/cards/strike returned a 404 Not Found error.
 Solution: Inspected /api/cards and found card IDs are uppercase (e.g., ABRASIVE) and character-specific. Switched to fetching the full card list once at startup for fast local searching.

Issue 2: Formatting Markup in Card Descriptions
 Problem: Card descriptions from the API contained raw bracketed tags such as [gold]Dexterity[/gold` and newline characters.
 Solution: Added a regular expression helper (clean_description) using re.sub to strip formatting tags for clean terminal output.

Issue 3: Handling None Values in JSON Fields
 Problem: Cards without keywords or powers returned None instead of an empty list ([]), which caused errors when iterating or intersecting sets.
 Solution: Used fallback defaults (card.get("keywords") or []) when parsing fields.

Issue 4: Git Push Rejected (Remote Ahead)
 Problem: git push was rejected because the initial README.md commit on GitHub was not merged locally yet.
 Solution: Pulled remote changes (git pull origin main --no-rebase) and completed the merge commit before pushing.