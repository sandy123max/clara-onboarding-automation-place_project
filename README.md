# Clara Automation Pipeline
### Zero-Cost Demo Call → Configuration → Onboarding Update Pipeline

This project implements an automated pipeline that processes demo and onboarding call transcripts to generate and update structured configuration files.

The system extracts structured account information from transcripts, generates an initial configuration (v1), and updates it after onboarding to produce version v2.

The pipeline is orchestrated using **n8n** and runs entirely on **free tools**.

---

# Project Goal

The goal of this project is to build an automated system that:

1. Takes demo call transcripts and generates an initial configuration.
2. Processes onboarding transcripts and updates the configuration.
3. Tracks version changes between v1 and v2.
4. Runs end-to-end on a dataset of demo and onboarding transcripts.

---

# System Architecture

Pipeline A (Demo Call Processing)

Demo Transcript  
→ Extraction Engine  
→ Structured Account Memo JSON  
→ Configuration v1  
→ Stored in outputs/accounts

Pipeline B (Onboarding Update)

Onboarding Transcript  
→ Patch Engine  
→ Updated Account Memo  
→ Configuration v2  
→ Change log generated

---

# Automation Orchestration

The workflow is orchestrated using **n8n**.

The n8n workflow triggers the batch pipeline which:

- Processes demo transcripts
- Generates configuration v1
- Processes onboarding transcripts
- Applies updates
- Generates configuration v2
- Stores outputs

Workflow file:

```
workflows/clara_batch_workflow.json
```

---

# Running the Pipeline

### Step 1 – Create a virtual environment

```
python -m venv venv
```

Activate the environment.

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

---

### Step 2 – Run the batch pipeline

```
python scripts/run_batch.py
```

This script will:

1. Process demo transcripts
2. Extract structured account information
3. Generate configuration v1
4. Process onboarding transcripts
5. Apply updates
6. Generate configuration v2
7. Produce a change log between versions

---

# Project Structure

```
CLARA-AUTOMATION-PIPELINE

data/
    demo/
    onboarding/

outputs/
    accounts/
        <account_id>/
            v1/
            v2/

scripts/
    extractor.py
    agent_generator.py
    patch_engine.py
    run_demo.py
    run_onboarding.py
    run_batch.py
    api_runner.py
    schema.py

workflows/
    clara_batch_workflow.json

dashboard/
    dashboard.html
    images/
        n8n-workflow.png

README.md
```

---

# Explanation of Each File

### extractor.py

Extracts structured information from transcripts.

It parses the transcript and produces structured data such as:

- business hours
- emergency routing rules
- service notes
- call transfer rules

Output file:

```
memo.json
```

---

### agent_generator.py

Generates configuration from the extracted memo.

Input:

```
memo.json
```

Output:

```
agent_spec.json
```

---

### patch_engine.py

Applies updates from onboarding transcripts.

It compares the onboarding transcript with the original memo and generates:

```
changes.json
```

Example change:

```
business_hours.start
old: 15 AM
new: 8 AM
```

---

### run_demo.py

Runs the demo pipeline only.

Flow:

```
Demo transcript
→ Extract memo
→ Generate configuration v1
```

---

### run_onboarding.py

Runs the onboarding update pipeline.

Flow:

```
Onboarding transcript
→ Apply updates
→ Generate configuration v2
```

---

### run_batch.py

Main entry point of the pipeline.

Processes all demo and onboarding transcripts sequentially.

Flow:

```
Demo transcripts
→ Generate v1

Onboarding transcripts
→ Generate v2
```

---

### api_runner.py

Provides an HTTP endpoint that allows the pipeline to be triggered through automation tools.

Example endpoint:

```
POST /run-batch
```

This endpoint is used by the n8n workflow.

---

### schema.py

Defines the structure of the account memo to ensure all extracted data follows a consistent format.

Fields include:

- account_id
- business_hours
- emergency_rules
- call_transfer_rules
- notes

---

# Outputs

All generated outputs are stored in:

```
outputs/accounts/
```

Example:

```
outputs/accounts/ben_electric/

v1/
memo.json
agent_spec.json

v2/
memo.json
agent_spec.json
changes.json
```

---

# Change Tracking

Differences between v1 and v2 configurations are recorded in:

```
changes.json
```

Example:

```
{
"field": "business_hours.start",
"old": "15 AM",
"new": "8 AM"
}
```

---

# Dashboard

A simple dashboard is included to visualize the pipeline.

Open:

```
dashboard/dashboard.html
```

The dashboard shows:

- pipeline overview
- processed accounts
- configuration changes
- workflow execution screenshot

---

# n8n Setup

The pipeline is orchestrated using **n8n**.

Steps:

1. Start n8n using Docker
2. Import the workflow file

```
workflows/clara_batch_workflow.json
```

3. Run the workflow to trigger the batch pipeline.

---

# Key Features

- Automated transcript processing
- Structured data extraction
- Versioned configuration generation
- Change tracking between versions
- n8n workflow orchestration
- Batch processing support
- Zero-cost implementation

---

# Limitations

- The system currently processes transcripts instead of audio recordings
- Some fields may remain empty if transcripts lack required information
- Dashboard is static and not dynamically connected to the pipeline

---

