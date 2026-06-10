# AI App Compiler

## Overview

AI App Compiler is an AI-powered software generation system that transforms natural language application requirements into structured software artifacts.

The system analyzes user requirements and automatically generates:

* UI Specifications
* API Definitions
* Authentication Modules
* Database Schemas
* Backend Code
* Frontend Code

In addition, the system performs validation, consistency checking, automatic repair, runtime simulation, and evaluation to ensure generated outputs are reliable and executable.

---

## Features

### Requirement Understanding

* Intent Extraction from natural language prompts
* Structured Design Generation

### Artifact Generation

* UI Generator
* API Generator
* Authentication Generator
* Database Schema Generator
* Backend Code Generator
* Frontend Code Generator

### Quality Assurance

* Validation Engine
* Consistency Checker
* Repair Engine
* Runtime Simulation

### Evaluation Framework

* Automated Benchmark Testing
* Success Rate Tracking
* Latency Measurement
* Repair Statistics
* Failure Analysis

### User Interface

* Modern Streamlit Dashboard
* Live Frontend Preview
* Downloadable Generated Artifacts
* Metrics Dashboard

---

## System Architecture

The AI App Compiler follows the pipeline below:

User Prompt

↓

Intent Extraction

↓

Design Generation

↓

UI Generator | API Generator | Auth Generator | Schema Generator

↓

Validation Engine

↓

Consistency Checker

↓

Repair Engine

↓

Runtime Simulation

↓

Artifact Generation

↓

SQL Schema | Backend Code | Frontend Code

↓

Evaluation Framework

↓

Metrics Dashboard

---

## Evaluation Framework

The project includes an automated evaluation framework that executes benchmark prompts and measures system performance.

Metrics collected include:

* Success Rate
* Average Latency
* Repair Frequency
* Failure Types

Results are stored in:

```text
metrics/results.json
```

and visualized through the Streamlit Metrics Dashboard.

### Sample Evaluation Run

Evaluation Dataset:

* 10 Real-world Prompts
* 10 Edge-case Prompts

Results:

* Success Rate: 95%
* Average Latency: 12.8 seconds
* Average Repairs: 0.05

Note: Results may vary depending on prompt complexity, model configuration, and API response times.

---

## Technology Stack

### Frontend

* Streamlit

### Backend

* Python
* FastAPI

### AI Layer

* OpenRouter API
* GPT-4o Mini

### Data Formats

* JSON
* SQL

### Evaluation

* Python
* JSON Metrics Tracking

---

## Project Structure

```text
ai-app-compiler/
│
├── app.py
├── README.md
├── requirements.txt
├── architecture.png
│
├── pipeline/
│   ├── intent.py
│   ├── design.py
│   ├── ui_gen.py
│   ├── api_gen.py
│   ├── auth_gen.py
│   └── schema_gen.py
│
├── validator/
├── repair/
├── runtime/
├── evaluation/
├── metrics/
├── generated/
```

---

## Running the Project

### 1. Clone Repository

```bash
git clone <repository-url>
cd ai-app-compiler
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 4. Run Application

```bash
streamlit run app.py
```

---

## Example Prompt

```text
Build a CRM with login and payments
```

Generated Outputs:

* Intent Specification
* Design Blueprint
* UI Design
* API Endpoints
* Authentication Design
* Database Schema
* Backend Code
* Frontend Code

---

## Generated Artifacts

The system automatically generates:

### Database

* SQL Schema

### Backend

* FastAPI Application

### Frontend

* HTML Frontend
* Live Preview

### Reports

* Evaluation Report
* Metrics Dashboard

---

## Future Improvements

* Multi-model support
* Advanced architecture generation
* Cloud deployment generation
* Docker configuration generation
* CI/CD pipeline generation
* Agent-based repair workflows

---

## Author

**Pavanendra G R**

AI App Compiler Project
