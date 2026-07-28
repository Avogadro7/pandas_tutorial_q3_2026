# Pandas Tutorial — Q3 2026

Hands-on teaching materials for a **1-hour guided lab** on practical Pandas.
The session takes a messy sales dataset from raw export to analysis-ready and
answers a few business questions along the way.

Audience: participants who already know basic Python and Pandas, so the pace is
brisk and problem-focused.

## Session 1 — Exploration & Cleaning

Teaching pattern used throughout: **demonstrate → participants code a similar
problem → review together.** Roughly half the hour is participants coding.

Topics: inspection · selection & filtering · cleaning text · missing values &
duplicates · data types & invalid values · derived columns · `groupby`.

## Repository layout

```
pandas_tutorial_q3_2026/
├── data/
│   └── messy_sales.csv            # generated dataset (~420 rows)
├── notebooks/
│   ├── session1_participant.ipynb # hand this out — exercises are blank
│   └── session1_instructor.ipynb  # solutions filled in, with outputs
├── generate_dataset.py            # regenerates data/messy_sales.csv (seeded)
├── build_notebooks.py             # regenerates both notebooks from one source
├── requirements.txt               # pip dependencies
├── environment.yml                # conda dependencies
└── README.md
```

## Setup

Pick **one** of the following.

### Option A — venv + pip

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Option B — conda

```bash
conda env create -f environment.yml
conda activate pandas-tutorial-q3-2026
```

## Running the lab

```bash
jupyter lab            # or: jupyter notebook
```

Then open `notebooks/session1_participant.ipynb`. The notebook loads the data
with a relative path (`../data/messy_sales.csv`), so **run Jupyter from the
project root** (or keep the folder structure intact).

- **Participants** work in `session1_participant.ipynb` — demonstration cells
  are complete; exercise cells contain a stub for you to fill in.
- **Instructors** use `session1_instructor.ipynb` for the worked solutions.

## About the dataset

`data/messy_sales.csv` is intentionally messy — that's the teaching material.
It contains missing values (`city`, `discount`, `customer_name`), exact
duplicate rows and duplicate `order_id`s, inconsistent city and status spellings
(`Seoul`/`seoul`/`SEOUL`), dates stored as text in mixed formats, prices with
`$`/commas/junk, and zero or negative quantities.

## Regenerating materials

Both the dataset and the notebooks are generated from scripts, so they're easy
to tweak and keep consistent. The dataset uses a fixed random seed, so
regenerating it is reproducible.

```bash
python generate_dataset.py     # rewrites data/messy_sales.csv
python build_notebooks.py      # rewrites both notebooks (without outputs)
```

> Note: `build_notebooks.py` writes notebooks **without** executed outputs. To
> ship the instructor notebook with outputs, execute it afterwards:
>
> ```bash
> cd notebooks
> jupyter nbconvert --to notebook --execute --inplace session1_instructor.ipynb
> ```
