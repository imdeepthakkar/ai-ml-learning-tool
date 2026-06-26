# SPEC: AI/ML Learning Terminal Tool

## 1. Project Specifications
- **App Name:** AI/ML Learning Terminal
- **Runtime:** Python 3.8+
- **Styling:** Monospace, terminal-native styled color outputs using `colorama`
- **Integrations:** GitHub CLI (`gh`), Git (for repository cloning), system browser (`webbrowser`)

---

## 2. UI Layout Specifications

### State A: Repository Table (Main Screen)
- Replicates the exact style of [1782148514734.jpg](file:///C:/Users/deept/Downloads/1782148514734.jpg).
- Centered header using double-line formatting:
  ```
  ======================================================================
                       TOP AI/ML LEARNING REPOSITORIES
  ======================================================================
  ```
- 3-column table alignment:
  - `#`: Right-aligned (widths: 4 chars)
  - `Repository`: Left-aligned (width: 56 chars)
  - `Stars`: Right-aligned (width: 12 chars, formatted with commas, e.g. `84,300`)
- Footer prompt:
  - `Enter repository number [1-16] (or 's' to search, 'q' to quit): `

### State B: Detailed Repository Panel
When a repository is selected, the terminal clears and shows a formatted details card:
```
======================================================================
 REPOSITORY: microsoft/ML-For-Beginners
======================================================================
Description:
A 12-week, 26-lesson curriculum about Machine Learning from Microsoft.

Tech Stack: Python, Scikit-Learn, Jupyter Notebooks

Learning Syllabus:
 - Lesson 1-5: Introduction to ML & Data Preprocessing
 - Lesson 6-10: Regression (Linear, Logistic, Polynomial)
 ...

Hands-on Project:
Build a pumpkin price predictor and a recipe cuisine classifier.

Live GitHub Stats (Updated: Just Now):
  - Stars: 84,352
  - Forks: 12,410
  - Open Issues: 42
  - Last Pushed: 2026-06-25T18:32:00Z

----------------------------------------------------------------------
[1] Open in Web Browser
[2] Clone Repository Locally
[3] Refresh Live Stats
[4] Back to Main List
================================================================------
Select option [1-4]: 
```

---

## 3. Interactive State Machine

```mermaid
stateDiagram-v2
    [*] --> MainList
    MainList --> DetailView : Select Number [1-16]
    MainList --> SearchPrompt : Input 's'
    SearchPrompt --> MainList : Enter Search Query
    MainList --> [*] : Input 'q'
    
    DetailView --> BrowserOpen : Input '1'
    DetailView --> GitClone : Input '2'
    DetailView --> DetailView : Input '3' (Refresh API)
    DetailView --> MainList : Input '4' (Back)
```

---

## 4. Operational Requirements
- **Process Security:** Clone directories must be checked to ensure they are written inside the user's workspace path. Path validation prevents command redirection.
- **TUI Clearing:** Platform-specific clear screen (`cls` on Windows, `clear` on Unix).
- **Graceful Failure:** Connection timeouts set to 5 seconds. If request fails, display a warning banner in red and fall back to the offline catalog values.
