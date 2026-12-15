[![Run Notebook](https://github.com/eisenhauerIO/course-business-decisions-course-student-project-bcutri/actions/workflows/run-notebook.yml/badge.svg)](https://github.com/eisenhauerIO/course-business-decisions-course-student-project-bcutri/actions/workflows/run-notebook.yml)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

# Replication of Bradbury (2024): The Novelty Effect from New Stadiums

Project by Bridgid Cutright, ECON 481, Fall 2026.

The notebook `project.ipynb` replicates and extends the following paper:

* Bradbury, J. C. (2024). [Revisiting the novelty effect from new stadiums: An event study approach](https://doi.org/10.1111/ecin.13231). *Economic Inquiry*, 62(4), 1722–1747.

Bradbury (2024) asks how opening a new stadium affects attendance in Major League Baseball (MLB), the National Football League (NFL), the National Basketball Association (NBA), and the National Hockey League (NHL), and how long the effect lasts. Using team attendance from 1980 to 2019 and a difference-in-differences event study with staggered treatment timing (Callaway and Sant'Anna, 2021), the paper finds an immediate rise in attendance after a new stadium opens in every league, which fades back to pre-opening levels within about a decade.

## What the notebook contains

* **Data and descriptive analysis:** summary statistics, the timing of stadium openings, and raw attendance around openings.
* **Replication:** the paper's Table 1 (attendance in the last five years before and first five years after a new stadium) and the event-study estimates for all four leagues, with a check of the years before opening and a direct comparison with the paper's estimates.
* **Extension:** a robustness analysis that re-estimates the event studies without control variables, with a never-treated comparison group, and with simultaneous confidence bands.

The replication closely reproduces the paper. The Table 1 figures for MLB match exactly, and the opening-year effects are within 2 to 9% of the published estimates (about 9,000 additional fans per game in MLB, 6,000 in the NFL, 3,200 in the NBA, and 2,100 in the NHL). The extension finds that the immediate attendance boost is robust, while its estimated duration depends on the choice of controls and comparison group.

## Data

The data come from the author's replication package:

* Bradbury, J. C. (2024). *ECIN replication package for "Revisiting the novelty effect from new stadiums: An event study approach"*. Inter-university Consortium for Political and Social Research. https://doi.org/10.3886/E200122V2

The notebook uses the four league files `mlb_did.csv`, `nfl_did.csv`, `nba_did.csv`, and `nhl_did.csv`, stored in the `data` folder.

## Running the project

```bash
conda env create -f environment.yml
conda activate stadium-replication
jupyter lab project.ipynb
```

The notebook runs from top to bottom in a few minutes. A fixed random seed makes the bootstrap standard errors identical on every run. Tables of results are saved to the `results` folder.

## Repository structure

```
├── project.ipynb          # replication and extension notebook
├── data/                  # league data from the replication package
├── results/               # tables created by the notebook
├── tests/                 # checks that packages and data are available
├── environment.yml        # conda environment
└── .github/workflows/     # GitHub Actions: lint and run the notebook
```

## References

* Bradbury, J. C. (2024). Revisiting the novelty effect from new stadiums: An event study approach. *Economic Inquiry*, 62(4), 1722–1747.
* Callaway, B., & Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics*, 225(2), 200–230.