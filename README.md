# Pandas Data Manipulation – Week 1 Day 2

## Project overview
This practical demonstrates data loading, inspection, filtering, grouping,
merging, pivot tables, data cleaning, and exporting with Python Pandas.

> **Dataset note:** The included CSV files contain small illustrative sample
> records for practicing the required operations. Replace
> `data/indian_population.csv` with a real Indian dataset before making your
> final internship submission if your mentor specifically requires real data.
> Keep the required column names (`State`, `District`, `Year`, `Population`,
> `Gender`) or update `main.py` to match your chosen dataset.

## Technologies
- Python
- Pandas
- NumPy
- PyArrow

## Project structure
```text
pandas-data-manipulation-day2/
├── data/
│   ├── indian_population.csv
│   └── state_info.csv
├── output/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and run

### 1. Create and activate a virtual environment
Windows Git Bash:
```bash
python -m venv venv
source venv/Scripts/activate
```

Windows Command Prompt:
```cmd
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the practical
```bash
python main.py
```

The script prints the dataset shape, data types, first 10 rows, filtered
records, groupby summaries, merged data, pivot table, and CSV/Parquet file
sizes. It creates these files in `output/`:
- `cleaned_population.csv`
- `cleaned_population.parquet`

## Operations demonstrated
1. `read_csv()`, `head()`, `shape`, `dtypes`, and `info()`
2. Filtering rows using a Boolean condition
3. `groupby()` with `sum()` and `mean()`
4. `merge()` using the common `State` column
5. `pivot_table()` to summarize population by state and year
6. `drop_duplicates()`, `dropna()`, and `reset_index()`
7. `to_csv()` and `to_parquet()`
8. `os.path.getsize()` to compare exported file sizes

## Git commit
Required commit message:
```text
feat: pandas data manipulation — filter/groupby/merge
```
