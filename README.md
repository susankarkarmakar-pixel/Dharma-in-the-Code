# Dharma in the Code ⚖️🤖

## Overview
**Dharma in the Code** is an open-source framework dedicated to integrating Artificial Intelligence and Machine Learning into public sector governance and social welfare frameworks in India. This project aims to bridge the gap between advanced technology and grassroots public administration.

## The Vision
The core philosophy is to embed the ethical principles of governance ("Dharma") directly into the digital infrastructure. By utilizing transparent algorithms, this framework ensures unbiased decision-making, efficient resource distribution, and proactive administrative planning at the regional and block levels.

## Core Features
- **Targeted Social Welfare:** AI-driven data analysis to identify genuine beneficiaries for government schemes quickly and accurately.
- **Transparent Decision Logic:** Open-source code logic that allows public auditing, ensuring zero algorithmic bias.
- **Regional Predictive Modeling:** Simulating socio-economic and geographical data for better proactive planning and disaster mitigation.
- **Automated Public Outreach:** Streamlining official communication between the administration and citizens.

## Getting Started

### Using Docker (Recommended)
You can run the entire platform with a single command using Docker Compose:

1. Clone the repository
2. Start the services:
   ```bash
   docker compose up --build
   ```
The Streamlit dashboard will be available at `http://localhost:8501`.
The FastAPI backend will be available at `http://localhost:8000`.

### Running Locally

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server locally using Uvicorn (in terminal 1):
   ```bash
   python -m uvicorn src.api.main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`. You can check the auto-generated documentation at `http://127.0.0.1:8000/docs`.

4. Run the Streamlit frontend dashboard (in terminal 2):
   ```bash
   streamlit run src/frontend/app.py
   ```
   The dashboard will be available at `http://localhost:8501`.

## Testing
We enforce code reliability and ethical model verification using `pytest`.
```bash
pytest src/tests/
```

## Data Generation
You can generate mock demographic data for testing the models:
```bash
python src/data/generate_mock_data.py
```

## Contributing
We welcome contributions from developers, data scientists, policy makers, and citizens. Please read our `CONTRIBUTING.md` before submitting a Pull Request.

## Maintainer
- **Susankar Karmakar**
