# AI-Powered DevOps Incident Investigator

An AI-powered log analysis tool that helps DevOps engineers identify recurring error patterns, classify incidents, and generate investigation reports using a Large Language Model (LLM).

This project extends a forked log-analysis project with DevOps-focused incident scenarios, improved log pattern extraction, incident classification, sensitive-data sanitization, and Groq-powered AI investigation.

## Overview

Troubleshooting production issues often requires engineers to analyze large volumes of application, infrastructure, container, and CI/CD logs.

This project automates several initial investigation steps:

- Generates realistic synthetic application and DevOps logs.
- Sanitizes sensitive information before analysis.
- Extracts and groups recurring warning and error patterns.
- Classifies patterns into incident categories.
- Uses an LLM to analyze the classified findings and generate an investigation report.

The goal is to reduce manual log-review effort and help engineers identify potential root causes faster.

## Architecture

```text
       Synthetic Log Generator
                 |
                 v
          Raw Application Logs
                 |
                 v
         Sensitive Data Sanitizer
                 |
                 v
          Sanitized Log Files
                 |
                 v
          Pattern Extraction
                 |
                 v
          Incident Classification
                 |
                 v
           Groq LLM Analysis
                 |
                 v
        AI Investigation Report
```

## Key Features

### 1. Synthetic Log Generation

Generates 50,000 synthetic log entries containing normal application activity and simulated operational failures.

Incident scenarios include:

- PostgreSQL connection pool exhaustion
- Database connection timeouts
- PostgreSQL maximum connection limits
- Kubernetes CrashLoopBackOff
- Kubernetes OOMKilled
- ImagePullBackOff
- Readiness and liveness probe failures
- Kubernetes node memory pressure
- High CPU utilization
- Docker port allocation errors
- Jenkins Docker image build failures
- Jenkins deployment rollout timeouts
- Application HTTP 500 errors
- Nginx upstream timeouts
- Session expiration and background worker failures

### 2. Sensitive Data Sanitization

Sanitizes log data before analysis by masking sensitive values such as:

- Email addresses
- IP addresses
- Tokens
- Request IDs
- Internal hostnames

This helps reduce the exposure of sensitive information during downstream processing.

### 3. Log Pattern Extraction

Identifies important log events and groups similar messages into recurring patterns.

Capabilities include:

- Extracting WARNING, ERROR, and CRITICAL events.
- Normalizing recurring log messages.
- Counting pattern occurrences.
- Identifying frequently occurring errors.
- Generating an incident summary report.

### 4. Incident Classification

Categorizes extracted patterns into operational areas:

- Database
- Application
- Kubernetes
- CI/CD / Jenkins
- Infrastructure
- Container / Docker
- Normal

This makes the investigation output easier to understand and helps engineers focus on the relevant technology area.

### 5. AI-Powered Investigation

Uses the Groq API to send classified incident findings to an LLM for analysis.

The AI investigation can help identify:

- Frequently occurring errors.
- Potential root causes.
- Relationships between observed symptoms.
- Recommended troubleshooting steps.
- Suggested corrective actions.

The generated investigation is saved as a Markdown report.

**Note:** AI-generated root-cause explanations are hypotheses based on the supplied log evidence. They should be validated by an engineer before taking corrective action.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI / LLM Integration | Groq API |
| LLM Model | openai/gpt-oss-20b |
| Log Processing | Python |
| Data Sanitization | Python |
| Incident Classification | Python |
| Development Environment | GitHub Codespaces |
| Version Control | Git and GitHub |

## Project Structure

```text
AI-log-investigator/
│
├── logs/
│   ├── raw_app.log
│   └── sanitized_app.log
│
├── reports/
│   ├── incident_summary.md
│   ├── classified_incidents.md
│   └── ai_investigation.md
│
├── generate_logs.py
├── sanitizer.py
├── pattern_extractor.py
├── incident_classifier.py
├── token_estimator.py
├── ai_investigator.py
│
├── requirements.txt
├── .gitignore
├── run_demo.sh
└── README.md
```

