# Pandas Tutorial — Q3 2026

Hands-on teaching materials for a series of **1-hour guided labs** on practical
Pandas. Session 1 takes a messy sales dataset from raw export to analysis-ready;
Session 2 uses the cleaned result for precise selection and group-level analysis.

Audience: participants who already know basic Python and Pandas, so the pace is
brisk and problem-focused.

## Course plan

| Class | Notebook | Covers |
|---|---|---|
| 1 | `session1_*` sections 3–10, then `session1_practice_*` as homework | inspection, filtering, cleaning text, missing values |
| 2 | `lesson2_duplicates_types_columns_*` | duplicates, text → numbers/dates, `\|` and `~`, new columns |
| 3 | `lesson3_loc_iloc_groupby_*` | the index, `.loc`, `.iloc`, first `groupby` |
| 4 | `lesson4_agg_transform_*` | grouping by several columns, `.agg()`, `.transform()` |
| 5 | `agg_transform_practice_20min_*`, then `lesson5_joins_append_*` Part A | practice; inner, left, right and outer joins |
| 6 | `lesson5_joins_append_*` Part B | cross joins, repeated keys, appending with `concat` |

**Short on time?** `quick_practice_15min_*` is a five-task practice on a small
cinema dataset (`data/cinema_bookings.csv`). It covers inspection, cleaning
text, missing values and duplicates, so use it any time after Lesson 2, Unit 2.

**In-class activity for Lesson 3:** `lesson3_activity_*` is a 20–25 minute pair
activity on a clean coffee shop dataset (`data/coffee_shop_orders.csv`).
Students use `.iloc`, `.loc` and `groupby` to find a broken till, and fix three
deliberate bugs on the way. Use it after Lesson 3, Unit 6.

**Practice for Lesson 4:** `agg_transform_practice_20min_*` has five tasks on a
clean taxi dataset (`data/taxi_rides.csv`). Students find rides that are strange
for their own car class. Use it to open the joins class.

**Joins and append:** Lesson 5 uses tiny tables (`data/shop/`), so students can
check every result by eye. The same order without a customer and the same two
customers without an order appear in all four main joins.

### The unit format (lessons 2–5)

Each lesson is a series of small **units**, and each unit teaches **one**
idea. It opens with **What goes wrong?**, a deliberate mistake that gives a real
error or a believable wrong number, and then has three steps:

1. **Example:** the fix, with the reasoning and code shown in full.
2. **Instructor writes:** a similar problem the instructor codes live while
   students type along. Blank in the participant notebook.
3. **Your turn:** a third variation the students write themselves.

Steps 2 and 3 only use what the example showed, and each step uses a
different column or angle, so students transfer the idea instead of copying
it. Each lesson ends with one short "putting it together" task. Sample cells
never depend on steps 2 and 3, so the participant notebooks run from top to
bottom even when those cells are left blank. Cells that are meant to
fail are tagged `raises-exception`, so "Run All" continues past them.

Lessons 2–4 replace the second half of Session 1 and all of Session 2. The
original `session1_*` and `session2_*` notebooks below are kept for reference.

## Session 1 — Exploration & Cleaning

Teaching pattern used throughout: **demonstrate → participants code a similar
problem → review together.** Roughly half the hour is participants coding.

Topics: inspection · selection & filtering · cleaning text · missing values &
duplicates · data types & invalid values · derived columns · `groupby`.

### Session 1 practice exercise

`session1_practice_*.ipynb` is a single end-to-end exercise on a **new
dataset** (`data/food_delivery_orders.csv`, food-delivery orders across five
Uzbek cities). It reuses Session 1 **sections 3–10 only**: inspection,
selecting & filtering, cleaning text (including mapping alternative spellings)
and missing values. It uses no technique introduced later (no de-duplication,
type conversion, derived columns or `groupby`), so it works as homework or as
a second lab after the first half of Session 1.

Participants answer a manager's question on the raw data, clean it, and answer
again: the raw filter finds 2 of the 19 matching orders. The missing-values task
shows why a missing `rating` must stay `NaN` (average 3.95) instead of being
filled with 0 (average 2.88). Built-in check cells let participants verify their
cleaning.

## Session 2 — Selection & Group-Level Analysis

Continues with the cleaned orders from Session 1, so participants already know
what one row represents.

Topics: `.loc[]` · `.iloc[]` · labels vs positions · `groupby()` on one and
several columns · named aggregation with `.agg()` · `.transform()`.

The idea the session is built around:

> `loc` and `iloc` help us **choose** data. `groupby` helps us **summarise**
> groups. `transform` brings group-level information **back to every original
> row**.

## Repository layout

