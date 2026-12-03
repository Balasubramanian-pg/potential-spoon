"""
Creates a folder/notebook scaffold in an existing GitHub repo using the GitHub REST API.

- No git clone (pure HTTP calls via `requests`)
- No config/.env files — token is entered at runtime (not stored, not printed)
- Idempotent-ish: if a file already exists, it fetches its `sha` and updates it
  instead of failing (safe to re-run)

Usage:
    python create_airflow_repo_structure.py

You'll be prompted for:
    - GitHub Personal Access Token (needs 'repo' scope for private repos,
      or 'public_repo' for public ones)
    - Target branch (default: main)
"""

import base64
import getpass
import sys
import time

import requests

# ---------------------------------------------------------------------------
# Repo config
# ---------------------------------------------------------------------------
OWNER = "Balasubramanian-pg"
REPO = "Airflow"
API_ROOT = f"https://api.github.com/repos/{OWNER}/{REPO}/contents"

# ---------------------------------------------------------------------------
# Structure derived from the topic outline
# Each entry: (folder_path, [list of subtopic bullet strings for the notebook])
# ---------------------------------------------------------------------------
STRUCTURE = {
    "1 Core Airflow Foundations/1.1 TaskFlow API and Decorators": [
        "@dag decorator implementation and configuration",
        "@task decorator for Python functions",
        "Python-native data passing mechanisms (automatic XCom handling)",
        "Minimizing traditional operator boilerplate",
    ],
    "1 Core Airflow Foundations/1.2 DAG Structure and Dependencies": [
        "DAG instantiation and default arguments (default_args)",
        "Structuring linear and branching execution flows",
        "Bitwise shift operators (>> and <<) for task linking",
        "Task groups for logical organization",
    ],
    "1 Core Airflow Foundations/1.3 Schedules and Timezones": [
        "Cron expressions and preset intervals (e.g., @daily, @hourly)",
        "Understanding data intervals versus execution dates",
        "Proper configuration of start_date",
        "Managing the catchup=False setting for production workflows",
    ],
    "1 Core Airflow Foundations/1.4 Essential Operators": [
        "PythonOperator for custom Python logic (pre-TaskFlow legacy/hybrid use)",
        "BashOperator for shell scripts and CLI commands",
        "EmptyOperator (formerly DummyOperator) for flow control and visual grouping",
    ],
    "2 Essential Operational Habits/2.1 Connections and Hooks": [
        "Abstracting credentials securely via the Airflow UI or secret backends",
        "Using Hooks to interface with external systems (Postgres, Snowflake, AWS S3)",
        "Managing connection URIs and extra JSON fields",
    ],
    "2 Essential Operational Habits/2.2 Idempotency and Retries": [
        "Designing pipelines to produce identical results across multiple re-runs",
        "Configuring built-in task parameters (retries, retry_delay)",
        "Implementing failure callbacks for alerting and monitoring",
    ],
    "2 Essential Operational Habits/2.3 XComs": [
        "Pushing and pulling small metadata or parameter payloads between tasks",
        "Automatic TaskFlow XCom handling versus explicit xcom_push/xcom_pull",
        "Best practices for keeping heavy data payloads in external storage rather than XComs",
