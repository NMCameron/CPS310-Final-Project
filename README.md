# CPS 310 Final Project
## Recipe & Meal Planner

This repository contains the Recipe & Meal Planner application developed for the CPS 310 final project.

The application currently supports:

- Loading recipe data from JSON
- Listing all recipes
- Searching recipes by name
- Filtering recipes by category
- Viewing recipe details
- Loading basic configuration from `config.json`
- Adding recipes to a favorites list
- Random meal suggestions
- Generating grocery lists from selected recipes
- Exporting grocery lists as TXT, CSV, or JSON files

## Setup

### Windows

​```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
​```

### macOS

​```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
​```

## Docker

Docker provides a reproducible environment for running the application without requiring a local Python installation.

### Build the Image

​```bash
docker build -t recipe-planner .
​```

### Run the Application

​```bash
docker run -it --rm recipe-planner
​```

## Tests

Pytest is used to verify application functionality and prevent regressions.

### Windows

​```powershell
python -m pytest -v
​```

### macOS

​```bash
python3 -m pytest -v
​```

### Docker

​```bash
docker run --rm recipe-planner python -m pytest -v
​```

## Security Analysis

Bandit is used to perform static security analysis and identify potential vulnerabilities within the Python source code.

### Local Environment

​```bash
bandit -r . -x ./.venv,./tests
​```

### Docker

​```bash
docker run --rm recipe-planner bandit app.py recipe_utils.py
​```

## Continuous Integration

GitHub Actions is used to automate testing and security analysis.

- Configures the Python environment
- Installs project dependencies
- Runs automated tests using pytest
- Performs static security analysis using Bandit

## Development Tools

- **Git and GitHub:** Version control and collaboration
- **Pytest:** Automated unit testing
- **Docker:** Reproducible development environments
- **Bandit:** Static security analysis
- **GitHub Actions:** Continuous integration