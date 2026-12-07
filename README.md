# MultiBrowser Runner

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)
![Platform](https://img.shields.io/badge/Executable-Windows%20.exe-0078D6?logo=windows&logoColor=white)
![Version](https://img.shields.io/badge/Release-v1.0.0-blue)

A lightweight Python CLI utility built with **Selenium 4** that launches multiple isolated Google Chrome sessions targeting a single URL and shuts down every window cleanly with a single keypress.

Designed for **QA engineers, developers, and testers** who need to spin up parallel browser sessions quickly without manual setup or leftover background processes.

[![Download Windows .exe](https://img.shields.io/badge/Download-Windows%20.exe%20(v1.0.0)-2EA44F?style=for-the-badge&logo=windows)](https://github.com/SahilBQA/multibrowser-runner/releases/latest)
[![GitHub](https://img.shields.io/badge/GitHub-SahilBQA-181717?style=for-the-badge&logo=github)](https://github.com/SahilBQA)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Sahil%20Bhatt-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/sahilit/)

> **No Python Required:** A ready-to-run Windows executable (`MultiBrowserRunner.exe`) is available for direct download on the **[Releases](https://github.com/SahilBQA/multibrowser-runner/releases/latest)** page. Just download and double-click to use.

---

## Demo

![MultiBrowser Runner Demo](demo.gif)

---

## Key Features

- **Parallel Isolated Sessions:** Launch any number of independent Chrome windows pointed at your target URL.
- **Zero Driver Setup:** Uses Selenium 4's built-in Selenium Manager to handle ChromeDriver automatically.
- **Smart Input Validation:** Rejects invalid counts, automatically adds `https://` when omitted, and warns before launching more than 10 instances to protect system memory.
- **One-Key Clean Teardown:** Keeps all browsers open until you press **Enter** (or **Ctrl+C**), then gracefully terminates every window and WebDriver process.
- **Standalone Windows Executable:** Download `MultiBrowserRunner.exe` directly from Releases and run it with no Python installation required.

---

## Common Use Cases

- Testing multi-user login flows and concurrent web sessions
- Checking UI consistency across parallel browser windows
- Opening multiple monitoring dashboards or staging environments in one step

---

## Prerequisites

- **Google Chrome** installed on your machine
- **Python 3.10+** (only required if running from source or building your own `.exe`)

---

## Option 1: Direct Download — Windows `.exe` (No Python Required)

1. Go to the **[Latest Release](https://github.com/SahilBQA/multibrowser-runner/releases/latest)** page.
2. Under **Assets**, click `MultiBrowserRunner.exe` to download it directly.
3. Double-click `MultiBrowserRunner.exe` to launch the tool.
4. Enter the number of browser instances and target URL when prompted.
5. Press **Enter** in the terminal window whenever you are ready to close all browsers.

> **Windows SmartScreen Notice:** Because this open-source `.exe` is not code-signed with a paid certificate, Windows Defender SmartScreen may display a warning on first launch. Click **More info** and select **Run anyway**, or inspect the source code and build the executable yourself using Option 3 below.

---

## Option 2: Run from Source

### Windows (PowerShell)

```powershell
git clone [https://github.com/SahilBQA/multibrowser-runner.git](https://github.com/SahilBQA/multibrowser-runner.git)
cd multibrowser-runner
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python multibrowser_runner.py
```

*(If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate the virtual environment again.)*

### macOS / Linux

```bash
git clone [https://github.com/SahilBQA/multibrowser-runner.git](https://github.com/SahilBQA/multibrowser-runner.git)
cd multibrowser-runner
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python multibrowser_runner.py
```

---

## Option 3: Build the `.exe` Locally

With your virtual environment active:

```powershell
pip install pyinstaller
python -m PyInstaller --onefile --collect-all selenium --name MultiBrowserRunner multibrowser_runner.py
```

The standalone executable will be created at `dist/MultiBrowserRunner.exe`.

---

## Example Usage

```text
======================================================
        MultiBrowser Runner v1.0 - by Sahil Bhatt
------------------------------------------------------
  GitHub   : [https://github.com/SahilBQA](https://github.com/SahilBQA)
  LinkedIn : [https://www.linkedin.com/in/sahilit/](https://www.linkedin.com/in/sahilit/)
======================================================

Enter number of browser instances to launch: 3
Enter target URL (e.g., [https://example.com](https://example.com)): example.com
[1/3] Launching browser...
[2/3] Launching browser...
[3/3] Launching browser...

3 browser(s) running at [https://example.com](https://example.com)
Press ENTER to close all browsers and exit...

Closing all browser instances...
All browsers closed.
```

---

## Project Structure

```text
multibrowser-runner/
├── .gitignore
├── README.md
├── demo.gif
├── requirements.txt
└── multibrowser_runner.py
```

---

## Roadmap

- **v1.0 (Current):** Multi-instance Chrome launcher, URL auto-formatting, RAM warning, clean single-keypress teardown, standalone `.exe` release.
- **v2.0 (Planned):** Optional post-launch wait timer and automated element clicking with selectable locator strategies (XPath, CSS Selector, ID, Name, Class Name, Link Text).

---

## Author & Connect

Built by **Sahil Bhatt**

- **GitHub:** [https://github.com/SahilBQA](https://github.com/SahilBQA)
- **LinkedIn:** [https://www.linkedin.com/in/sahilit/](https://www.linkedin.com/in/sahilit/)

If you find this tool useful or have suggestions for **v2.0**, feel free to star the repository, open an issue, or connect with me on LinkedIn.