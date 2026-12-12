# Online Voting System – System Architecture

## 1. Architecture Overview

The Online Voting System follows a modular, service-oriented architecture consisting of a React frontend, Node.js backend, MongoDB database, Python AI services and a Big Data processing pipeline.

## 2. Main Components

### 2.1 Frontend
- React.js
- Axios
- Socket.IO Client

Responsibilities:
- Voter registration and login
- Face verification interface
- Election and candidate display
- Secure vote casting
- Result dashboard

### 2.2 Backend
- Node.js
- Express.js
- JWT
- bcrypt
- Mongoose

Responsibilities:
- Authentication and authorization
- Election and candidate management
- Voter eligibility validation
- Vote processing
- Hash-chain integrity verification
- API communication

### 2.3 Database
- MongoDB

Responsibilities:
- Store voter and election information
- Store candidate information
- Store votes and receipts
- Maintain audit records
- Maintain hash-chain information

MongoDB is the authoritative transactional vote store.

### 2.4 Face Authentication Service
- Python
- FastAPI
- OpenCV

Responsibilities:
- Face enrolment
- Face verification
- Encrypted biometric embedding management

### 2.5 Big Data Pipeline
- Apache Kafka
- Hadoop HDFS
- Apache Spark
- Apache Airflow

Responsibilities:
- Collect system activity events
- Store activity logs
- Process large event datasets
- Schedule analytics workflows

### 2.6 AI Anomaly Detection
- Python
- FastAPI
- Scikit-learn
- Isolation Forest

Responsibilities:
- Identify unusual login patterns
- Identify unusual voting activity
- Generate anomaly alerts for administrator review

## 3. Data Flow

1. Voters access the React web application.
2. The frontend communicates with the Express backend.
3. The backend communicates with MongoDB.
4. Face verification is performed through the Python face-authentication service.
5. Voting activity is recorded in MongoDB and relevant activity events are sent to Kafka.
6. Kafka events are stored in HDFS.
7. Spark processes activity data.
8. Airflow orchestrates analytics workflows.
9. Isolation Forest identifies potentially unusual activity.
10. Administrators review anomaly alerts through the dashboard.

## 4. Security and Integrity

- JWT-based authentication.
- Role-based access control.
- bcrypt password hashing.
- HTTPS communication.
- One-vote enforcement.
- SHA-256 hash-chained tamper-evident ledger.
- Encrypted biometric embeddings with voter consent.
- Analytics services cannot modify ballots.
- Individual voter choices are not exposed through result dashboards.

## 5. Architecture Principle

MongoDB remains the authoritative source for transactional voting data. Kafka, HDFS, Spark and AI services are used for activity monitoring and analytics. Anomaly detection results require administrator review and do not automatically invalidate votes.

```mermaid
flowchart TB
    V["Voter"] --> FE["React.js Frontend"]
    A["Administrator"] --> FE

    FE -->|"REST API / Axios"| BE["Node.js + Express Backend"]

    BE --> AUTH["JWT + RBAC Authentication"]
    BE --> FACE["Face Authentication Service<br/>Python + FastAPI + OpenCV"]
    BE --> DB[("MongoDB Database")]

    BE -->|"Vote + Audit Events"| HASH["SHA-256 Hash Chain"]
    HASH --> DB

    BE -->|"Activity Events"| K["Apache Kafka"]
    K --> H["Hadoop HDFS"]
    H --> S["Apache Spark"]
    AF["Apache Airflow"] -. "Orchestrates" .-> S

    S --> ML["Isolation Forest<br/>Anomaly Detection"]
    ML --> API["FastAPI Anomaly Service"]
    API --> DASH["Admin Dashboard<br/>Anomaly Alerts"]

    DB --> RESULTS["Election Results"]
    RESULTS --> FE
    BE -->|"Socket.IO"| FE
```