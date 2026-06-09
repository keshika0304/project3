# PRD — Day 13: Submission & Review System
**Product Requirements Document**
Version: 1.0 | Date: 2026-06-08 | For: Beginners

---

## 1. What is this project?

A simple Python terminal application for managing student report submissions, peer reviews, and improvement goals during Day 13 of the Cybersecurity Training Program.

**No web server. No database. No external libraries.**
Just Python + plain text files.

---

## 2. The Problem It Solves

| Without this system | With this system |
|---|---|
| Reports shared on paper or chat | Structured digital submission |
| No standard review format | Guided peer review with scoring |
| Students forget to set goals | Improvement goals saved permanently |
| Instructor cannot see class progress | Dashboard shows all activity at once |

---

## 3. Who Uses It?

| User | What they do |
|---|---|
| Student | Submit report, receive review, log improvement goals |
| Peer Reviewer | Read a classmate's report, give structured feedback |
| Instructor | View dashboard, run Q&A, summarize patterns |

---

## 4. Project Structure

```
submission-review-system/
│
├── main.py              ← all code lives here (single file)
├── reports.txt          ← stores submitted reports
├── reviews.txt          ← stores peer reviews
└── improvements.txt     ← stores improvement goals
```

---

## 5. Features (What the system must do)

### F1 — Submit Report
- Student enters: name, target scope, tools used, key finding, impact summary
- Entry is saved to reports.txt with a timestamp
- Entry is auto-numbered (Report #1, #2, ...)

### F2 — View All Reports
- Displays every report in a readable format
- Shows report number, timestamp, and all fields

### F3 — Add Peer Review
- Reviewer selects a report number to review
- Reviewer enters: what was done well, what needs improvement, score (1–10)
- Entry is saved to reviews.txt with timestamp

### F4 — View All Reviews
- Displays every review in readable format
- Shows which report each review is for

### F5 — Add Improvement Goal
- Student logs one improvement goal based on mentor feedback
- System shows progress toward the homework target (3–5 goals)
- Entry saved to improvements.txt

### F6 — View Improvement Goals
- Shows all logged goals
- Reminds student of homework target if not yet met

### F7 — Class Dashboard
- Shows totals: reports, reviews, goals
- Shows simple progress bar for homework goals
- Shows OWASP reference link for instructor

### F8 — Exit
- Clean exit from the program

---

## 6. What the system must NOT do

- Must NOT require pip install or any library
- Must NOT use a database
- Must NOT need internet connection
- Must NOT delete any saved data

---

## 7. Common Beginner Report Issues (Teaching Context)

The system is designed to address these common problems:

| Problem | How the system helps |
|---|---|
| Missing scope | Scope is a required field in the submit form |
| Unclear PoC | "Key Finding" field prompts for this |
| No impact discussion | "Impact Summary" is a required field |
| No peer feedback | Peer review feature structures feedback |
| No improvement tracking | Improvement goals feature with homework tracking |

---

## 8. How to Run

```bash
cd submission-review-system
python main.py
```

No setup needed. Works on Windows, Mac, and Linux.

---

## 9. How Data is Stored

Each entry is one line in a plain text file, using pipe `|` as a separator.

**Example line in reports.txt:**
```
[REPORT #1] | 2026-06-08 10:30 | Student: Ravi | Scope: testphp.vulnweb.com | Tools: nmap, subfinder | Finding: MySQL 5.0 exposed on port 3306 | Impact: Database could be accessed without authentication
```

**Example line in reviews.txt:**
```
[REVIEW] | 2026-06-08 11:00 | For Report #1 | Reviewer: Priya | Well done: Clear scope defined | Improve: Add CVE reference for MySQL version | Score: 7/10
```

---

## 10. Upgrade Path (for later)

Once students are comfortable, these can be added:

- Search reports by student name
- Filter reviews by score
- Export summary to a .csv file
- Add color to terminal output using colorama

---

## 11. Reference

- OWASP Vulnerability Disclosure Guidance:
  https://owasp.org/www-community/Vulnerability_Disclosure
- Session: Day 13 — Project 1 Submission & Review
- Homework: Log 3–5 improvement goals after receiving mentor feedback
