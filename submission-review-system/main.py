"""
Day 13 — Submission & Review System
Cybersecurity Training Program
No external libraries required. Pure Python + plain text files.
"""

import os
from datetime import datetime

# ── File paths ──────────────────────────────────────────────────────────────
REPORTS_FILE      = "reports.txt"
REVIEWS_FILE      = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

HOMEWORK_TARGET   = 3   # minimum improvement goals expected
OWASP_LINK        = "https://owasp.org/www-community/Vulnerability_Disclosure"

# ── Helpers ──────────────────────────────────────────────────────────────────

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def read_lines(filepath):
    """Return a list of non-empty lines from a file, or [] if file missing."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def append_line(filepath, line):
    """Append a single line to a file."""
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def count_lines(filepath):
    return len(read_lines(filepath))


def progress_bar(current, target, width=20):
    """Simple ASCII progress bar."""
    filled = int(width * min(current, target) / target)
    bar = "#" * filled + "-" * (width - filled)
    return f"[{bar}] {current}/{target}"


def separator(char="=", width=60):
    print(char * width)


def prompt(text):
    """Input wrapper that strips whitespace."""
    return input(text).strip()


# ── Feature Functions ────────────────────────────────────────────────────────

def submit_report():
    separator()
    print("  SUBMIT REPORT")
    separator()

    report_num = count_lines(REPORTS_FILE) + 1

    name    = prompt("Your name          : ")
    scope   = prompt("Target scope       : ")
    tools   = prompt("Tools used         : ")
    finding = prompt("Key finding        : ")
    impact  = prompt("Impact summary     : ")

    if not all([name, scope, tools, finding, impact]):
        print("\n[!] All fields are required. Report not saved.")
        return

    ts   = timestamp()
    line = (
        f"[REPORT #{report_num}] | {ts} | Student: {name} | "
        f"Scope: {scope} | Tools: {tools} | "
        f"Finding: {finding} | Impact: {impact}"
    )
    append_line(REPORTS_FILE, line)
    print(f"\n[✓] Report #{report_num} saved successfully.")


def view_reports():
    separator()
    print("  ALL REPORTS")
    separator()

    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("No reports submitted yet.")
        return

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        # Each part is already a labelled field — pretty-print it
        for part in parts:
            print(f"  {part}")
        print()


def add_review():
    separator()
    print("  ADD PEER REVIEW")
    separator()

    reports = read_lines(REPORTS_FILE)
    if not reports:
        print("No reports available to review.")
        return

    # Show available report numbers
    print("Available reports:")
    for r in reports:
        # First segment is [REPORT #N]
        tag = r.split("|")[0].strip()
        # Also grab student name for context
        student_part = next(
            (p.strip() for p in r.split("|") if "Student:" in p), ""
        )
        print(f"  {tag}  {student_part}")

    report_num = prompt("\nEnter report number to review: ")
    # Validate the report exists
    target_tag = f"[REPORT #{report_num}]"
    match = next((r for r in reports if r.startswith(target_tag)), None)
    if not match:
        print(f"[!] Report #{report_num} not found.")
        return

    reviewer    = prompt("Your name                    : ")
    well_done   = prompt("What was done well           : ")
    needs_work  = prompt("What needs improvement       : ")

    score_str = prompt("Score (1–10)                 : ")
    try:
        score = int(score_str)
        if not 1 <= score <= 10:
            raise ValueError
    except ValueError:
        print("[!] Score must be a number between 1 and 10. Review not saved.")
        return

    if not all([reviewer, well_done, needs_work]):
        print("[!] All fields are required. Review not saved.")
        return

    ts   = timestamp()
    line = (
        f"[REVIEW] | {ts} | For Report #{report_num} | "
        f"Reviewer: {reviewer} | Well done: {well_done} | "
        f"Improve: {needs_work} | Score: {score}/10"
    )
    append_line(REVIEWS_FILE, line)
    print(f"\n[✓] Review for Report #{report_num} saved.")


def view_reviews():
    separator()
    print("  ALL REVIEWS")
    separator()

    lines = read_lines(REVIEWS_FILE)
    if not lines:
        print("No reviews submitted yet.")
        return

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        for part in parts:
            print(f"  {part}")
        print()


def add_improvement_goal():
    separator()
    print("  ADD IMPROVEMENT GOAL")
    separator()

    current = count_lines(IMPROVEMENTS_FILE)
    print(f"Goals logged so far : {current}")
    print(f"Homework target     : {HOMEWORK_TARGET}–5 goals")

    if current >= 5:
        print("\n[✓] You have already reached the maximum homework target (5 goals).")
        another = prompt("Log another goal anyway? (y/n): ").lower()
        if another != "y":
            return

    name = prompt("Your name    : ")
    goal = prompt("Improvement goal (be specific): ")

    if not all([name, goal]):
        print("[!] Name and goal are required. Not saved.")
        return

    ts   = timestamp()
    line = f"[GOAL #{current + 1}] | {ts} | Student: {name} | Goal: {goal}"
    append_line(IMPROVEMENTS_FILE, line)
    print(f"\n[✓] Goal #{current + 1} saved.")

    new_count = current + 1
    if new_count < HOMEWORK_TARGET:
        remaining = HOMEWORK_TARGET - new_count
        print(f"[i] Log {remaining} more goal(s) to meet the homework minimum.")
    else:
        print(f"[✓] Homework minimum met! Great work.")


def view_improvement_goals():
    separator()
    print("  IMPROVEMENT GOALS")
    separator()

    lines = read_lines(IMPROVEMENTS_FILE)
    count = len(lines)

    if not lines:
        print("No improvement goals logged yet.")
        print(f"[i] Homework: Log at least {HOMEWORK_TARGET} goals.")
        return

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        for part in parts:
            print(f"  {part}")
        print()

    print(f"Total goals: {count}")
    if count < HOMEWORK_TARGET:
        print(f"[!] You need {HOMEWORK_TARGET - count} more goal(s) to meet the homework minimum.")
    else:
        print(f"[✓] Homework minimum of {HOMEWORK_TARGET} goals met.")


def class_dashboard():
    separator()
    print("  CLASS DASHBOARD")
    separator()

    total_reports      = count_lines(REPORTS_FILE)
    total_reviews      = count_lines(REVIEWS_FILE)
    total_goals        = count_lines(IMPROVEMENTS_FILE)

    print(f"  Reports submitted  : {total_reports}")
    print(f"  Peer reviews       : {total_reviews}")
    print(f"  Improvement goals  : {total_goals}")
    print()

    # Homework progress bar (target = HOMEWORK_TARGET per student,
    # shown here as total class goals vs a reasonable class target)
    print(f"  Homework goal progress (target: {HOMEWORK_TARGET} minimum):")
    print(f"  {progress_bar(total_goals, HOMEWORK_TARGET)}")
    print()

    print(f"  OWASP Reference:")
    print(f"  {OWASP_LINK}")
    print()

    # Q&A summary — simple pattern scan
    print("  Common findings across reports:")
    report_lines = read_lines(REPORTS_FILE)
    findings = [
        next((p.strip() for p in r.split("|") if "Finding:" in p), "")
        for r in report_lines
    ]
    if findings:
        for i, f in enumerate(findings, 1):
            print(f"    {i}. {f}")
    else:
        print("    No reports yet.")


# ── Main Menu ────────────────────────────────────────────────────────────────

MENU = """
╔══════════════════════════════════════════════╗
║   Day 13 — Submission & Review System        ║
╠══════════════════════════════════════════════╣
║  1. Submit Report                            ║
║  2. View All Reports                         ║
║  3. Add Peer Review                          ║
║  4. View All Reviews                         ║
║  5. Add Improvement Goal                     ║
║  6. View Improvement Goals                   ║
║  7. Class Dashboard                          ║
║  8. Exit                                     ║
╚══════════════════════════════════════════════╝
"""

ACTIONS = {
    "1": submit_report,
    "2": view_reports,
    "3": add_review,
    "4": view_reviews,
    "5": add_improvement_goal,
    "6": view_improvement_goals,
    "7": class_dashboard,
}


def main():
    while True:
        print(MENU)
        choice = prompt("Enter choice (1–8): ")

        if choice == "8":
            print("\nGoodbye! Keep learning. 🔐\n")
            break
        elif choice in ACTIONS:
            print()
            ACTIONS[choice]()
            input("\nPress Enter to return to menu...")
        else:
            print("[!] Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
