from urllib.parse import urlparse
from rich.console import Console
from rich.table import Table

console = Console()


def check_url(url):
    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    warnings = []

    if parsed.scheme != "https":
        warnings.append("Website does not use HTTPS")

    if "@" in url:
        warnings.append("URL contains an @ symbol")

    if len(url) > 100:
        warnings.append("Unusually long URL")

    suspicious_words = [
        "login", "verify", "password",
        "free", "gift", "account", "security"
    ]

    for word in suspicious_words:
        if word in url.lower():
            warnings.append(f"Suspicious keyword found: {word}")

    table = Table(title="Phishing URL Assessment")
    table.add_column("Check", style="cyan")
    table.add_column("Result", style="green")

    table.add_row("Submitted URL", url)
    table.add_row("Domain", domain if domain else "Missing")
    table.add_row("HTTPS", "Yes" if parsed.scheme == "https" else "No")
    table.add_row(
        "Warnings",
        str(len(warnings))
    )

    console.print(table)

    if warnings:
        console.print("\n[bold red]Warning signs detected:[/bold red]")
        for warning in warnings:
            console.print(f"[red]- {warning}[/red]")
    else:
        console.print("\n[green]No basic warning signs detected.[/green]")

    console.print(
        "\n[yellow]Note: This is a basic educational check, "
        "not a guarantee that a URL is safe or malicious.[/yellow]"
    )


if __name__ == "__main__":
    url = input("Enter a URL to assess: ").strip()

    if url:
        check_url(url)
    else:
        console.print("[red]URL cannot be empty.[/red]")
