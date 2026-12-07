import sys
from urllib.parse import urlparse
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options


def print_banner() -> None:
    """Display the tool header and author contact links."""
    print("=" * 54)
    print("        MultiBrowser Runner v1.0 - by Sahil Bhatt")
    print("-" * 54)
    print("  GitHub   : https://github.com/SahilBQA")
    print("  LinkedIn : https://www.linkedin.com/in/sahilit/")
    print("=" * 54)
    print()


def normalize_url(raw_url: str) -> str:
    """Ensure the URL includes a valid scheme."""
    url = raw_url.strip()
    if not url:
        raise ValueError("URL cannot be empty.")
    parsed = urlparse(url)
    if not parsed.scheme:
        url = f"https://{url}"
    return url


def get_user_inputs() -> tuple[int, str]:
    """Prompt the user for browser count and target URL with validation."""
    while True:
        try:
            count = int(input("Enter number of browser instances to launch: ").strip())
            if count <= 0:
                print("Please enter a number greater than 0.")
                continue
            if count > 10:
                confirm = (
                    input(
                        f"Launching {count} browsers uses significant RAM. Continue? (y/n): "
                    )
                    .strip()
                    .lower()
                )
                if confirm != "y":
                    continue
            break
        except ValueError:
            print("Invalid input. Enter a whole number (e.g., 3).")

    while True:
        raw_url = input("Enter target URL (e.g., https://example.com): ").strip()
        try:
            url = normalize_url(raw_url)
            break
        except ValueError as exc:
            print(exc)

    return count, url


def launch_browsers(count: int, url: str) -> list[webdriver.Chrome]:
    """Launch the requested number of Chrome windows and navigate to the URL."""
    drivers: list[webdriver.Chrome] = []
    options = Options()
    options.add_experimental_option("detach", False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    for i in range(1, count + 1):
        print(f"[{i}/{count}] Launching browser...")
        try:
            driver = webdriver.Chrome(options=options)
            driver.get(url)
            drivers.append(driver)
        except WebDriverException as exc:
            print(f"Failed to launch instance {i}: {exc.msg}")
            break

    return drivers


def close_browsers(drivers: list[webdriver.Chrome]) -> None:
    """Gracefully close all open browser instances."""
    print("\nClosing all browser instances...")
    for index, driver in enumerate(drivers, start=1):
        try:
            driver.quit()
        except Exception as exc:
            print(f"Could not cleanly close instance {index}: {exc}")
    print("All browsers closed.")


def main() -> None:
    print_banner()
    count, url = get_user_inputs()
    drivers: list[webdriver.Chrome] = []

    try:
        drivers = launch_browsers(count, url)
        if not drivers:
            print("No browsers were launched. Exiting.")
            sys.exit(1)

        print(f"\n{len(drivers)} browser(s) running at {url}")
        input("Press ENTER to close all browsers and exit...")
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    finally:
        if drivers:
            close_browsers(drivers)


if __name__ == "__main__":
    main()