# Student: Safronenko Elizaveta
# C00290978

# Lab 9 – App Containerization and Cloud Deployment

## Overview
This lab demonstrated the deployment lifecycle of a containerized web application across local and cloud environments. The application consisted of a frontend container using Nginx and a backend container using Flask, with SQLite used for data storage. The lab covered local deployment with Docker Compose, orchestration with Kubernetes, load testing with Locust, and cloud deployment attempts on Microsoft Azure and Amazon AWS.

## Technologies Used
- Docker
- Docker Compose
- Kubernetes
- Flask
- Nginx
- SQLite
- Locust
- Microsoft Azure CLI
- AWS CLI
- eksctl
- Amazon ECS Fargate
- Amazon EKS

## Tasks Completed

### 1. Local Docker Deployment
The application was cloned from the provided repository and started locally using Docker Compose. Both the frontend and backend containers launched successfully, and the application was accessible in the browser through `http://localhost`. The backend health endpoint was also tested directly.

### 2. Local Kubernetes Deployment
The Kubernetes manifests were applied successfully using Docker Desktop Kubernetes. The backend and frontend Deployments, Services, and persistent volume claim were created. The running Pods and Services were verified using `kubectl get pods` and `kubectl get services`.

### 3. Self-Healing Demonstration
A backend Pod was deleted manually to test Kubernetes self-healing. Kubernetes automatically recreated the missing Pod, showing that the Deployment maintained the desired replica count.

### 4. Load Testing with Locust
Locust was used to generate traffic against the application. The Locust statistics and charts confirmed that the application handled simulated user traffic successfully. The frontend also remained accessible while the test was running.

### 5. Azure Deployment
Azure CLI was configured successfully, and the Azure for Students subscription was activated. Resource groups were created successfully. However, deployment to both Azure Container Instances and Azure Kubernetes Service could not be completed because the subscription policy blocked the requested resources with the error `RequestDisallowedByAzure`.

### 6. AWS ECS Fargate Deployment
AWS CLI and `eksctl` were installed and configured. An IAM user was created for CLI access, and authentication was verified successfully. The backend task definition was registered, an ECS cluster was created, and the backend container was launched using AWS Fargate. The backend task reached the `RUNNING` state, and the `/api/health` endpoint returned a successful response, confirming that the application was running correctly on AWS.

### 7. AWS EKS Deployment
An Amazon EKS cluster was created successfully using `eksctl`. The frontend deployment and LoadBalancer service worked correctly, and an external AWS hostname was assigned. The frontend Pods reached the `Running` state. However, the backend Pods remained in the `Pending` state because the persistent volume claim `backend-pvc` could not be bound. The cluster reported that no persistent volumes were available and that no storage class was set for the claim.

## Challenges Encountered
Several deployment issues were encountered during the lab:
- Local HPA autoscaling could not be fully demonstrated because the Metrics API was not available.
- Azure deployments were blocked by subscription policy restrictions.
- In Amazon EKS, the backend deployment could not complete because the persistent volume claim remained pending.
- Autoscaling metrics in EKS were also not fully available during the captured run.

## Key Learning Outcomes
This lab showed how the same application can move from a local Docker setup to Kubernetes and then to cloud platforms. It demonstrated the importance of orchestration features such as self-healing, service exposure, and load testing. It also showed that cloud deployment depends not only on application code, but also on cloud account permissions, regional policies, networking configuration, storage availability, and metrics support.

## Conclusion
Overall, the lab successfully demonstrated local containerization, Kubernetes deployment, self-healing, and load testing. Cloud deployment was partially successful: AWS ECS Fargate worked correctly, while Azure and Amazon EKS revealed important real-world limitations related to subscription policies and persistent storage configuration. The lab provided practical experience in deploying, testing, troubleshooting, and evaluating a cloud-native application across multiple environments.
