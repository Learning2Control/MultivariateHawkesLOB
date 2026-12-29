# multivariate_hawkes_lob

This repository provides tools for collecting Bitfinex limit order book (LOB) data, converting recordings into Pandas DataFrames, and training and simulating multivariate Hawkes processes.

## Requirements

Install Conda or Miniconda: https://docs.conda.io/projects/conda/en/latest/user-guide/install/

## Setup

From the repository root, create the two environments:

```bash
conda env create -f environment_bitfinex_api.yml
conda env create -f environment_hawkes.yml
```

## Usage

Run the following commands from the repository root. Data and configuration paths are defined in `src/constants.py`. The default trading pair is `BTC_USD`; when using another pair, keep the Bitfinex symbol, `--pair`, and the pair in `conf/conf_training/training_conf.yml` consistent.

### Preliminary information: simulation starting timestamps

After collecting and converting the data in step A, and before training in step B, manually create the CSV file `start_simulations_sequential_first50.csv` inside `data/orderbook_changes/<pair>/`. The converter does not generate this file.

The CSV must have two columns:

- `timestamp`: the integer recording identifier in the corresponding filename `orderbook_changes_<timestamp>.tsv` (or `orderbook_changes_<timestamp>_interrupted.tsv`). The identifier comes from the recording filename, not necessarily its first event timestamp.
- `timestamp_density`: the simulation starting time in Unix seconds, also defining the end of the training window. The `Timestamp` column in the converted TSV is in milliseconds; divide by 1000 to obtain seconds.

For example, for a recording named `orderbook_changes_1704074400000.tsv`:

```csv
timestamp,timestamp_density
1704074400000,1704069000
1704074400000,1704070800
```

These are illustrative values only. Inspect the actual TSV timestamps to choose valid periods. Multiple simulation starting times can refer to the same recording. For a simulation start `t`, ensure the recording contains the full preceding training window of length `T` (configured in `training_conf.yml`), any required simulation warm-up, and the subsequent evaluation window. Do not select periods crossing interruptions in data collection. The filename is historical; the code does not enforce a limit of 50 rows.

The expected layout for BTC/USD is:

```text
data/
  raw_lob_data/
    BTC_USD/
      data_<timestamp>.json
  orderbook_changes/
    BTC_USD/
      orderbook_changes_<timestamp>.tsv
      start_simulations_sequential_first50.csv
  trained_params/
  simulations/
```

The converter ignores the timestamps CSV when checking which recordings have already been converted, so it can remain in place during subsequent conversions.

### A) Collect Limit Order Book data

```bash
conda activate bitfinex_api
python -m script.collect_lob_data --symbol tBTCUSD --pair BTC_USD
```

After recording files have been saved, convert them:

```bash
python -m script.convert_lob_data --pair BTC_USD
```

Create the timestamps CSV as explained above. For existing raw JSON recordings, place them in `data/raw_lob_data/<pair>/` before converting, or place already converted TSV files directly in `data/orderbook_changes/<pair>/`.

### B) Train Multivariate Hawkes Processes

Check `conf/conf_training/training_conf.yml`, the model configuration, and the timestamps CSV before running:

```bash
conda activate hawkes
python -m script.train_multivariate_hawkes_with_greedy_b_all_training_periods_bi
```

The training script writes the estimated parameters to `data/trained_params/`.

### C) Simulate events

The prediction script requires a configuration database TSV as a positional argument. Use a database compatible with the prediction model and event configuration:

```bash
conda activate hawkes
python -m script.predict_mid_price_events path/to/configuration_db.tsv
```

Simulation results are written to `data/simulations/`. The prediction implementation and its model compatibility are unchanged by this directory update.
