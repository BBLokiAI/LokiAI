# Worldbuilding & Writer Assistant Chatbot

This repository contains a lightweight, rule-based chatbot tailored for worldbuilding sessions and writing assistance. It runs locally with no external APIs and emphasizes creative prompts, sensory hooks, and actionable writing advice.

## Features
- **Worldbuilding mode** with location hooks, cultural details, conflicts, and sensory prompts.
- **Writer assistance mode** that rewrites snippets, proposes edits, and suggests next lines.
- Conversation-aware context that echoes recent user inputs to keep ideas consistent.
- CLI loop for interactive brainstorming.

## Quick start
1. Ensure Python 3.11+ is available.
2. Install the package locally:
   ```bash
   pip install -e .
   ```
3. Run the interactive chatbot:
   ```bash
   worldbuilding-bot
   ```
4. Type your prompt (e.g., "Help me design a city on floating islands" or "Rewrite this paragraph with a gentler tone"). Press `Ctrl+C` to exit.

## How it works
The chatbot uses curated prompt templates and weighted selections (no machine learning or external calls). It keeps a short history of the conversation to mirror names, places, or themes you mention. Randomness is seeded per session for reproducible runs when needed.

## Tests
Run the test suite with:
```bash
python -m pytest
```
