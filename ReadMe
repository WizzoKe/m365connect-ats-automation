# Manatal AI Automation Pipeline

This project provides an **AI-enhanced hiring automation system** integrating the **Manatal API**, **NLP-powered candidate scoring**, and a **CI/CD pipeline** with AWS deployment support.


## Features

Manatal API Integration
  Fetch and manage job applications from the Manatal ATS.

AI Candidate Evaluation
  Uses NLP techniques to analyze resumes against job descriptions.

Automated Actions
  Perform application actions (e.g., update status, send remarks).

Production-Ready CI/CD
  - Linting and testing via GitHub Actions  
  - Dockerized deployment to AWS ECS  
  - Automatic rollback if deployment fails  


Project Structure

manatal-automation/ ├── manatal_client.py        # Manatal API client ├── scoring.py               # NLP-based candidate scoring ├── main.py                  # Entry point for automation ├── requirements.txt         # Dependencies ├── Dockerfile               # Container configuration ├── ci-cd.yml                # GitHub Actions pipeline └── README.md                # Project documentation

---

Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/manatal-automation.git
   cd manatal-automation

2. Set up environment variables:

export MANATAL_BASE_URL="https://api.manatal.com"
export MANATAL_TOKEN="your_api_token"


3. Run locally:

pip install -r requirements.txt
python main.py


4. Run tests:

pytest





CI/CD Pipeline

Triggers on: Push & Pull Request to main

Includes:

Linting with Flake8

Unit & NLP tests with Pytest

Docker image build & push to AWS ECR

Deployment to AWS ECS

Rollback on deployment failure





NLP & AI Integration

The project includes a candidate scoring engine that:

Parses resume text

Compares it with job requirements

Generates a score & actionable remarks

Outputs results via Manatal or CLI


Example:

from scoring import evaluate_candidate
print(evaluate_candidate("Resume text here", "Job description here"))


---

Contributing

Contributions are welcome! Please open a pull request with:

Code adhering to PEP8

Tests covering your changes





License

MIT License – Free to use and adapt.
