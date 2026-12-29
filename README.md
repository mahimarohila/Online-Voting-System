
# Online Voting System with Big Data Analytics and AI Anomaly Detection

## Project Overview

The Online Voting System is a web-based platform designed to conduct secure and transparent elections for colleges, clubs, societies, and small organisations.

The system provides voter authentication, face verification, election management, secure vote casting, and result visualisation. It also integrates Big Data technologies and AI-based anomaly detection to monitor unusual system activity.

## Project Objectives

- Provide a secure online voting platform.
- Prevent duplicate voting through eligibility validation.
- Integrate face authentication for voter verification.
- Maintain vote integrity using a SHA-256 hash-chained ledger.
- Provide real-time aggregate election results.
- Analyse system activity using Big Data technologies.
- Identify unusual activity using machine learning.

## Key Features

- Voter registration and email verification.
- JWT-based authentication and role-based access control.
- Face authentication.
- Election and candidate management.
- Secure vote casting and receipt verification.
- SHA-256 hash-chain integrity verification.
- Real-time aggregate result dashboard.
- Activity monitoring and AI anomaly detection.
- Big Data processing and analytics.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, Axios |
| Backend | Node.js, Express.js |
| Database | MongoDB |
| Face Authentication | Python, FastAPI, OpenCV |
| Event Streaming | Apache Kafka |
| Distributed Storage | Hadoop HDFS |
| Data Processing | Apache Spark (PySpark) |
| Workflow Orchestration | Apache Airflow |
| Anomaly Detection | Scikit-learn, Isolation Forest |
| Containerisation | Docker |
| Version Control | Git, GitHub |

## Project Architecture

The system follows a modular architecture consisting of a web application, backend APIs, MongoDB database, face authentication service, and Big Data analytics pipeline.

Refer to `docs/architecture/system-architecture.md` for the architecture documentation and diagram.

## Project Structure

```text
online-voting-system/
├── frontend/
├── backend/
├── ai-services/
│   ├── face-authentication/
│   └── anomaly-detection/
├── big-data/
│   ├── kafka/
│   ├── hadoop/
│   ├── spark/
│   └── airflow/
├── database/
│   ├── schemas/
│   └── scripts/
├── docs/
│   ├── SRS/
│   ├── architecture/
│   ├── diagrams/
│   └── API/
├── tests/
├── docker/
├── .gitignore
└── README.md
```

## Team Composition

- Advanced Computing (AC): 3 members
- Big Data Analytics (BDA): 2 members

## Project Documentation

- Software Requirements Specification (SRS): `docs/SRS/`
- System Architecture: `docs/architecture/`
- Database Design: `database/schemas/`
- API Documentation: `docs/API/`

## Project Status

**Current Stage:** Initial repository setup and system architecture design.

Development of individual modules and integration will follow the approved project design.

## Important Design Principles

- MongoDB is the authoritative transactional vote store.
- Analytics services must not modify ballots.
- AI anomaly alerts require administrator review.
- Face data is stored as encrypted biometric embeddings with voter consent.
- The hash-chained ledger provides tamper evidence; it is not a distributed blockchain network.
- Individual voter choices must not be exposed through aggregate result dashboards.

## Scope

This project is intended for college elections, clubs, societies, and small organisations. It is an academic project and is not certified for government or national elections.
