# PitGuard AI
### Human-Approved Autonomous Race Decisions

PitGuard AI is a prototype decision-support application for motorsport race strategy.

## Features
- Simulated F1 race telemetry
- Rule-based pit-stop recommendations
- Human approval and rejection workflow
- Kafka provenance safety gate
- HOLD when provenance is missing

## Safety principle
AI proposes. A human approves. Missing provenance means HOLD.

## Technology
- Python 3.13
- Streamlit
- confluent-kafka (installed; live integration not implemented)

## Run locally

1. Create a virtual environment.
2. Install dependencies:

    pip install -r requirements.txt

3. Run:

    streamlit run app.py

## Current limitations
This submission is a prototype using simulated telemetry and simulated Kafka metadata. It is not connected to a live Confluent cluster, Streaming Agents, or Lightning Tables.

## Future work
- Integrate Confluent Kafka event streaming
- Add Flink-based telemetry processing
- Implement Streaming Agents or Lightning Tables
- Add real race telemetry sources

## Project status
Hackathon prototype.
