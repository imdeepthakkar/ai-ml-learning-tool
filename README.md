# AI/ML Learning Terminal Tool

An interactive, offline-first command-line application (CLI) to browse, search, inspect, and clone the **Top 16 AI/ML Learning Repositories**.

The visual interface is styled to replicate the terminal look from [1782148514734.jpg](file:///C:/Users/deept/Downloads/1782148514734.jpg).

---

## ✨ Features

- **Interactive TUI:** Scroll through the catalog of the top 16 repositories.
- **Detailed Syllabus:** View target tech stacks, detailed learning syllabus, and hands-on projects for each repo.
- **Live Sync:** Fetches real-time GitHub stats (Stars, Forks, Open Issues, Push times) utilizing your system's `gh` CLI credentials (avoiding rate limits).
- **Offline Caching:** Saves fetched stats locally in a JSON cache (`.repo_cache.json`) valid for 1 hour.
- **Integrated Actions:** Launch repositories directly in your web browser or clone them locally into your workspace with shell-injection protections.
- **Search Capability:** Perform full-text search queries across the repositories' paths, descriptions, and technology keywords.

---

## 🚀 Quick Start

### 1. Install Dependencies
Make sure you have Python 3.8+ installed. Run:
```bash
pip install -r requirements.txt
```

### 2. Run the Tool
Start the terminal interface:
```bash
python learning_tool.py
```

---

## 🎮 Operations Guide

### Main Screen Interactions
* **`[1-16]`**: Enter a repository's index number to view its detailed page.
* **`s` / `search`**: Prompts for a keyword (e.g., `rag`, `pytorch`, `agents`) and filters matching repositories.
* **`q` / `quit`**: Safely exits the application.

### Repository Details Interactions
* **`1`**: Opens the repository URL in your default desktop browser.
* **`2`**: Clones the repository locally (prompts for confirmation and places it inside the target project workspace).
* **`3`**: Bypasses the local cache and pulls fresh, live stats from the GitHub API.
* **`4`**: Returns to the main repository index list.
