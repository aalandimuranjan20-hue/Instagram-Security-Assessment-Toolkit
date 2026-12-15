from rich.console import Console
from rich.table import Table
from urllib.parse import urlparse

console = Console()


def extract_username(profile_url):
    profile_url = profile_url.strip()

    if not profile_url.startswith(("https://", "http://")):
        profile_url = "https://" + profile_url

    parsed_url = urlparse(profile_url)

    if parsed_url.netloc.lower() not in ("instagram.com", "www.instagram.com"):
        return None

    username = parsed_url.path.strip("/").split("/")[0]

    if not username or not username.replace(".", "").replace("_", "").isalnum():
        return None

    return username


def analyze_profile(username):
    table = Table(title="Public Profile Assessment")

    table.add_column("Field", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Username", username)
    table.add_row("Profile URL", f"https://www.instagram.com/{username}/")
    table.add_row("Analysis Type", "URL Validation")
    table.add_row("Authentication Bypass", "Not Performed")
    table.add_row("Private Data Access", "Not Performed")

    console.print(table)


if __name__ == "__main__":
    profile_url = input("Enter Instagram profile URL: ")
    username = extract_username(profile_url)

    if username:
        analyze_profile(username)
    else:
        console.print("[red]Invalid Instagram profile URL.[/red]")
