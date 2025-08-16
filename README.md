# Three-Tier Application Deployment System with Django, React, and PostgreSQL

This project provides an automated deployment system for a three-tier web application consisting of a Django backend, React frontend, and PostgreSQL database. It streamlines the deployment process using Docker containers and Ansible automation, enabling consistent and reliable application deployment across different environments.

The system features containerized microservices architecture with separate services for frontend, backend, and database components. It includes comprehensive deployment automation using Ansible playbooks that handle everything from system dependencies to container orchestration. The infrastructure-as-code approach ensures reproducible deployments and simplified maintenance through environment variable management and Docker Compose configuration.

## Repository Structure
```
.
├── ansible/                     # Ansible deployment configuration
│   ├── deploy.yml              # Main deployment playbook
│   ├── group_vars/             # Environment variables and configurations
│   ├── inventory.yml           # Target host specifications
│   └── templates/              # Environment template files
├── backend/                    # Django backend application
│   ├── Dockerfile             # Backend container configuration
│   └── requirements.txt       # Python dependencies
├── frontend/                  # React frontend application
│   └── Dockerfile            # Frontend container configuration
└── docker-compose.yml        # Container orchestration configuration
```

## Usage Instructions
### Prerequisites
- Docker Engine (version 20.10.0 or higher)
- Docker Compose (version 2.17.2 or higher)
- Ansible (version 2.9 or higher)
- Python 3.11
- Node.js 18.x
- SSH access to deployment server
- Git

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Configure Ansible inventory:
```bash
# Edit ansible/inventory.yml with your server details
cp ansible/inventory.yml.example ansible/inventory.yml
```

3. Set up environment variables:
```bash
# Copy the example environment file
cp .env .env
# Edit the .env file with your configurations
```

4. Deploy the application:
```bash
cd ansible
ansible-playbook -i inventory.yml deploy.yml
```

### Quick Start

1. Local Development:
```bash
# Start all services
docker-compose up -d

# Access the applications:
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
```

2. Database Initialization:
```bash
# Run database migrations
docker-compose exec backend python manage.py migrate

# Create superuser (optional)
docker-compose exec backend python manage.py createsuperuser
```

### More Detailed Examples

1. Backend API Development:
```bash
# Access backend container
docker-compose exec backend bash

# Run Django management commands
python manage.py makemigrations
python manage.py migrate
```

2. Frontend Development:
```bash
# Access frontend container
docker-compose exec frontend sh

# Install new dependencies
npm install <package-name>
```

### Troubleshooting

1. Database Connection Issues:
```bash
# Check database logs
docker-compose logs db

# Verify database connection
docker-compose exec backend python manage.py dbshell
```

2. Container Build Issues:
```bash
# Rebuild specific service
docker-compose build <service-name>

# Force rebuild without cache
docker-compose build --no-cache
```

## Data Flow

The application follows a typical three-tier architecture where the React frontend communicates with the Django backend API, which in turn interacts with the PostgreSQL database for data persistence.

```ascii
[Frontend (React)]
       ↓ HTTP/REST
[Backend (Django)]
       ↓ SQL
[Database (PostgreSQL)]
```

Key Component Interactions:
1. Frontend makes HTTP requests to backend API endpoints
2. Backend processes requests and performs business logic
3. Backend interacts with PostgreSQL using Django ORM
4. Database returns requested data to backend
5. Backend formats response and sends to frontend
6. Frontend renders data in user interface

## Infrastructure

![Infrastructure diagram](./docs/infra.svg)

### Docker Resources
- Frontend Container: Node.js 18 Alpine-based container running React application
- Backend Container: Python 3.11 container running Django with Gunicorn
- Database Container: PostgreSQL 13 with persistent volume storage

### Network Configuration
- Internal Docker network (app_network) for service communication
- Exposed ports:
  - Frontend: 3000
  - Backend: 8000
  - Database: 5432 (internal only)

### Ansible Configuration
- Target: Single app_server host
- Deployment tasks:
  - System package installation
  - Docker and Docker Compose setup
  - Application deployment and configuration
  - Container orchestration
  - Database migration management

## Deployment

1. Prerequisites:
- Target server with Ubuntu/Debian OS
- SSH access with sudo privileges
- Valid DNS configuration (if applicable)

2. Deployment Steps:
```bash
# 1. Configure deployment variables
vim ansible/group_vars/all.yml

# 2. Set up Ansible vault for sensitive data
ansible-vault create ansible/group_vars/vault.yml

# 3. Run deployment
ansible-playbook -i ansible/inventory.yml ansible/deploy.yml --ask-vault-pass
```

3. Verify Deployment:
```bash
# Check service status
docker-compose ps

# View application logs
docker-compose logs -f
```