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
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.5 Snowflake Storage Concepts/Storage Fundamentals": [
            "Micro Partitions.md", "Data Clustering.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.5 Snowflake Storage Concepts/Table Types": [
            "Permanent Temporary and Transient Tables.md", "Apache Iceberg and External Tables.md", "Dynamic Tables.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.5 Snowflake Storage Concepts/View Types": [
            "Standard Materialized and Secure Views.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.6 AI ML and Application Development Features": [],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.6 AI ML and Application Development Features/App Development": [
            "Snowflake Notebooks.md", "Streamlit in Snowflake.md", "Snowpark.md"
        ],
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/1.6 AI ML and Application Development Features/AI and ML Services": [
            "Snowflake Cortex.md", "Snowflake ML.md"
        ],
        
        "Domain 2.0 Account Management and Data Governance": [],
        "Domain 2.0 Account Management and Data Governance/2.1 Snowflake Security Model and Principles": [],
        "Domain 2.0 Account Management and Data Governance/2.1 Snowflake Security Model and Principles/Access Control": [
            "Role Based Access Control RBAC.md", "Discretionary Access Control DAC.md", "Securable Object Hierarchy.md"
        ],
        "Domain 2.0 Account Management and Data Governance/2.1 Snowflake Security Model and Principles/Authentication": [
            "Network Policies.md", "Authentication Methods MFA SSO OAuth.md"
        ],
        "Domain 2.0 Account Management and Data Governance/2.1 Snowflake Security Model and Principles/Roles and Identifiers": [
            "System Defined and Functional Roles.md", "Account Identifiers and Logging.md"
        ],
        "Domain 2.0 Account Management and Data Governance/2.2 Data Governance Features": [],
        "Domain 2.0 Account Management and Data Governance/2.2 Data Governance Features/Security and Privacy": [
            "Data Masking and Row Column Security.md", "Object Tagging and Privacy Policies.md"
        ],
        "Domain 2.0 Account Management and Data Governance/2.2 Data Governance Features/Management and Protection": [
            "Trust Center and Encryption Management.md", "Alerts and Notifications.md", "Data Replication Failover and Lineage.md"
        ],
        "Domain 2.0 Account Management and Data Governance/2.3 Monitoring and Cost Management": [],
        "Domain 2.0 Account Management and Data Governance/2.3 Monitoring and Cost Management/Resource Monitoring": [
            "Resource Monitors.md", "Calculating Virtual Warehouse Credit Usage.md"
        ],
        "Domain 2.0 Account Management and Data Governance/2.3 Monitoring and Cost Management/Usage Tracking": [
            "Account Usage Schema.md"
        ],

        "Domain 3.0 Data Loading Unloading and Connectivity": [],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.1 Data Loading and Unloading": [],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.1 Data Loading and Unloading/Stage Management": [
            "File Formats.md", "Internal and External Stages.md"
        ],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.1 Data Loading and Unloading/Operations": [
            "Copy Into Command.md", "Error Handling Options.md"
        ],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.2 Automated Data Ingestion": [],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.2 Automated Data Ingestion/Ingestion Tools": [
            "Snowpipe and Snowpipe Streaming.md", "Streams and Tasks.md"
        ],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.2 Automated Data Ingestion/Modern Pipelines": [
            "Dynamic Tables and Openflow.md"
        ],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.3 Connectors and Integrations": [],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.3 Connectors and Integrations/Connectivity": [
            "Snowflake Drivers and Connectors.md"
        ],
        "Domain 3.0 Data Loading Unloading and Connectivity/3.3 Connectors and Integrations/Integrations": [
            "Storage API and Git Integrations.md"
        ],

        "Domain 4.0 Performance Optimization Querying and Transformation": [],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.1 Evaluate Query Performance": [],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.1 Evaluate Query Performance/Query Analysis": [
            "Query Profile and Insights.md", "Account Usage Views.md"
        ],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.1 Evaluate Query Performance/Workload Management": [
            "Workload Management Best Practices.md"
        ],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.2 Optimize Query Performance": [],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.2 Optimize Query Performance/Optimization Services": [
            "Query Acceleration and Search Optimization.md"
        ],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.2 Optimize Query Performance/Table Maintenance": [
            "Clustering Keys and Materialized Views.md"
        ],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.3 Snowflake Caching": [],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.3 Snowflake Caching/Cache Types": [
            "Query Result Metadata and Warehouse Cache.md"
        ],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.4 Data Transformation Techniques": [],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.4 Data Transformation Techniques/Data Handling": [
            "Structured Semi Structured and Unstructured Data.md"
        ],
        "Domain 4.0 Performance Optimization Querying and Transformation/4.4 Data Transformation Techniques/SQL Optimization": [
            "SQL Functions and Window Functions.md"
        ],

        "Domain 5.0 Data Collaboration": [],
        "Domain 5.0 Data Collaboration/5.1 Data Collaboration and Protection": [],
        "Domain 5.0 Data Collaboration/5.1 Data Collaboration and Protection/Resilience": [
            "Data Replication and Failover.md", "Time Travel and Fail Safe.md"
        ],
        "Domain 5.0 Data Collaboration/5.1 Data Collaboration and Protection/Cloning": [
            "Zero Copy Cloning.md"
        ],
        "Domain 5.0 Data Collaboration/5.2 Snowflake Data Sharing Capabilities": [],
        "Domain 5.0 Data Collaboration/5.2 Snowflake Data Sharing Capabilities/Account Roles": [
            "Provider Consumer and Reader Accounts.md"
        ],
        "Domain 5.0 Data Collaboration/5.2 Snowflake Data Sharing Capabilities/Sharing Methods": [
            "Secure Data Sharing and Clean Rooms.md"
        ],
        "Domain 5.0 Data Collaboration/5.3 Snowflake Marketplace and Listings": [],
        "Domain 5.0 Data Collaboration/5.3 Snowflake Marketplace and Listings/Distribution": [
            "Snowflake Marketplace and Listings.md"
        ],
        "Domain 5.0 Data Collaboration/5.3 Snowflake Marketplace and Listings/Applications": [
            "Native Apps.md"
        ],
    }

    # Root Resources
    root_files = [
        "Domain 1.0 Snowflake AI Data Cloud Features and Architecture/Domain 1.0 Study Resources.md",
        "Domain 2.0 Account Management and Data Governance/Domain 2.0 Study Resources.md",
        "Domain 3.0 Data Loading Unloading and Connectivity/Domain 3.0 Study Resources.md",
        "Domain 4.0 Performance Optimization Querying and Transformation/Domain 4.0 Study Resources.md",
        "Domain 5.0 Data Collaboration/Domain 5.0 Study Resources.md"
    ]

    # Process Structure
    for folder, files in structure.items():
        # 1. Create Readme.md for every folder
        readme_path = f"{folder}/Readme.md"
        folder_name = folder.split('/')[-1]
        create_github_file(readme_path, f"# {folder_name}\n\nStudy notes for {folder_name}.", token)
        time.sleep(0.5)

        # 2. Create topic files
        for file_name in files:
            file_path = f"{folder}/{file_name}"
            create_github_file(file_path, f"# {file_name.replace('.md', '')}", token)
            time.sleep(0.5)

    # 3. Create study resources
    for resource_file in root_files:
        create_github_file(resource_file, "# Study Resources", token)
        time.sleep(0.5)

    print("\n--- Process Finished ---")

if __name__ == "__main__":
    main()