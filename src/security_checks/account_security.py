from rich.console import Console
from rich.table import Table

console = Console()


def account_security_check():
    console.print("\n[bold cyan]Instagram Account Security Checklist[/bold cyan]")
    console.print("Answer each question with yes or no.\n")

    checks = [
        ("Is Two-Factor Authentication (2FA) enabled?", "2FA"),
        ("Have you reviewed recent login activity?", "Login Activity"),
        ("Is your password unique and strong?", "Password Security"),
        ("Is your recovery email verified?", "Recovery Email"),
        ("Is your recovery phone number verified?", "Recovery Phone"),
        ("Have you checked for suspicious devices?", "Device Security"),
    ]

    table = Table(title="Account Security Assessment")
    table.add_column("Security Check", style="cyan")
    table.add_column("Status", style="green")

    score = 0

    for question, category in checks:
        while True:
            answer = input(f"{question} (yes/no): ").strip().lower()

            if answer in ("yes", "no"):
                break

            console.print("[red]Please enter yes or no.[/red]")

        if answer == "yes":
            table.add_row(category, "Verified")
            score += 1
        else:
            table.add_row(category, "Needs Review")

    console.print("\n")
    console.print(table)

    console.print(
        f"\n[bold]Security Checklist Score: {score}/{len(checks)}[/bold]"
    )

    if score == len(checks):
        console.print("[green]All checklist items marked verified.[/green]")
    else:
        console.print("[yellow]Review the items marked Needs Review.[/yellow]")


if __name__ == "__main__":
    account_security_check()
