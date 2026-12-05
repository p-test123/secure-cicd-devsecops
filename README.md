Secure CI/CD DevSecOps Project
Description
A Flask application developed for a Secure CI/CD DevSecOps project.
Features
Flask web application
Health check endpoint
Automated tests using pytest
Docker containerization
Non-root Docker user
Project Structure
.
├── app/
│   ├── app.py
│   └── init.py
├── tests/
│   └── test_app.py
├── Dockerfile
├── requirements.txt
└── README.md
Installation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
Run the Application
python app/app.py
Open: http://localhost:5000
Health check: http://localhost:5000/health
Run Tests
python -m pytest -v
Docker
Build:
docker build -t secure-devsecops-app .
Run:
docker run -d -p 5000:5000 --name secure-app secure-devsecops-appSecure CI/CD DevSecOps Project
Description
A simple Flask application developed for a Secure CI/CD DevSecOps project.
Features
Health check endpoint: /health
Automated unit testing with pytest
Docker containerization
Non-root user inside the Docker container
Project Structure
.
├── app/
│   ├── app.py
│   └── init.py
├── tests/
│   └── test_app.py
├── Dockerfile
├── requirements.txt
└── README.md# secure-cicd-devsecops
Secure CI/CD Pipeline - DevSecOps Project
