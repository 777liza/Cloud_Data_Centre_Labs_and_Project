# Lab 06 — Advanced Container Operations (Docker)

**Module:** Cloud Data Center  
**Student:** Elizaveta Safronenko  
**Student Number:** C00290978  

## Overview
This repository contains my work for Lab 06. The lab demonstrates:
- Publishing container ports
- Overriding container defaults (env vars, CMD, resource limits)
- Using Docker volumes for persistence
- Using bind mounts for live file sharing
- Running multi-container apps with Docker Compose

## Requirements
- Docker Desktop installed and running
- Windows PowerShell (or terminal)
- Internet connection (to pull images)

## Tasks Summary
### Task A — Publishing Ports (Nginx)
- Ran Nginx and exposed port `8080 -> 80`
- Verified via browser `http://localhost:8080`
- Tested random host port publishing (`-p 80`)

### Task B — Overriding Defaults
- Started PostgreSQL with custom `POSTGRES_USER` and `POSTGRES_PASSWORD`
- Verified env vars inside container
- Overrode Ubuntu default command
- Applied memory limit to Nginx (`--memory=256m`)

### Task C — Volumes
- Created a named volume and wrote a file to it
- Removed container and confirmed the data persisted

### Task D — Bind Mounts
- Mounted a local folder into Nginx web root
- Confirmed changes on host were reflected immediately in the container

### Task E — Docker Compose
- Used `docker-compose.yml` to run Nginx + PostgreSQL
- Verified both services with `docker compose ps` and browser