Generated logs and reports are local runtime outputs and may not be committed to the repository.

## Prerequisites

- Python 3.10 or later
- Git
- A Groq API key
- Internet connectivity for LLM API requests

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/khushboop1/AI-log-investigator.git
cd AI-log-investigator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / GitHub Codespaces**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Replace `your_groq_api_key` with your own API key.

Never commit the `.env` file or expose your API key in GitHub.

## Running the Project

Run the scripts in the following order from the project root.

### Step 1: Generate synthetic logs

```bash
python generate_logs.py
```

Generates 50,000 synthetic log entries.

### Step 2: Sanitize log data

```bash
python sanitizer.py
```

Masks sensitive values before further processing.

### Step 3: Extract recurring log patterns

```bash
python pattern_extractor.py
```

Extracts and groups important log events and generates:

```text
reports/incident_summary.md
```

### Step 4: Classify incidents

```bash
python incident_classifier.py
```

Classifies extracted patterns into operational categories and generates:

```text
reports/classified_incidents.md
```

### Step 5: Run AI investigation

```bash
python ai_investigator.py
```

Sends the classified findings to the configured Groq LLM and generates:

```text
reports/ai_investigation.md
```

## Sample Investigation Scenarios

The synthetic dataset includes several operational failure scenarios.

| Category | Example |
|---|---|
| Database | PostgreSQL maximum connections reached |
| Database | Connection pool exhausted |
| Kubernetes | Pod repeatedly restarting |
| Kubernetes | Container terminated due to OOMKilled |
| CI/CD | Jenkins Docker image build failure |
| CI/CD | Deployment rollout timeout |
| Infrastructure | Node memory pressure |
| Infrastructure | High CPU utilization |
| Container | Docker port already allocated |
| Application | HTTP 500 and upstream timeout |

## Example Investigation Workflow

Consider a scenario where multiple application services report database connection failures.

The system:

1. Generates database-related log events.
2. Sanitizes sensitive information.
3. Groups recurring database error patterns.
4. Classifies the patterns as database incidents.
5. Sends the classified findings to the LLM.
6. Generates a report containing potential causes and troubleshooting recommendations.

For example, repeated PostgreSQL connection exhaustion errors may indicate connection pool misconfiguration, excessive concurrent connections, or database capacity constraints.

The LLM can recommend investigating connection pool settings, active database sessions, connection limits, and application retry behavior.

These are diagnostic suggestions, not proof of a root cause.

## Security and Data Handling

This project uses synthetic logs for demonstration and development.

- Sensitive-looking values are masked before LLM analysis.
- API credentials are stored in `.env`.
- `.env`, generated logs, and generated reports should not be committed.
- Do not upload real production logs or confidential company information to an external LLM API without the appropriate organizational approval.

## Current Scope and Limitations

The current implementation focuses on a Python-based log analysis pipeline.

Implemented:
- Synthetic log generation
- Sensitive-data sanitization
- Log pattern extraction
- Incident classification
- Groq LLM-based investigation
- Markdown investigation reports

Not yet implemented:
- RAG-based retrieval
- Vector database integration
- Live Kubernetes, Jenkins, Docker, or AWS log integrations
- Automated incident remediation
- Real-time monitoring and alerting

These can be considered future enhancements.

## Future Enhancements

- Implement Retrieval-Augmented Generation (RAG).
- Integrate a vector database for historical incident retrieval.
- Add automated tests and validation.
- Integrate with monitoring and logging platforms.
- Support real-time log ingestion.
- Improve evidence-based root-cause analysis.
- Add a dashboard for incident investigation and reporting.

## Original Project and Attribution

This repository started as a fork of an existing log-analysis project.

Original repository: [ORIGINAL_REPOSITORY_URL]

The enhancements in this fork include DevOps-specific synthetic incident scenarios, improved pattern extraction, incident classification