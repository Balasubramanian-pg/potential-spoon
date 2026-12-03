import json
import base64
import time
import urllib.request
import urllib.parse  # Added for URL encoding

# Configuration
REPO_OWNER = "Balasubramanian-pg"
REPO_NAME = "COF-CO3"
BRANCH = "main"

def create_github_file(path, content, token):
    """Uses the GitHub API to create or update a file with URL encoding."""
    
    # URL encode the path (converts spaces to %20) but keeps the / slashes
    encoded_path = urllib.parse.quote(path, safe='/')
    
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{encoded_path}"
    
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json"
    }
    
    # Prepare the payload
    message = f"Create {path}"
    encoded_content = base64.b64encode(content.encode("utf-8")).decode("utf-8")
    
    data = {
        "message": message,
        "content": encoded_content,
        "branch": BRANCH
    }

    req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers, method="PUT")
    
    try:
        with urllib.request.urlopen(req) as response:
            if response.status in [201, 200]:
                print(f"Successfully created: {path}")
    except urllib.error.HTTPError as e:
        error_msg = e.read().decode()
        print(f"Failed to create {path}: {e.code} - {error_msg}")
    except Exception as e:
        print(f"Unexpected error for {path}: {e}")

def main():
    token = input("Please enter your GitHub API Token: ").strip()
    if not token:
        print("Token is required.")
        return

    # Structure Definition
    structure = {
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.1 Snowflake Architecture": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.1 Snowflake Architecture/Architecture Layers": [
            "Cloud Services Layer.md", "Compute Layer.md", "Database Storage Layer.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.1 Snowflake Architecture/Snowflake Editions": [
            "Compare and Contrast Snowflake Editions.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.2 Snowflake Interfaces and Tools": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.2 Snowflake Interfaces and Tools/Interfaces": [
            "Snowsight.md", "Snowflake CLI.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.2 Snowflake Interfaces and Tools/Development Tools": [
            "IDE Integrations Visual Studio Code.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.3 Snowflake Object Hierarchy and Types": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.3 Snowflake Object Hierarchy and Types/Account Objects": [
            "Organization and Account Objects.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.3 Snowflake Object Hierarchy and Types/Database Objects": [
            "Stages and File Formats.md", "Tables and Views.md", "UDFs and Stored Procedures.md", "Pipes and ML Models and Applications.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.3 Snowflake Object Hierarchy and Types/Session and Context": [
            "Session and Context Variables.md", "Parameter Hierarchy and Precedence.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.4 Virtual Warehouses": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.4 Virtual Warehouses/Warehouse Types": [
            "Snowpark Optimized.md", "Standard Gen 1 and Gen 2.md", "Default Warehouse for Notebooks.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.4 Virtual Warehouses/Scaling and Configuration": [
            "Scaling Policies.md", "Configurations Based on Use Cases.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.4 Virtual Warehouses/Best Practices": [
            "Sizing and Scaling.md", "Auto Suspend and Workloads.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.5 Snowflake Storage Concepts": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Ar