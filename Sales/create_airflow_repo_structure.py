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
    ],
    "2 Essential Operational Habits/2.4 UI Navigation and Debugging": [
        "Inspecting and troubleshooting task execution logs",
        "Clearing failed task states and managing downstream dependencies",
        "Triggering manual DAG runs with custom configuration payloads (conf)",
        "Monitoring run durations and graph states via the Grid/Graph views",
    ],
    "3 Advanced Production and Flow Control/3.1 Sensors and Deferrable Operators": [
        "Using standard sensors (e.g., S3KeySensor, HttpSensor) to wait for external conditions",
        "Poke mode versus reschedule mode for worker resource conservation",
        "Leveraging asynchronous Deferrable Operators to reduce memory/CPU overhead",
    ],
    "3 Advanced Production and Flow Control/3.2 Branching and Dynamic Flow": [
        "Implementing conditional logic using BranchPythonOperator or TaskFlow conditional returns",
        "Configuring complex trigger_rules (all_done, one_failed, none_failed_min_one_success)",
        "Generating tasks and DAGs dynamically at runtime based on external configs or data",
    ],
    "3 Advanced Production and Flow Control/3.3 Resource Management and Variables": [
        "Using Airflow Pools to throttle concurrent tasks and protect downstream database limits",
        "Managing global configurations securely with Airflow Variables or environment secrets",
        "Leveraging Jinja templating macros for dynamic parameters inside operators",
    ],
    "3 Advanced Production and Flow Control/3.4 Production Architecture and Testing": [
        "Role of core components (Scheduler, Metadata Database, Webserver, Workers/Executors)",
        "Writing unit tests for DAG structure and task logic using pytest",
        "Avoiding anti-patterns like heavy computation in top-level DAG parsing code",
    ],
    "4 Modern Ecosystem and Advanced Paradigms/4.1 Asset Driven Scheduling": [
        "Triggering DAGs based on dataset/asset updates (@asset / datasets) rather than rigid cron",
        "Using cross-DAG dependencies driven by external data changes instead of explicit sensors",
    ],
    "4 Modern Ecosystem and Advanced Paradigms/4.2 Human in the Loop": [
        "Implementing deferral states and conditional pauses for manual validation/data steward approvals",
        "Reviewing AI/LLM-generated task outputs before triggering downstream jobs",
    ],
    "4 Modern Ecosystem and Advanced Paradigms/4.3 DAG Versioning and Traceability": [
        "Execution-time snapshots tied to immutable structural code definitions",
        "Auditing, debugging, and reproducing historical runs safely against specific code versions",
    ],
    "4 Modern Ecosystem and Advanced Paradigms/4.4 CICD and Automated Pipeline Testing": [
        "Automated unit tests for structural integrity using pytest and DAG validation tests",
        "Integrating Git-based version control with CI for seamless deployment workflows",
    ],
}


def build_notebook(topic_folder: str, bullets: list) -> dict:
    """Return a minimal valid .ipynb JSON structure with a title + bullet list
    markdown cell and one empty code cell to start working in."""
    title = topic_folder.split("/")[-1]
    bullet_md = "\n".join(f"- {b}" for b in bullets)
    return {
        "cells": [
            {
                "cell_type": "markdown",
                "metada