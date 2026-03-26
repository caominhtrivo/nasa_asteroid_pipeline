☄️ NeoTrack: Automated NASA Asteroid Pipeline
NeoTrack is a production-grade Data Engineering pipeline that automates the extraction, transformation, and loading (ETL) of Near-Earth Object (NEO) data from NASA's NeoWs API.

The system is fully containerized using Docker and orchestrated by Apache Airflow, ensuring that data on potentially hazardous asteroids is updated daily and stored in a persistent PostgreSQL warehouse.

🏗️ System Architecture
The pipeline follows a modular Extraction-Transformation-Load pattern:

Extract: Python-based retrieval of daily asteroid feeds from NASA’s REST API.

Transform: Data cleaning and schema mapping using Pandas to isolate high-velocity and potentially hazardous objects.

Load: Idempotent loading into PostgreSQL using "Upsert" logic (ON CONFLICT DO NOTHING) to prevent duplicate entries across multiple runs.

Orchestrate: An Airflow DAG manages task dependencies, ensuring the reporting layer only runs upon a successful data load.

🛠️ Tech Stack
Orchestration: Apache Airflow 2.7+

Database: PostgreSQL 13

Containerization: Docker & Docker Compose

Language: Python 3.10

Libraries: Pandas, Psycopg2, Requests, Dotenv

🚀 Getting Started
Prerequisites
Docker & Docker Compose

A NASA API Key (Get one for free at api.nasa.gov)

Installation & Setup
Clone the repository:

Bash
git clone https://github.com/your-username/neotrack-pipeline.git
cd neotrack-pipeline
Configure Environment Variables:
Create a .env file in the root directory:


NASA_API_KEY=your_key_here
POSTGRES_USER=airflow
POSTGRES_PASSWORD=airflow
POSTGRES_DB=neotrack_db
Launch the Pipeline:

Bash
docker-compose up -d --build
Access the Dashboard:
Open http://localhost:8080 in your browser.

Username: admin
Password: admin

📊 Core Features
1. Modular DAG Structure
The pipeline is split into two distinct tasks: run_asteroid_etl and generate_asteroid_report. This modularity allows for targeted debugging and prevents downstream analytics from running on corrupted or missing data.

2. Idempotent Data Loading
Using PostgreSQL "Upsert" logic ensures that the pipeline can be re-run multiple times for the same day without creating duplicate records or primary key violations—a critical requirement for reliable data engineering.

3. Containerized Scalability
The entire environment (Database, Scheduler, Webserver, and Worker) is defined via docker-compose.yaml, making the project environment-agnostic and easy to deploy on cloud providers like AWS or GCP.

📈 Sample Output (Airflow Logs)
Plaintext
REPORT: Tracking 16 asteroids. 
REPORT: The average velocity in our warehouse is 48649.33 km/h.