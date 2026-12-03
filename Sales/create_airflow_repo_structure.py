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
                "metadata": {},
                "source": [f"# {title}\n", "\n", bullet_md],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [],
            },
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3.x"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def put_file(session: requests.Session, path: str, content_bytes: bytes, branch: str, message: str):
    url = f"{API_ROOT}/{path}"
    # Check if it already exists (need sha to update)
    sha = None
    resp = session.get(url, params={"ref": branch})
    if resp.status_code == 200:
        sha = resp.json().get("sha")
    elif resp.status_code not in (404,):
        print(f"  ! Unexpected GET status {resp.status_code} for {path}: {resp.text[:200]}")

    payload = {
        "message": message,
        "content": base64.b64encode(content_bytes).decode("utf-8"),
        "branch": branch,
    }
    if sha:
        payload["sha"] = sha

    put_resp = session.put(url, json=payload)
    if put_resp.status_code in (200, 201):
        action = "Updated" if sha else "Created"
        print(f"  ✓ {action}: {path}")
    else:
        print(f"  ✗ Failed ({put_resp.status_code}): {path}\n    {put_resp.text[:300]}")

    # Basic rate-limit courtesy
    time.sleep(0.3)


def main():
    print(f"Target repo: https://github.com/{OWNER}/{REPO}")
    token = getpass.getpass("GitHub Personal Access Token (input hidden): ").strip()
    if not token:
        print("No token entered. Aborting.")
        sys.exit(1)

    branch = input("Branch to commit to [main]: ").strip() or "main"

    session = requests.Session()
    session.headers.update(
        {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
    )

    # Sanity check: confirm repo is reachable with this token
    check = session.get(f"https://api.github.com/repos/{OWNER}/{REPO}")
    if check.status_code != 200:
        print(f"Cannot access repo (status {check.status_code}): {check.text[:300]}")
        sys.exit(1)

    print(f"\nCreating {len(STRUCTURE)} topic folders with notebooks + READMEs...\n")

    for folder, bullets in STRUCTURE.items():
        print(f"[{folder}]")

        # 1. notebook.ipynb
        nb = build_notebook(folder, bullets)
        import json as _json

        nb_bytes = _json.dumps(nb, indent=1).encode("utf-8")
        put_file(
            session,
            f"{folder}/notebook.ipynb",
            nb_bytes,
            branch,
            f"Add scaffold notebook for {folder}",
        )

        # 2. README.md so the folder has context even before the notebook is opened
        title = folder.split("/")[-1]
        readme_md = f"# {title}\n\n" + "\n".join(f"- {b}" for b in bullets) + "\n"
        put_file(
            session,
            f"{folder}/README.md",
            readme_md.encode("utf-8"),
            branch,
            f"Add README for {folder}",
        )

    print("\nDone.")


if __name__ == "__main__":
    main()