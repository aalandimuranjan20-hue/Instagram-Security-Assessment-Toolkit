from datetime import datetime
from pathlib import Path
from rich.console import Console
from rich.panel import Panel

console = Console()


def generate_report():
    console.print(
        Panel("Instagram Security Assessment Report",
              title="Report Generator")
    )

    username = input("Enter Instagram username: ").strip().lstrip("@")
    score = input("Enter security checklist score (example 6/6): ").strip()
    url = input("Enter tested URL: ").strip()
    warnings = input("Enter number of phishing warning signs: ").strip()

    if not username or not score or not url or not warnings.isdigit():
        console.print("[red]Please enter valid information.[/red]")
        return

    report = f"""
========================================
 INSTAGRAM SECURITY ASSESSMENT REPORT
========================================

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

PROFILE INFORMATION
-------------------
Username: {username}

ACCOUNT SECURITY CHECKLIST
--------------------------
Checklist Score: {score}

PHISHING URL ASSESSMENT
-----------------------
Tested URL: {url}
Warning Signs Detected: {warnings}

PROJECT SCOPE
-------------
This report is based on manually entered assessment
results and educational URL checks.

No authentication bypass was performed.
No private account information was accessed.
No Instagram login credentials were collected.

DISCLAIMER
----------
This report is an educational security assessment.
It does not certify that an Instagram account or
website is completely secure.

========================================
 END OF REPORT
========================================
"""

    report_dir = Path("reports")
    report_dir.mkdir(exist_ok=True)

    filename = report_dir / "security_assessment_report.txt"
    filename.write_text(report, encoding="utf-8")

    console.print(f"\n[green]Report generated successfully![/green]")
    console.print(f"Saved at: {filename}")


if __name__ == "__main__":
    generate_report()
