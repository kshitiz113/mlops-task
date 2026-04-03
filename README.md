# 🚀 MLOps Signal Pipeline — Production-Ready Batch Job

A **reproducible, observable, and deployment-ready** Python pipeline that computes rolling statistics and generates trading signals from OHLCV data.

> ⚡ Designed to simulate real-world ML engineering pipelines used in trading systems.

---

# 🧠 Key Highlights

* ✅ **Deterministic Execution** — Seed-controlled reproducibility
* 📊 **Structured Metrics Output** — Machine-readable JSON
* 🪵 **Production Logging** — Detailed, structured logs
* 🛡️ **Robust Validation** — Handles real-world data issues
* 🐳 **Dockerized** — One-command execution
* 🧪 **Tested** — Unit tests with `pytest`
* 🔁 **CI/CD Ready** — GitHub Actions integration
* 🔐 **Data Fingerprinting** — Ensures reproducibility integrity

---

# ⚙️ Pipeline Overview

```text
Config → Data Validation → Feature Engineering → Signal Generation → Metrics → Logging
```

### Processing Steps

1. Load and validate configuration (`config.yaml`)
2. Load dataset (`data.csv`)
3. Compute rolling mean on `close`
4. Generate signal:

   * `1` → close > rolling mean
   * `0` → otherwise
5. Compute metrics:

   * rows processed
   * signal rate
   * latency
6. Write structured output (`metrics.json`)
7. Log execution (`run.log`)

---

# 📂 Project Structure

```text
mlops-task/
│
├── run.py
├── config.yaml
├── data.csv
├── config_schema.py
├── requirements.txt
├── Dockerfile
├── README.md
├── metrics.json
├── run.log
├── tests/
│   └── test_pipeline.py
├── .github/workflows/test.yml
└── Makefile
```

---

# 🚀 Local Execution

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Pipeline

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

### 3. Run Tests

```bash
PYTHONPATH=. pytest
```

---

# 🐳 Docker Execution

### Build Image

```bash
docker build -t mlops-task .
```

### Run Container

```bash
docker run --rm mlops-task
```

✔ Outputs metrics JSON to console
✔ Generates `metrics.json` and `run.log`
✔ Exit code:

* `0` → success
* non-zero → failure

---

# 📊 Example Output

### ✅ Success

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4989,
    "latency_ms": 40,
    "seed": 42,
    "status": "success"
}
```

### ❌ Error

```json
{
    "version": "v1",
    "status": "error",
    "error_message": "Missing required column: close"
}
```

---

# 🪵 Logging Example

```json
{"time":"2026-04-03 12:00:00","level":"INFO","msg":"Rolling mean computed"}
```

Logs include:

* Job lifecycle (start/end)
* Config validation
* Data loading
* Processing steps
* Metrics summary
* Errors (if any)

---

# 🛡️ Edge Case Handling

This pipeline is built for **real-world robustness**:

* Missing / corrupt CSV
* Missing `close` column
* Non-numeric / NaN / infinite values
* Invalid configuration
* Window > dataset size
* Empty dataset

✔ Always produces `metrics.json` — even on failure

---

# 🔐 Reproducibility

* Seed-controlled execution
* Deterministic outputs
* Data fingerprinting for integrity tracking

---

# 🧪 Testing

Run:

```bash
pytest
```

Ensures:

* Signal correctness
* Pipeline stability

---

# ⚙️ CI/CD

Automated testing via GitHub Actions on every push.

---

# 💡 Design Philosophy

This project was built with a **production-first mindset**:

* Modular architecture
* Fail-safe execution
* Observability-first logging
* Clean separation of concerns

---

# 🎯 Why This Stands Out

Unlike basic implementations, this solution:

* Treats the task as a **production pipeline**, not a script
* Handles **real-world data issues**
* Implements **engineering best practices (validation, logging, CI/CD)**
* Ensures **reproducibility and reliability**

---

# 🧠 Author Note

> This project reflects how real-world ML systems are built — focusing not just on correctness, but on reliability, observability, and deployment readiness.

---

# 📌 Commands Summary

```bash
# Run locally
make run

# Run tests
make test

# Docker
make docker-build
make docker-run
```

---