```
pandas_tutorial_q3_2026/
├── data/
│   ├── messy_sales.csv            # generated dataset (~420 rows), session 1
│   ├── food_delivery_orders.csv   # generated dataset (300 rows), session 1 practice
│   ├── coffee_shop_orders.csv     # generated dataset (150 rows), lesson 3 activity
│   ├── taxi_rides.csv             # generated dataset (120 rows), agg/transform practice
│   ├── shop/                      # 13 tiny tables, lesson 5
│   └── cleaned_orders.csv         # session 1's output (252 rows), session 2
├── notebooks/
│   ├── session1_participant.ipynb # hand this out — exercises are blank
│   ├── session1_instructor.ipynb  # solutions filled in, with outputs
│   ├── session1_practice_participant.ipynb  # practice exercise, sections 3–10
│   ├── session1_practice_instructor.ipynb   # its solutions, with outputs
│   ├── session2_participant.ipynb
│   ├── session2_instructor.ipynb
│   ├── lesson2_duplicates_types_columns_{participant,instructor}.ipynb
│   ├── lesson3_loc_iloc_groupby_{participant,instructor}.ipynb
│   ├── lesson3_activity_{participant,instructor}.ipynb
│   ├── lesson4_agg_transform_{participant,instructor}.ipynb
│   ├── agg_transform_practice_20min_{participant,instructor}.ipynb
│   ├── lesson5_joins_append_{participant,instructor}.ipynb
│   └── quick_practice_15min_{participant,instructor}.ipynb
├── generate_dataset.py            # regenerates data/messy_sales.csv (seeded)
├── generate_practice_dataset.py   # regenerates data/food_delivery_orders.csv (seeded)
├── make_cleaned_dataset.py        # replays session 1 -> data/cleaned_orders.csv
├── build_notebooks.py             # regenerates the session 1 notebooks
├── build_session1_practice.py     # regenerates the session 1 practice notebooks
├── build_session2.py              # regenerates the session 2 notebooks
├── build_lesson2.py               # regenerates the lesson 2 notebooks
├── build_lesson3.py               # regenerates the lesson 3 notebooks
├── generate_activity_dataset.py   # regenerates data/coffee_shop_orders.csv (seeded)
├── build_lesson3_activity.py      # regenerates the lesson 3 activity notebooks
├── build_lesson4.py               # regenerates the lesson 4 notebooks
├── generate_taxi_dataset.py       # regenerates data/taxi_rides.csv (seeded)
├── build_agg_transform_practice.py # regenerates the agg/transform practice
├── make_shop_dataset.py           # rewrites data/shop/*.csv
├── build_lesson5.py               # regenerates the lesson 5 notebooks
├── nb_helpers.py                  # shared notebook-building helpers (incl. unit())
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

Then open the participant notebook for the session you're running. Notebooks
load their data with a relative path (`../data/...`), so **run Jupyter from the
project root** (or keep the folder structure intact).

- **Participants** work in `sessionN_participant.ipynb` — demonstration cells
  are complete; exercise cells contain a stub for you to fill in.
- **Instructors** use `sessionN_instructor.ipynb` for the worked solutions.

## About the dataset

`data/messy_sales.csv` is intentionally messy — that's the teaching material.
It contains missing values (`city`, `discount`, `customer_name`), exact
duplicate rows and duplicate `order_id`s, inconsistent city and status spellings
(`Seoul`/`seoul`/`SEOUL`), dates stored as text in mixed formats, prices with
`$`/commas/junk, and zero or negative quantities.

`data/cleaned_orders.csv` is what Session 1 produces: text normalised, missing
values filled, exact duplicates removed, dates and prices converted, and
`gross_total` / `net_total` derived. Session 1 only *flags* rows with unusable
dates, prices or quantities; `make_cleaned_dataset.py` drops them, since Session
2 averages and divides `net_total`. That leaves **252 of the original 420 rows**.

## Regenerating materials

Both the dataset and the notebooks are generated from scripts, so they're easy
to tweak and keep consistent. The dataset uses a fixed random seed, so
regenerating it is reproducible.

```bash
python generate_dataset.py      # rewrites data/messy_sales.csv
python make_cleaned_dataset.py  # rewrites data/cleaned_orders.csv
python build_notebooks.py       # rewrites the session 1 notebooks
python build_session2.py        # rewrites the session 2 notebooks

python generate_practice_dataset.py  # rewrites data/food_delivery_orders.csv
python build_session1_practice.py    # rewrites the session 1 practice notebooks

python generate_quick_practice_dataset.py  # rewrites data/cinema_bookings.csv
python build_quick_practice.py             # rewrites the 15-minute practice

python build_lesson2.py    # rewrites the lesson 2 notebooks
python build_lesson3.py    # rewrites the lesson 3 notebooks
python build_lesson4.py    # rewrites the lesson 4 notebooks

python generate_activity_dataset.py  # rewrites data/coffee_shop_orders.csv
python build_lesson3_activity.py     # rewrites the lesson 3 activity

python generate_taxi_dataset.py         # rewrites data/taxi_rides.csv
python build_agg_transform_practice.py  # rewrites the 20-minute practice
python make_shop_dataset.py             # rewrites data/shop/*.csv
python build_lesson5.py                 # rewrites the lesson 5 notebooks
```

Run them in that order — each step consumes the previous step's output.

> Note: the build scripts write notebooks **without** executed outputs, and
> overwrite any outputs already saved in them. To ship an instructor notebook
> with outputs, execute it afterwards:
>
> ```bash
> cd notebooks
> jupyter nbconvert --to notebook --execute --inplace session2_instructor.ipynb
> ```
