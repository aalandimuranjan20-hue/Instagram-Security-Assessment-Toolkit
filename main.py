from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import subprocess
import sys

console = Console()


def main():
    while True:
        console.clear()

        console.print(
            Panel(
                "[bold cyan]INSTAGRAM SECURITY ASSESSMENT "
                "& PROTECTION TOOLKIT[/bold cyan]\n"
                "Profile Analysis | Account Security | "
                "Phishing Awareness | Reporting",
                title="Cybersecurity Project"
            )
        )

        table = Table(title="Main Menu")
        table.add_column("Option", style="cyan")
        table.add_column("Module", style="green")

        table.add_row("1", "Public Profile URL Validation")
        table.add_row("2", "Account Security Checklist")
        table.add_row("3", "Phishing URL Assessment")
        table.add_row("4", "Generate Security Report")
        table.add_row("5", "Exit")

        console.print(table)

        choice = input("\nSelect an option (1-5): ").strip()

        modules = {
            "1": "src/profile_analysis/profile_analyzer.py",
            "2": "src/security_checks/account_security.py",
            "3": "src/phishing_awareness/phishing_detector.py",
            "4": "src/utils/report_generator.py"
        }

        if choice in modules:
            subprocess.run([sys.executable, modules[choice]])
            input("\nPress Enter to return to the main menu...")

        elif choice == "5":
            console.print("[green]Project closed successfully![/green]")
            break

        else:
            console.print("[red]Invalid option. Try again.[/red]")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
