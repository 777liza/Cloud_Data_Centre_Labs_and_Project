# Cloud-Based Student Project Submission System

## Project Overview

This project is a cloud-based student project submission system developed for the Cloud Data Centre module. The system allows students to upload project files, while lecturers and administrators can review submissions and update their status.

The main aim of the project is to demonstrate how a simple local web application can be deployed as a containerised cloud application using AWS services.

## Main Features

- Student login and project file upload
- Lecturer/admin submission review workflow
- Submission status updates
- File storage using Amazon S3
- Metadata storage using PostgreSQL
- Audit logging for key user actions
- Health endpoint for checking application and database status
- Docker-based deployment on AWS EC2

## Technologies Used

- Python
- Flask
- Docker
- Docker Compose
- PostgreSQL
- Amazon Web Services
- AWS EC2
- Amazon S3
- AWS IAM
- Ubuntu Server
- HTML / Bootstrap

## Cloud Architecture

The system separates the main responsibilities between different components:

- AWS EC2 provides the cloud compute environment.
- Docker runs the Flask application and PostgreSQL database as containers.
- PostgreSQL stores structured data such as users, uploads, statuses and audit logs.
- Amazon S3 stores uploaded project files.
- The Flask application stores only the S3 object key in PostgreSQL, not the file itself.

## User Roles

The system supports three main user roles:

- Student: can log in, upload files and view their own submissions.
- Lecturer: can view submissions and update submission status.
- Admin: can manage and review submissions.

## Running the Project

Clone the repository:

```bash
git clone <repository-url>
cd cloud-submission-app