
from urllib.parse import urlparse
from ipaddress import ip_address
import re

from rich.console import Console
from rich.table import Table

console = Console()


def check_url(url):
    url = url.strip()
    warnings = []

    # Validate URL format
    if not url:
        console.print("[red]URL cannot be empty.[/red]")
        return

    if any(char.isspace() for char in url):
        console.print("[red]Invalid URL: spaces detected.[/red]")
        return

    if not re.match(r"^https?://", url, re.IGNORECASE):
        console.print(
            "[red]Invalid URL: use http:// or https://[/red]"
        )
        return

    # Parse URL safely
    try:
        parsed = urlparse(url)
        domain = parsed.hostname
        port = parsed.port
    except ValueError:
        console.print("[red]Invalid URL: malformed address.[/red]")
        return

    if not domain:
        console.print("[red]Invalid URL: domain missing.[/red]")
        return

    domain = domain.lower()

    # HTTPS check
    if parsed.scheme.lower() != "https":
        warnings.append("Website does not use HTTPS")

    # Suspicious @ symbol
    if "@" in parsed.netloc:
        warnings.append("URL contains an @ symbol")

    # Long URL check
    if len(url) > 100:
        warnings.append("Unusually long URL")

    # IP address check
    try:
        ip_address(domain)
        warnings.append("URL uses an IP address instead of a domain")
    except ValueError:
        pass

    # Shortened URL check
    shortened_domains = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly"
    ]

    if domain in shortened_domains:
        warnings.append("URL uses a shortened domain")

    # Suspicious keywords
    suspicious_words = [
        "login", "verify", "password",
        "free", "gift", "account", "security"
    ]

    for word in suspicious_words:
        if word in url.lower():
            warnings.append(
                f"Potentially suspicious keyword: {word}"
            )

    # Display results
    table = Table(title="Advanced Phishing URL Assessment")

    table.add_column("Check", style="cyan")
    table.add_column("Result", style="green")

    table.add_row("Submitted URL", url)
    table.add_row("Domain", domain)
    table.add_row(
        "HTTPS",
        "Yes" if parsed.scheme.lower() == "https" else "No"
    )
    table.add_row("Port", str(port) if port is not None else "Default")
    table.add_row("Warnings", str(len(warnings)))

    console.print(table)

    if warnings:
        console.print("\n[bold red]Warning signs detected:[/bold red]")

        for warning in warnings:
            console.print(f"[red]- {warning}[/red]")
    else:
        console.print(
            "\n[green]No basic warning signs detected.[/green]"
        )

    console.print(
        "\n[yellow]Educational assessment only. "
        "Warnings do not prove a URL is malicious, "
        "and no warnings do not guarantee safety.[/yellow]"
    )


if __name__ == "__main__":
    url = input("Enter a URL to assess: ")
    check_url(url)
