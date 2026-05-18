# Lab 07 – Kubernetes Basics

**Module:** Cloud Data Center  
**Student:** Elizaveta Safronenko  
**Student Number:** C00290978  


## Objective
The objective of this lab was to explore the basic functionality of Kubernetes using Minikube and kubectl. The lab focused on creating a cluster, deploying an application, exposing it with a Service, scaling replicas, testing load balancing, and performing updates with rollback.

## Tools Used
- Minikube
- kubectl
- Docker driver
- Kubernetes Bootcamp sample application

## Tasks Completed
- Started a local Kubernetes cluster with Minikube
- Checked cluster status and node availability
- Created a Deployment for the application
- Verified running Pods and Deployment status
- Exposed the application using a NodePort Service
- Accessed the application through the generated URL
- Scaled the Deployment up and down
- Confirmed load balancing across multiple replicas
- Updated the application to a new version
- Simulated a failed update using an invalid image version
- Rolled back to the previous working version

## Key Learning Outcomes
This lab helped me understand how Kubernetes manages containerized applications using Deployments, ReplicaSets, Pods, and Services. I also learned how scaling, rolling updates, failed updates, and rollback work in practice.

## Screenshots
Screenshots of each completed task are included in the lab report.

## Conclusion
This lab provided practical experience with the core features of Kubernetes, including deployment, scaling, service exposure, load balancing, and recovery from failed updates.