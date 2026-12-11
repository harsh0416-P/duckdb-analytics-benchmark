# DuckDB Analytics Benchmark

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![DuckDB](https://img.shields.io/badge/DuckDB-2.0.1-FFF000?logo=duckdb)
![Pandas](https://img.shields.io/badge/Pandas-3.1.2-150458?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-2.4.6-013243?logo=numpy)
![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)
![Status](https://img.shields.io/badge/Status-Validated-brightgreen)

## Overview

A high-performance analytical benchmarking project comparing
DuckDB and Pandas for structured data processing, SQL aggregation,
query optimization and result caching.

The platform uses reproducible synthetic real estate datasets
to evaluate analytical performance and verify result accuracy.

## Key Features

- In-memory DuckDB analytical engine
- Pandas vs DuckDB performance benchmarking
- Reproducible 100,000-row synthetic dataset
- Five analytical SQL queries
- LRU query-result caching
- Cache isolation validation
- Cross-engine result verification
- Automated CSV report generation
- Modular project architecture
- Pinned Python dependencies

## Benchmark Results

Dataset size: 100,000 records

Each operation was measured over 10 iterations.

| Analytical Query | Pandas (ms) | DuckDB (ms) | Speedup |
|---|---:|---:|---:|
| City Aggregation | 22.0662 | 6.2862 | 3.51x |
| Property Aggregation | 18.6794 | 13.0367 | 1.43x |
| Transaction Aggregation | 17.5207 | 8.0506 | 2.18x |

### Performance Highlights

- Maximum observed speedup: 3.51x
- City aggregation execution time reduced by 71.5%
- Property aggregation execution time reduced by 30.2%
- Transaction aggregation execution time reduced by 54.1%
- All three cross-engine correctness tests passed

These results represent one local benchmark run and may vary
depending on hardware, software versions and workload.

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Data Generator] --> B[CSV Datasets]
    B --> C[Pandas Engine]
    B --> D[DuckDB Engine]
    D --> E[SQL Analytics]
    D --> F[LRU Query Cache]
    C --> G[Performance Benchmark]
    D --> G
    C --> H[Correctness Validation]
    D --> H
    E --> I[CSV Reports]
    G --> I
    F --> J[Cache Validation]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| DuckDB | In-memory analytical SQL engine |
| Pandas | Data processing and benchmark comparison |
| NumPy | Synthetic dataset generation |
| functools.lru_cache | Query-result caching |
| pathlib | Portable file management |
| time.perf_counter | Execution time measurement |
| Git | Version control |

## Project Structure

```text
duckdb-analytics-benchmark/
|
|-- src/
|   |-- analytics_queries.py
|   |-- benchmark.py
|   |-- duckdb_engine.py
|   |-- run_100k_analysis.py
|   |-- run_analysis.py
|
|-- scripts/
|   |-- generate_benchmark_data.py
|
|-- tests/
|   |-- test_accuracy.py
|   |-- test_cache.py
|
|-- data/                  # Generated locally
|-- outputs/               # Generated locally
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Dataset Overview

| Dataset | Records | Columns |
|---|---:|---:|
| Baseline Dataset | 600 | 8 |
| Benchmark Dataset | 100,000 | 8 |

Both datasets contain zero missing values and zero duplicate
listing IDs in the validated generation run.

### Dataset Schema

| Column | Description |
|---|---|
| listing_id | Unique property identifier |
| city | Property location |
| type | Property category |
| area_sqft | Property area in square feet |
| total_price_lakh | Property price in INR lakhs |
| transaction_type | New sale or resale |
| sold | Binary sale indicator |
| days_on_market | Property listing duration |

The datasets are synthetic and generated using a fixed random seed.

## Analytical Queries

### 1. City Analysis

- Total property listings
- Average property price
- Median property price

### 2. Property Type Analysis

- Listing count
- Average property area
- Average property price

### 3. Transaction Analysis

- Total transactions by type
- Average transaction price

### 4. Sales Performance

- Total property listings
- Number of properties sold
- Sales conversion rate

### 5. Market Duration Analysis

- Average days on market
- Minimum and maximum listing duration
- Listing count by property type

## Query Caching

The analytical engine implements LRU query-result caching
with a tested cache capacity of 10 entries.

### Cache Validation

| Operation | Result |
|---|---|
| Initial query cache miss | Passed |
| Repeated query cache hit | Passed |
| Cached DataFrame isolation | Passed |
| Cache statistics validation | Passed |

Returned DataFrame modifications do not alter the cached result
in the tested scenario.

## Installation

### Clone Repository

```bash
git clone https://github.com/harsh0416-P/duckdb-analytics-benchmark.git
cd duckdb-analytics-benchmark
```

### Create Virtual Environment

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

## Usage

### Generate Synthetic Datasets

```bash
python scripts/generate_benchmark_data.py
```

### Execute Baseline Analytics

```bash
python src/run_analysis.py
```

### Execute 100K Analytics

```bash
python src/run_100k_analysis.py
```

### Run Performance Benchmark

```bash
python src/benchmark.py
```

### Validate Query Accuracy

```bash
python tests/test_accuracy.py
```

### Validate Query Caching

```bash
python tests/test_cache.py
```

## Generated Outputs

The validated execution generated 11 CSV reports, including:

- City analysis
- Property type analysis
- Transaction analysis
- Sales performance
- Market duration analysis
- Corresponding 100K dataset reports
- Pandas vs DuckDB benchmark results

Reports are generated locally in the outputs directory.

## Testing and Validation

| Test | Status |
|---|---|
| Python syntax validation | Passed |
| Dependency consistency | Passed |
| Synthetic dataset generation | Passed |
| Missing value validation | Passed |
| Duplicate ID validation | Passed |
| Baseline analytical reports | Generated |
| 100K analytical reports | Generated |
| City aggregation correctness | Passed |
| Property aggregation correctness | Passed |
| Transaction aggregation correctness | Passed |
| Cache hit and miss validation | Passed |
| Cache isolation | Passed |
| Performance benchmark | Completed |

## Limitations

- All datasets are synthetic.
- Benchmark results are hardware and workload dependent.
- Timings measure analytical operations after data loading.
- Results do not establish universal DuckDB superiority.
- Cross-engine correctness testing covers the three benchmark queries.
- Concurrent workloads and larger datasets remain untested.
- Production deployment is outside the current project scope.

## Future Enhancements

- Million-row and ten-million-row benchmarks
- DuckDB vs Polars comparison
- Memory consumption benchmarking
- Parquet and Arrow integration
- Cold-cache and warm-cache comparisons
- Statistical benchmark analysis
- Interactive performance dashboard
- Automated CI/CD testing

## Skills Demonstrated

- SQL Analytics
- Query Optimization
- Performance Engineering
- Data Engineering
- Analytical Database Systems
- Python Programming
- Query Caching
- Software Testing
- Reproducible Benchmarking
- Technical Documentation

## Author

**Harsh Sanchaniya**

M.Sc. Data Science | Aspiring AI Engineer

- GitHub: https://github.com/harsh0416-P
- LinkedIn: https://www.linkedin.com/in/harsh-sanchaniya-10310b3a2/
- Portfolio: https://harsh-portfolio-sigma-bay.vercel.app/

---

Built as a data engineering and analytical performance portfolio project.
