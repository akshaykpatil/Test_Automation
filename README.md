# Expand Testing Practice Automation

A Python and Playwright test framework for the public [Expand Testing practice
site](https://practice.expandtesting.com/). The suite uses pytest, Playwright's
synchronous Python API, and isolated browser contexts for UI tests. API tests
use Playwright's API request client.

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell blocks virtual-environment activation, run the commands with
`.venv\Scripts\python.exe` instead of activating the environment.

## Run tests

Run these commands from the repository root, with the virtual environment
activated (or replace `python` with `.venv\Scripts\python.exe`):

Run the entire suite:

```powershell
python -m pytest
```

Run tests by folder or file:

```powershell
python -m pytest .\tests              # Every test under tests
python -m pytest .\tests\ui           # Every UI test
python -m pytest .\tests\api          # Every API test
python -m pytest .\tests\ui\sanity.py # Tests in one file
```

Run one test by its node ID (file path followed by `::test_name`):

```powershell
python -m pytest .\tests\ui\sanity.py::test_drag_and_drop_swaps_columns
```

Select tests by marker or name:

```powershell
python -m pytest -m ui                 # UI-marked tests
python -m pytest -m api                # API-marked tests
python -m pytest -k drag               # Test names containing "drag"
python -m pytest .\tests\ui -k "login" # Login tests in the UI folder
```

Add `-v` for each test's result, `-x` to stop after the first failure, or
`--collect-only` to list tests without running them:

```powershell
python -m pytest .\tests\ui\sanity.py -v
python -m pytest -x
python -m pytest .\tests --collect-only
```

To generate and open a self-contained HTML report:

```powershell
New-Item -ItemType Directory -Force .\test-results | Out-Null
python -m pytest .\tests --html=.\test-results\pytest-report.html --self-contained-html
Invoke-Item .\test-results\pytest-report.html
```

The report includes test results and failure details, and is saved locally in
`test-results\pytest-report.html`.

To watch the browser while UI tests run:

```powershell
$env:HEADLESS = "false"
python -m pytest .\tests -m ui
```

## Repeated batch runs

Double-click `run_tests_loop.bat` to run the full suite repeatedly. Each run
creates a uniquely timestamped, self-contained HTML report and text log under
`test-results\`. The batch waits five seconds between runs; close its window
to stop it. The browser runs in headed (visible) mode. A failing test run is
recorded and does not stop subsequent runs.

To run the batch once for verification:

```powershell
.\run_tests_loop.bat --once
```

The batch uses `.venv\Scripts\python.exe` when the project virtual environment
exists; otherwise, it uses `python` from `PATH`.

Configure the batch from PowerShell or Command Prompt, for example

```powershell
.\run_tests_loop.bat --headless --interval 10 --max-runs 3
.\run_tests_loop.bat --headed --once
```

The defaults are headed mode, a five-second delay, and two runs.
`--max-runs 0` means unlimited. Numeric values must be whole numbers from
0 to 999999 without leading zeros. The delay occurs after each completed run.

Failed UI tests save a full-page screenshot and Playwright trace under
`test-results/artifacts/` when the page is available. Successful tests discard
their traces. Set `ARTIFACT_DIR` to change the output directory. Open a trace
with `python -m playwright show-trace PATH_TO_TRACE.zip`.
New HTML reports also embed failure screenshots. Expand the failed test row
and select the failure screenshot in its extras to view it.
Artifacts can contain page content and test data, so review them before sharing.

The target URL can be overridden with `BASE_URL`, for example:

```powershell
$env:BASE_URL = "https://practice.expandtesting.com"
pytest
```

## Starter coverage

- Home page smoke check and navigation link.
- Login succeeds with the site's published practice credentials; invalid
  usernames and passwords show the expected error.
- Checkbox defaults and state changes.
- API health check and practice API root response.

The practice site contains many more independent exercises. Add focused UI
scenarios to `tests/ui/sanity.py` and keep page interactions and locators in
page objects under `framework/pages/`. Add API tests under `tests/api/`; keep
individual scenarios isolated and label them with the `ui` or `api` pytest
marker.
