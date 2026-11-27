# US City Weather Analysis

[![CI](https://github.com/ammylin/data-engineering-teaching/actions/workflows/checks.yml/badge.svg)](https://github.com/ammylin/data-engineering-teaching/actions/workflows/checks.yml)


A beginner-friendly data-analysis project for **IDS 706 — Data Engineering**.
This repository demonstrates how to take a Python analysis project and make it
**reproducible, maintainable, and automated** using Docker, Dev Containers,
Make, Black, Flake8, and GitHub Actions.

---

## Research Question

**How do average temperatures, precipitation, and sunny days compare across
major US cities throughout the year?**

More specifically:
- Which cities are warmest / coldest on an annual basis?
- Which cities have the most dramatic seasonal swings?
- Is there a relationship between a city's warmth and how much it rains?

---

## Key Findings

1. **Miami is the warmest city** (~77 °F annual mean); Minneapolis is the coldest (~46 °F).
2. **Minneapolis has the largest seasonal swing** (~61 °F); Los Angeles the smallest (~17 °F).
3. **Warmth and rainfall are not simply related** — Phoenix is hot and dry; Miami is hot and very wet.
4. **July is the hottest month** across all cities combined; January is the coldest.

See the full analysis in [`notebooks/analysis.ipynb`](notebooks/analysis.ipynb).

---

## Repository Structure

```
containerization/
│
├── .devcontainer/
│   └── devcontainer.json    ← VS Code Dev Container configuration
│
├── .github/
│   └── workflows/
│       └── ci.yml           ← GitHub Actions CI workflow
│
├── data/
│   └── us_city_weather.csv  ← Dataset (11 cities × 12 months)
│
├── notebooks/
│   └── analysis.ipynb       ← Complete Jupyter notebook analysis
│
├── src/
│   ├── __init__.py          ← Makes src/ a Python package
│   └── analysis.py          ← Reusable functions imported by the notebook
│
├── .dockerignore            ← Files Docker should not copy into the image
├── .gitignore               ← Files Git should not track
├── compose.yaml             ← Docker Compose configuration
├── Dockerfile               ← Instructions for building the Docker image
├── Makefile                 ← Convenient project commands
├── requirements.txt         ← Python dependencies
└── README.md                ← This file
```

---

## Getting Started

### Prerequisites

- [Git](https://git-scm.com/)
- [Python 3.12+](https://www.python.org/) (for running locally)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (for Docker and Dev Container options)
- [VS Code](https://code.visualstudio.com/) + [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) (optional, for Dev Container)

### Clone the Repository

```bash
git clone https://github.com/ammylin/data-engineering-teaching.git
cd data-engineering-teaching/containerization
```

---

## Option 1: Run Locally (No Docker)

This is the simplest option if you just want to run the analysis.

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate          # Mac/Linux
# .venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the analysis script
python src/analysis.py

# 4. Open the notebook
jupyter notebook notebooks/analysis.ipynb
```

---

## Option 2: Docker

Docker lets you run the project in an isolated environment without installing
Python or any libraries on your own machine.

### What is a Dockerfile?

A **Dockerfile** is a text file with step-by-step instructions for building a
Docker image. Think of it as a recipe.

### What is an Image?

An **image** is a snapshot of the environment: the operating system, Python
version, libraries, and your code — all bundled together. It is the *template*.
It does not "run" by itself.

### What is a Container?

A **container** is a running instance of an image. You can start many containers
from the same image, just as you can open the same program many times.
Each container is isolated from your local machine.

### Image vs. Container

```
Dockerfile  →  (docker build)  →  Image  →  (docker run)  →  Container
  recipe           baking           cake         slice           eating
```

### Build the Image

```bash
docker build -t data-analysis-demo .
```

- `docker build` — build an image from the Dockerfile
- `-t data-analysis-demo` — name (tag) the image `data-analysis-demo`
- `.` — use the current directory (where the Dockerfile lives)

### Run the Container

```bash
docker run --rm data-analysis-demo
```

- `docker run` — create and start a container from the image
- `--rm` — automatically delete the container when it stops (keeps things tidy)
- `data-analysis-demo` — the name of the image to run

The container will run `python src/analysis.py` and print the analysis results.

---

## Docker Compose

### What is Docker Compose?

**Docker Compose** is a tool for defining and running containers using a single
YAML file (`compose.yaml`). Instead of typing a long `docker run` command
every time, you write the configuration once.

### Why YAML?

YAML is a human-readable format for configuration. It uses indentation to show
structure — similar to Python.

### What is a Service?

A **service** is a named container with a specific configuration. In this
project there is one service called `analysis`.

### Commands

```bash
# Build the image (if needed) and start the container
docker compose up

# Stop and remove the container
docker compose down
```

### When is Compose Useful?

For this project, Compose adds a **volume mount**: the local `data/` folder is
connected to `/app/data` inside the container. This means you can update the
CSV file without rebuilding the image.

For larger projects, Compose manages multiple services (e.g., a web app + a
database) with a single command — which is where it really shines.

---

## VS Code Dev Container

### What is a Dev Container?

A **Dev Container** is a full development environment that runs inside a Docker
container and is integrated with VS Code.

Instead of installing Python, libraries, and tools on your local machine,
everything lives inside the container. VS Code connects to the container, and
you develop exactly as if everything were running locally — with full
autocomplete, debugging, and notebook support.

### Docker vs. Dev Container

| | Docker | Dev Container |
|---|---|---|
| **What it is** | Container technology (the engine) | A development environment that *uses* Docker |
| **Who uses it** | Any tool or language | VS Code specifically |
| **Purpose** | Run programs in isolation | Develop code inside a container |

They are **not** the same thing. A Dev Container is built *on top of* Docker.

### How to Open the Project in a Dev Container

1. Open VS Code.
2. Install the **Dev Containers** extension (search `ms-vscode-remote.remote-containers`).
3. Open the repository folder in VS Code.
4. VS Code will detect `.devcontainer/devcontainer.json` and show a popup:
   **"Reopen in Container"** — click it.
5. VS Code builds the image and reopens the project inside the container.
   This takes a minute the first time.

### How to Tell You're Inside the Container

Look at the bottom-left corner of VS Code. You will see a green badge that says
something like **"Dev Container: US City Weather Analysis"**. That means VS Code
is running inside the container.

### Rebuild the Container

If you change `devcontainer.json` or `Dockerfile`, you need to rebuild:

```
Ctrl/Cmd + Shift + P  →  "Dev Containers: Rebuild Container"
```

---

## Makefile

**Make** is a tool that lets you define short named commands for your project.
Instead of memorizing long commands, you type `make <target>`.

> **Important:** Make is not replacing Black or Flake8. It is just a shortcut
> to run them.

```
make format          make lint
     ↓                    ↓
   black               flake8
```

### Available Commands

```bash
make install    # Install all dependencies from requirements.txt
make format     # Format Python code with Black
make lint       # Lint Python code with Flake8
make run        # Run the analysis script directly
make help       # List all available commands
```

---

## Code Quality

### Formatting with Black

**What is formatting?**
Formatting means making your code look consistent — indentation, spacing, line
length, quotes. It does not change what the code *does*, only how it *looks*.

**What does Black do?**
[Black](https://black.readthedocs.io/) is an automatic Python formatter. It
rewrites your code to follow a consistent style so you never have to argue about
formatting in code reviews.

**Why is this useful?**
When everyone on a team uses the same formatter, all code looks the same.
No more "tabs vs. spaces" debates.

**How to run it:**
```bash
make format
# which runs:
black src/
```

---

### Linting with Flake8

**What is linting?**
Linting checks your code for potential *problems* — undefined variables, unused
imports, lines that are too long, functions that are never called. A linter does
not fix the code; it tells you what to look at.

**What does Flake8 check?**
[Flake8](https://flake8.pycqa.org/) checks Python code against PEP 8 (the
official Python style guide) and flags common mistakes.

**How to run it:**
```bash
make lint
# which runs:
flake8 src/
```

### Formatting vs. Linting — The Key Difference

| | Black | Flake8 |
|---|---|---|
| **What it does** | Rewrites code to fix formatting | Reports potential style / quality issues |
| **Fixes code?** | ✅ Yes — modifies files | ❌ No — only reports |
| **Focus** | *How* the code looks | *What* the code does |

In one sentence:
- **Black:** "Make the code consistently formatted."
- **Flake8:** "Check the code for potential style/code-quality problems."

Run Black first, then Flake8.

---

## CI — GitHub Actions

### What is CI?

**Continuous Integration (CI)** means that every time you push code to GitHub,
an automated system runs checks to make sure nothing is broken and the code
meets quality standards.

If a check fails → red ✗ on GitHub.
If all checks pass → green ✓ on GitHub.

### What does this project's workflow do?

The original standalone workflow example is at [`.github/workflows/ci.yml`](.github/workflows/ci.yml). The active collection workflow is [`../.github/workflows/checks.yml`](../.github/workflows/checks.yml); it runs this module from `containerization/`.

Every time you push code or open a pull request, GitHub:

1. Checks out your code on a fresh Ubuntu server
2. Installs Python 3.12
3. Installs project dependencies (`pip install -r requirements.txt`)
4. Runs **Black in check mode** — fails if any file needs reformatting
5. Runs **Flake8** — fails if any linting issue is found

```
git push
     ↓
GitHub Actions
     ↓
pip install -r requirements.txt
     ↓
black --check src/
     ↓
flake8 src/
     ↓
CI ✓  (or ✗ with details)
```

### Black `--check` vs. `black` (local vs. CI)

| | Local (`make format`) | CI workflow |
|---|---|---|
| **Command** | `black src/` | `black --check src/` |
| **What it does** | Rewrites files | Only checks; does not change files |
| **If formatting is wrong** | Fixes it silently | Fails the CI job |

In CI we use `--check` so the automated system never accidentally commits
reformatted files.

### How to Find the Workflow on GitHub

Go to your repository on GitHub → click the **"Actions"** tab → click **"CI"**.
You will see a list of every run, with logs for each step.

---

## Reproducing the Analysis

Step-by-step instructions for someone who has never seen this project:

```bash
# 1. Clone the repository
git clone https://github.com/ammylin/data-engineering-teaching.git
cd data-engineering-teaching/containerization

# 2. Install dependencies
pip install -r requirements.txt

# 3. Format and lint the code (optional — should already pass)
make format
make lint

# 4. Run the Python analysis
make run

# 5. Open the Jupyter notebook
jupyter notebook notebooks/analysis.ipynb
```

Or use Docker:

```bash
docker build -t data-analysis-demo .
docker run --rm data-analysis-demo
```

---

## Data Cleaning Documentation

The `clean_data()` function in [`src/analysis.py`](src/analysis.py) performs
the following steps:

| Step | Issue | Decision |
|---|---|---|
| Drop missing temperatures | `avg_temp_f` is NaN | Dropped — cannot impute the core measurement |
| Remove impossible temperatures | Outside −60 to 130 °F | Dropped — physically impossible for the contiguous US |
| Impute missing precipitation | `precipitation_in` is NaN | Filled with that city's own monthly average |

In this dataset all 132 rows are valid, so nothing is dropped. The checks
are still important — they would catch problems if the dataset were updated or
extended.

---

## Limitations

- **Synthetic data.** Values approximate real NOAA climate normals but are not official measurements.
- **Averages hide extremes.** Monthly averages say nothing about heat waves, cold snaps, or day-to-day variability.
- **Only 11 cities.** Too small a sample to generalize about US regions.
- **No trend over time.** This is a snapshot. Climate change is shifting these baselines.

---

## How to Use This as a Student Reference

This repository is designed to be a **model** you can follow when adding
reproducibility tools to your own data-analysis project. Here is the pattern:

1. **Start with your analysis** — get the data, notebook, and `src/` code working.
2. **Add `requirements.txt`** — list every library your project needs.
3. **Add a `Dockerfile`** — copy the one here and update the `CMD` line.
4. **Add `compose.yaml`** — one service, pointing to your Dockerfile.
5. **Add `.devcontainer/devcontainer.json`** — copy and update the name.
6. **Add a `Makefile`** — keep `make format` and `make lint`; add others as needed.
7. **Run `make format` then `make lint`** — fix any issues before pushing.
8. **Add `.github/workflows/ci.yml`** — copy this one; it should work as-is.
9. **Push to GitHub** — watch the Actions tab turn green.

---

## Concepts to Remember

| Tool | Purpose |
|---|---|
| Docker | Builds and runs containers |
| Dockerfile | Instructions for building an image |
| Image | Template used to create containers |
| Container | Running instance of an image |
| Docker Compose | Defines and runs one or more services |
| Dev Container | Containerized development environment in VS Code |
| Makefile | Provides convenient project commands |
| Black | Formats Python code automatically |
| Flake8 | Lints Python code for style/quality issues |
| GitHub Actions | Automates tasks such as CI |
| CI | Automatically checks code when changes are pushed |

### Workflow Diagram

```
Developer writes code
        ↓
VS Code + Dev Container
  (everything installed,
   consistent environment)
        ↓
    Makefile
  (easy commands)
        ↓
Black / Flake8
  (format & lint)
        ↓
    git push
        ↓
GitHub Actions
  (automated checks)
        ↓
       CI ✓
```

---

## License

This project is released under the MIT License and is intended for educational use.

The commands above run from `containerization/`. To use its Dev Container, open this module folder in VS Code before choosing Reopen in Container. The collection workflow lives at the repository root.

[All teaching modules](../README.md) · [Source and license](../CREDITS.md)
