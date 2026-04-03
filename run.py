import argparse
import yaml
import pandas as pd
import numpy as np
import json
import logging
import time
import sys
import os
from typing import Dict
from config_schema import ConfigSchema



# CONFIG VALIDATION

def load_config(path: str) -> Dict:
    if not os.path.exists(path):
        raise ValueError("Config file not found")

    try:
        with open(path, "r") as f:
            config = yaml.safe_load(f)

        # Validate strictly via Pydantic
        validated_config = ConfigSchema(**config)
        if hasattr(validated_config, "model_dump"):
            return validated_config.model_dump()
        return validated_config.dict()

    except yaml.YAMLError:
        raise ValueError("Invalid YAML format")
    except Exception as e:
        raise ValueError(f"Invalid config: {str(e)}")


# DATA VALIDATION

def load_data(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        raise ValueError("Input file not found")

    try:
        import csv
        df = pd.read_csv(path, quoting=csv.QUOTE_NONE)
        df.columns = df.columns.str.strip('"')

        if df.empty:
            raise ValueError("CSV is empty")

        if "close" not in df.columns:
            raise ValueError("Missing required column: close")

        # Convert to numeric safely
        df["close"] = pd.to_numeric(df["close"], errors="coerce")

        # Remove invalid values
        df = df.replace([np.inf, -np.inf], np.nan)

        if df["close"].isna().all():
            raise ValueError("All values in 'close' are invalid")

        return df

    except pd.errors.ParserError:
        raise ValueError("Invalid CSV format")
    except Exception as e:
        raise ValueError(str(e))


# FEATURE ENGINEERING

def compute_rolling_mean(df: pd.DataFrame, window: int) -> pd.DataFrame:
    if window > len(df):
        raise ValueError("Window size greater than dataset length")

    df["rolling_mean"] = df["close"].rolling(window=window).mean()
    return df



# SIGNAL GENERATION

def generate_signal(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        raise ValueError("No valid rows")

    df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

    return df



# METRICS

def compute_metrics(df: pd.DataFrame, latency_ms: int, config: Dict) -> Dict:
    if len(df) == 0:
        raise ValueError("No rows to compute metrics")

    signal_rate = df["signal"].mean()

    if np.isnan(signal_rate):
        raise ValueError("Signal rate computation failed")

    return {
        "version": config["version"],
        "rows_processed": int(len(df)),
        "metric": "signal_rate",
        "value": round(float(signal_rate), 4),
        "latency_ms": latency_ms,
        "seed": config["seed"],
        "status": "success"
    }



# OUTPUT WRITER (SAFE)

def write_json(path: str, data: Dict):
    try:
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"CRITICAL: Failed to write output file: {str(e)}")



# LOGGER SETUP

def setup_logger(log_file: str):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )



# MAIN PIPELINE

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()

    setup_logger(args.log_file)
    start_time = time.time()

    try:
        logging.info("===== JOB STARTED =====")

        # CONFIG
        config = load_config(args.config)
        logging.info(f"Config validated: {config}")

        np.random.seed(config["seed"])

        # DATA
        df = load_data(args.input)
        logging.info(f"Raw rows loaded: {len(df)}")

        # PROCESSING
        df = compute_rolling_mean(df, config["window"])
        logging.info("Rolling mean computed")

        df = generate_signal(df)
        logging.info(f"Valid rows after processing: {len(df)}")

        # METRICS
        latency_ms = int((time.time() - start_time) * 1000)
        metrics = compute_metrics(df, latency_ms, config)

        write_json(args.output, metrics)

        logging.info(f"Metrics computed: {metrics}")
        logging.info("===== JOB SUCCESS =====")

        print(json.dumps(metrics, indent=4))
        sys.exit(0)

    except Exception as e:
        latency_ms = int((time.time() - start_time) * 1000)

        error_output = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        write_json(args.output, error_output)

        logging.error(f"ERROR: {str(e)}")
        logging.info("===== JOB FAILED =====")

        print(json.dumps(error_output, indent=4))
        sys.exit(1)


if __name__ == "__main__":
    main()