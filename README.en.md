[🇧🇷 Português](README.md) | **🇺🇸 English**

# ParaBank Web Test Automation

*Translated by AI based on the Brazilian Portuguese version, reviewed by the author.*
BDD-based web test automation project for [ParaBank](https://parabank.parasoft.com/parabank/index.htm), built with Python, Behave and Selenium WebDriver.

The project is designed to cover positive and negative scenarios for user registration, authentication and fund transfers, with an emphasis on readable specifications, reusable automation code and independent test scenarios.

## Project status

The automation infrastructure is implemented and has been validated locally. Functional test scenarios and their Page Objects are under development. The scope and directory structure below describe the intended solution; not all files or scenarios are available yet.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python 3.13.x | Programming language |
| Behave 1.3.3 | BDD framework and test runner |
| Gherkin | Behavior specifications |
| Selenium WebDriver | Browser automation |
| Google Chrome | Supported browser |
| Git | Version control |

Dependency versions are pinned in `requirements.txt` to make the environment reproducible. Python 3.13 was selected as a conservative compatibility baseline for the automation stack, rather than requiring the newest Python release.

## Getting started

### Prerequisites

- [Python 3.13.x](https://www.python.org/downloads/), with pip and venv available.
- [Google Chrome](https://www.google.com/chrome/) installed locally.
- [Git](https://git-scm.com/downloads), if cloning the repository.
- Internet access to install dependencies, access ParaBank and allow Selenium Manager to obtain a compatible browser driver if needed.

VS Code is optional. No IDE, global Behave installation or manually installed ChromeDriver is required under normal conditions.

### 1. Obtain the repository

Clone this repository using its Git URL (replace `YOUR_REPOSITORY_URL` with the actual URL):

```bash
git clone YOUR_REPOSITORY_URL web.qa.parabank_parasoft
cd web.qa.parabank_parasoft
```

Alternatively, extract the repository ZIP and open a terminal in the extracted project root. All remaining commands must be run from that directory.

### 2. Create and activate a virtual environment

**Windows — Git Bash**

```bash
py -3.13 -m venv .venv
source .venv/Scripts/activate
```

**Windows — PowerShell**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS — Bash or Zsh** (requires Python 3.13 to be installed)

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

Confirm that the active interpreter belongs to the virtual environment:

```bash
python --version
python -c "import sys; print(sys.executable)"
```

The version should be Python 3.13.x and the executable should be located inside `.venv`.

### 3. Install and verify dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python -m behave --version
```

The expected Behave version is `1.3.3`. The virtual environment is not versioned and should be created separately on each machine.

### 4. Verify browser initialization

```bash
python -c "from selenium import webdriver; driver = webdriver.Chrome(); driver.quit()"
```

Chrome should open and close without raising an exception. Selenium Manager resolves the browser driver automatically when a compatible driver is not already available. The first run may require a download.

## Running the tests

Once the functional features are implemented, run the complete suite from the project root:

```bash
python -m behave
```

To run without a visible browser window:

```bash
python -m behave -D headless=true
```

To validate feature-to-step bindings without executing steps:

```bash
python -m behave --dry-run
```

To run only browser-based functional scenarios:

```bash
python -m behave --tags="@web and not @setup"
```

To run a specific feature (once its file is available):

```bash
python -m behave features/register/register.feature
python -m behave features/login/login.feature
python -m behave features/transfer/transfer.feature
```

The local framework setup scenarios tagged `@setup` are excluded from default execution and are not part of the distributed test suite. Until functional feature files are added, a clean checkout may report that there are no features or scenarios to run. This is expected at the current development stage.

### Execution configuration

The `behave.ini` file centralizes runner settings and custom execution parameters.

| Parameter | Default | Purpose |
| --- | --- | --- |
| `base_url` | `https://parabank.parasoft.com/parabank/index.htm` | Target application entry point |
| `browser` | `chrome` | Browser selection (Chrome only at present) |
| `headless` | `false` | Browser visibility |
| `timeout` | `10` | Explicit element wait timeout, in seconds |

Custom parameters can be overridden at runtime without modifying source code:

```bash
python -m behave -D headless=true -D timeout=20
```

The `timeout` parameter controls explicit element waits, not the maximum duration of the entire test or page load.

## Architecture

The project adopts a layered variation of the Page Object Model (POM). Behave provides the BDD execution layer, while Page Objects encapsulate the details of browser automation.

Rather than concentrating locators, component interactions, workflows and state queries in a single Page Object class, these responsibilities are separated into focused modules. This is an architectural choice, not a requirement of Behave or a formal implementation of the Screenplay Pattern.

### Directory structure

The following is the planned structure. Modules are added incrementally as they become necessary.

```text
web.qa.parabank_parasoft/
├── core/
│   ├── base_page.py
│   └── driver_factory.py
├── data/
│   ├── global_data.py
│   ├── login/
│   │   └── login_data.py
│   ├── register/
│   │   └── register_data.py
│   └── transfer/
│       └── transfer_data.py
├── features/
│   ├── login/
│   │   └── login.feature
│   ├── register/
│   │   └── register.feature
│   ├── transfer/
│   │   └── transfer.feature
│   ├── steps/
│   │   ├── login_steps.py
│   │   ├── register_steps.py
│   │   └── transfer_steps.py
│   └── environment.py
├── pages/
│   ├── login_page/
│   │   ├── elements.py
│   │   ├── interactions.py
│   │   ├── actions.py
│   │   └── questions.py
│   ├── register_page/
│   ├── accounts_page/
│   └── transfer_page/
├── evidence/
├── .gitignore
├── behave.ini
├── requirements.txt
├── README.md
└── README.en.md
```

### Responsibilities

| Layer | Responsibility |
| --- | --- |
| Features | Describe observable business behavior in Gherkin, without Selenium implementation details. |
| Step Definitions | Bind Gherkin to Python, prepare scenario data, invoke operations and assert expected outcomes. |
| Elements | Centralize element locators, not cached WebElement instances. |
| Interactions | Encapsulate operations on specific components, using generic Core methods where appropriate. |
| Actions | Compose interactions into reusable page-level operations, such as submitting a login form. |
| Questions | Query application state and return values for assertions in Step Definitions. |
| Data | Supply static and dynamically generated test data, separate from runtime configuration. |
| Core | Provide WebDriver creation, navigation, explicit waits and generic browser operations. |
| Environment | Manage Behave hooks, scenario context and browser lifecycle. |

### Execution flow

```text
Feature (Given / When / Then)
    └── Step Definitions
        ├── Data
        ├── Actions
        │   └── Interactions
        │       ├── Elements (locators)
        │       └── Core → Selenium WebDriver
        └── Questions
            ├── Elements (locators)
            └── Core → Selenium WebDriver
```

Actions compose page-specific interactions. Both Interactions and Questions use Elements for locators and Core for generic browser operations. Elements provide locator definitions; they do not execute browser commands.

The intended usage is that a login step invokes a parameterized login action, which fills the username and password and submits the form. A subsequent step queries the resulting application state and asserts the expected behavior. The same action can serve valid and invalid login scenarios without duplicating the interaction sequence.

### Architectural decisions

- **Separation of responsibilities:** locators, component behavior, composed operations and state queries have distinct roles. A locator change should normally be contained in the Elements module.
- **Composition and inheritance:** Actions compose Interactions; Interactions and Questions reuse generic behavior through `BasePage`. Business assertions remain in Step Definitions rather than Page Objects.
- **Pragmatic modularity:** the four page modules are an organizational convention, not mandatory boilerplate. Modules and methods are introduced only when they add clarity, reuse or maintainability. A conventional single-class POM would also be valid for a small suite; the layered approach trades additional files and imports for explicit responsibility boundaries.
- **Implicit namespace packages:** the project deliberately omits empty `__init__.py` files, using Python's support for implicit namespace packages ([PEP 420](https://peps.python.org/pep-0420/)). Run from the repository root to make local modules available on the import path. Regular packages can be introduced if import conflicts or packaging requirements arise.
- **Explicit waits:** shared Selenium operations use `WebDriverWait` and expected conditions rather than fixed sleeps as the default synchronization strategy. More specific conditions can be added for dynamic components when needed.
- **Browser lifecycle:** `environment.py` reads execution parameters from `behave.ini` and creates a new WebDriver for each scenario tagged `@web`. `context.add_cleanup()` registers browser shutdown at scenario cleanup, including when a step fails.
- **Independent scenarios:** each functional scenario should establish its own prerequisites and avoid relying on another scenario's success. A fresh browser isolates session state, not persistent application data; unique test users and controlled account data will be used as needed.
- **BDD readability:** scenarios are grouped by functionality and written in English at the business-behavior level. `Scenario Outline` and `Examples` will be used where they improve coverage and readability.

## Functional scope

| Functionality | Intended coverage |
| --- | --- |
| User registration | Valid registration and negative validation scenarios. |
| Authentication | Valid and invalid credentials. |
| Fund transfers | Valid transfers and invalid input or business-rule scenarios. |

The final scenario matrix and expected outcomes will be based on exploratory testing of ParaBank. As it is a public demonstration application, observed behavior may differ from typical banking rules. Only synthetic test data should be used, and shared application configuration should not be modified.

## Reports and evidence

Behave can generate JUnit XML reports using its built-in reporter:

```bash
python -m behave --junit --junit-directory reports
```

Runtime artifacts in `reports/`, `screenshots/` and `logs/` are excluded from version control. Selected execution evidence will be added to `evidence/` for the final submission. Automated screenshot capture and final execution evidence are not yet implemented.

## References

- [Python documentation](https://docs.python.org/3.13/)
- [Behave documentation](https://behave.readthedocs.io/en/stable/)
- [Selenium WebDriver documentation](https://www.selenium.dev/documentation/webdriver/)
- [Selenium — Page Object Models](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [ParaBank](https://parabank.parasoft.com/parabank/index.htm)
