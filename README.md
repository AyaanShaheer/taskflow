# TaskFlow – DevOps CI/CD Capstone

A containerized task management application deployed using
Docker, Docker Compose, PostgreSQL and Jenkins.

## Technology Stack

- Python Flask
- PostgreSQL
- Docker
- Docker Compose
- Docker Hub
- Jenkins
- Git and GitHub

## Architecture

GitHub → Jenkins → Docker Build → Docker Hub
→ Docker Compose → TaskFlow Application

## Application Features

- Create tasks
- View tasks
- Mark tasks as completed
- Delete tasks
- Database connectivity health check

## Local Deployment

1. Clone the repository.
2. Create a .env file using .env.example.
3. Configure secure database credentials.
4. Pull the application image.
5. Start services using Docker Compose.

```bash
cp .env.example .env
docker compose pull
docker compose up -dcat > README.md <<'EOF'
# TaskFlow – DevOps CI/CD Capstone

A containerized task management application deployed using
Docker, Docker Compose, PostgreSQL and Jenkins.

## Technology Stack

- Python Flask
- PostgreSQL
- Docker
- Docker Compose
- Docker Hub
- Jenkins
- Git and GitHub

## Architecture

GitHub → Jenkins → Docker Build → Docker Hub
→ Docker Compose → TaskFlow Application

## Application Features

- Create tasks
- View tasks
- Mark tasks as completed
- Delete tasks
- Database connectivity health check

## Local Deployment

1. Clone the repository.
2. Create a .env file using .env.example.
3. Configure secure database credentials.
4. Pull the application image.
5. Start services using Docker Compose.

```bash
cp .env.example .env
docker compose pull
docker compose up -d
Health Check
curl http://localhost:5000/health


Docker Image
https://hub.docker.com/r/ayaanshaheer/taskflow
Project Objective
Demonstrate end-to-end containerization,
image publishing and automated CI/CD deployment.Health Check
curl http://localhost:5000/health


Docker Image
https://hub.docker.com/r/ayaanshaheer/taskflow
Project Objective
Demonstrate end-to-end containerization,
image publishing and automated CI/CD deployment.
