# Dockerized Cloud Incident Management API

A containerized REST API for managing IT infrastructure incidents, deployed and validated on AWS EC2. This project demonstrates cloud deployment, Linux administration, container management, database persistence, and application troubleshooting.

## Technologies Used

- Python
- Flask 3.1.2
- Gunicorn 23.0.0
- SQLite
- Docker
- AWS EC2 (t3.micro)
- Ubuntu Linux
- SSH and SCP
- Git and GitHub
- cURL

## System Architecture

```mermaid
flowchart TD
    A[Administrator / SSH Client] --> B[AWS EC2 - Ubuntu Linux]
    B --> C[Docker Engine]
    C --> D[Gunicorn WSGI Server]
    D --> E[Flask REST API]
    E --> F[SQLite Database]
    F --> G[Persistent Docker Volume]
```

## Key Features

- Incident creation, retrieval, update and deletion
- Four incident severity levels
- Incident lifecycle management
- Application and database health checks
- Input validation and HTTP error handling
- Parameterized SQL queries
- Non-root container execution
- Persistent database storage
- Automatic container recovery after server reboot
- Linux resource monitoring and log analysis

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Application and database health |
| POST | /incidents | Create an incident |
| GET | /incidents | Retrieve all incidents |
| PUT | /incidents/{id} | Update incident status |
| DELETE | /incidents/{id} | Delete an incident |

## Incident Lifecycle

Open -> In Progress -> Resolved

Severity levels: Low, Medium, High, Critical.

## Project Structure

```text
dockerized-cloud-api/
├── app.py
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

## Docker Deployment

Build the Docker image:

```bash
sudo docker build -t incident-api:v1 .
```

Create persistent storage:

```bash
sudo docker volume create incident-data
```

Start the application:

```bash
sudo docker run -d \
  --name incident-api \
  --restart unless-stopped \
  -p 127.0.0.1:5000:5000 \
  -v incident-data:/data \
  incident-api:v1
```

## API Testing

Health check:

```bash
curl -i http://localhost:5000/health
```

Expected response:

```json
{"database":"connected","status":"healthy"}
```

Create an incident:

```bash
curl -X POST http://localhost:5000/incidents \
  -H "Content-Type: application/json" \
  -d '{"title":"Cloud server CPU utilization high","severity":"High"}'
```

Retrieve incidents:

```bash
curl http://localhost:5000/incidents
```

Update incident status:

```bash
curl -X PUT http://localhost:5000/incidents/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"Resolved"}'
```

Replace the incident ID with an existing record ID when necessary.

## AWS EC2 Deployment

1. Provisioned an Ubuntu EC2 t3.micro instance.
2. Connected to the Linux server using SSH.
3. Installed and enabled Docker.
4. Transferred application files using SCP.
5. Built and deployed the Docker image.
6. Configured persistent storage and restart policy.
7. Validated API functionality on the cloud server.
8. Applied operating system updates.
9. Rebooted the server and verified automatic recovery.

## Infrastructure Monitoring

```bash
sudo docker ps
sudo docker stats --no-stream
sudo docker logs --tail 30 incident-api
sudo systemctl is-active docker
free -h
df -h
uptime
```

## Validation Results

| Validation | Result |
|------------|--------|
| Docker image build | Passed |
| AWS EC2 deployment | Passed |
| API health check | HTTP 200 OK |
| Database connectivity | Passed |
| Incident creation and retrieval | Passed |
| Incident status update | Passed |
| Data persistence after container restart | Passed |
| Automatic recovery after EC2 reboot | Passed |
| Data persistence after EC2 reboot | Passed |
| Docker service availability | Active |

## Observed Resource Usage

During a monitoring snapshot on AWS EC2:

- Container CPU usage: 0.03%
- Container memory usage: 30.39 MiB
- Container memory utilization: 3.34%
- Root filesystem utilization: approximately 41%

These are point-in-time observations, not load-testing benchmarks.

## Security Considerations

- Application runs as a non-root container user.
- API port is bound to localhost.
- SQL queries use parameterized statements.
- Private keys and database files are excluded from Git.

## Project Limitations

- Single-instance deployment.
- SQLite database intended for demonstration workloads.
- Authentication and HTTPS are not implemented.
- No automated CI/CD pipeline.
- No centralized monitoring or alerting.
- No production-scale performance testing.

The EC2 instance is stopped when not required to reduce compute costs.

## Future Enhancements

- AWS CloudWatch monitoring and alarms
- GitHub Actions CI/CD
- Terraform infrastructure provisioning
- PostgreSQL or Amazon RDS integration
- Authentication and HTTPS

## Author

Setteti Naveen Kumar Reddy

B.Tech - Electronics and Communication Engineering

Hands-on project in Cloud Infrastructure, Linux Administration, Docker and Application Support.
