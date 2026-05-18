# Cloud Data Center Lab 10 — Microsoft Azure Deployment
# Student: Safronenko Elizaveta
# C00290978

# Cloud Data Center Lab 10 — Microsoft Azure Deployment

## Overview

This lab focused on provisioning and validating a Microsoft Azure environment for a cloud-hosted application workflow. The work covered core Azure infrastructure domains including resource management, virtual machines, networking, storage, containerization, Azure Container Registry (ACR), and Azure Container Instances (ACI). The lab guide defined eight sections: Azure environment setup, virtual machines, networking, storage, VM Scale Sets and load balancing, Docker and ACR, ACI and multi-container deployment, and teardown with cost management. :contentReference[oaicite:0]{index=0}

The main objective of the lab was to deploy and validate a custom Python-based application in Azure, containerize it with Docker, push the image to ACR, and run it in Azure services while also demonstrating wider Azure infrastructure components such as VMs, VNets, NSGs, storage services, and load balancing concepts. :contentReference[oaicite:1]{index=1}

---

## What Was Completed

### Section 1 — Azure Environment Setup
A shared resource group named `cdc-Section-rg` was created and used across the lab. Resource tags were applied for tracking and cost awareness, and RBAC/IAM configuration was reviewed at the resource group scope. The guide explicitly required a shared resource group, tagging, and RBAC familiarity in this section. :contentReference[oaicite:2]{index=2}

### Section 2 — Provisioning Virtual Machines
A Linux virtual machine named `cdc-linux-vm` was deployed and configured. SSH access was used to install and run Nginx, and an additional managed data disk was attached, formatted, and mounted to `/data`. This aligns with the Section 2 checkpoint in the guide. :contentReference[oaicite:3]{index=3}

### Section 3 — Azure Networking Fundamentals
A custom virtual network `cdc-vnet` was created with:
- `public-subnet` (`10.0.1.0/24`)
- `private-subnet` (`10.0.2.0/24`)

A Network Security Group `cdc-nsg` was configured with inbound rules for HTTP (80) and SSH (22), and the NSG was associated with the public subnet. A public DNS label was also assigned and tested. The guide defined these as the core networking requirements for Section 3. :contentReference[oaicite:4]{index=4}

### Section 4 — Azure Storage Services
An Azure Storage Account was created using:
- `Standard_LRS`
- `StorageV2`
- `Hot` access tier

A blob container was created, a test file was uploaded and downloaded successfully, a SAS token was generated, and an Azure File Share (`cdc-share`) was created and mounted on the Linux VM. The guide also notes that the storage script contains a typo and may require correction, which was taken into account during validation. :contentReference[oaicite:5]{index=5}

### Section 6 — Containerizing Apps with Docker
A simple Flask application was developed and containerized using Docker. The Docker image was built locally, tested successfully, and then pushed to Azure Container Registry. A private ACR was created with the admin user enabled, which matches both the guide and the verification logic for Section 6. 

### Section 7 — Docker Scaling & Load Balancing on Azure
The Flask image stored in ACR was deployed to Azure Container Instances as a public container instance with an assigned FQDN. A multi-container YAML definition (`multicontainer.yaml`) was also created and used to deploy a container group with at least two containers, following the sidecar pattern. The guide treats AKS as optional in this section, so the ACI and multi-container parts were the main required tasks. 

---

## Known Limitations

### Section 5 — VM Scale Sets & Load Balancing
Section 5 could not be fully completed under the active Azure for Students subscription. The guide required deployment of `cdc-vmss` using `Standard_D2s_v5`, together with `cdc-lb`, a health probe, load balancing rule, and autoscale rules. However, deployment attempts were blocked by Azure subscription-level quota and regional availability restrictions for the DSv5 VM family. The guide itself identifies VM size availability in a chosen region as a common reason for VMSS deployment failure. 

For this reason, Section 5 should be interpreted as **environment-limited**, not as an implementation failure.

---

## About the Verification Script

The provided verification script was used as a **supplementary validation tool only**. During testing, it produced inconsistent results in this environment, including false-negative checks despite the corresponding Azure resources being present and correctly deployed. In addition, the guide explicitly notes that the verification/bash script contains at least one intentional typo in the storage section, which may require correction. :contentReference[oaicite:9]{index=9}

The script itself also relies on Azure CLI queries and section-based report generation, but in this environment it did not always reflect the actual deployed state reliably. 

Therefore, final validation for the lab was confirmed using:
- direct Azure CLI checks
- Azure Portal screenshots
- deployed resource inspection
- functional evidence such as browser tests, SSH access, storage mount output, container logs, and ACR/ACI status

rather than relying solely on the script output. This approach remains consistent with the lab deliverables, which require screenshots, a validation summary, and an overall conclusion with topology/architecture evidence. :contentReference[oaicite:11]{index=11}

---

## Files Included

This submission includes the main working files created during the lab, such as:

- `app.py` — simple Flask web application
- `requirements.txt` — Python dependency definition
- `Dockerfile` — Docker build instructions for the Flask app
- `cloud-init.txt` — VM/VMSS initialization script
- `multicontainer.yaml` — ACI multi-container deployment file
- verification-related helper files used to test the provided lab script
- screenshots from Azure CLI and Azure Portal for each completed section

These files correspond directly to the tasks described in the lab guide for Docker, storage, networking, ACI, and validation. 

---

## Validation Approach

Validation was performed using a combination of:
- Azure CLI commands
- Azure Portal resource inspection
- functional runtime checks

Examples of direct validation included:
- confirming resource group existence and tags
- checking VM state, public IP, and mounted disks
- validating VNet, subnet ranges, and NSG rules
- verifying blob upload/download and Azure File Share mount
- confirming ACR repositories and pushed image tags
- testing container execution on the VM
- checking ACI runtime state, logs, FQDN, and multi-container deployment

This validation approach was used because it gave more reliable evidence than the verification script in the current environment.

---

## Conclusion

This lab successfully demonstrated the end-to-end setup of an Azure-based cloud environment for a custom application workflow. The completed work covered resource organization, RBAC awareness, virtual machines, networking, storage services, Docker containerization, private image hosting in ACR, and serverless container deployment in ACI. These outcomes match the main objective of the lab, which was to provision, deploy, and validate a custom application in Microsoft Azure. :contentReference[oaicite:13]{index=13}

Most sections were completed successfully and validated through Azure CLI and Azure Portal evidence. The main exception was Section 5, where the required VM Scale Set deployment was blocked by Azure subscription quota and VM family availability limits rather than by a configuration or implementation error. Overall, the lab achieved its intended learning outcomes across compute, networking, storage, containers, registry usage, and cloud cost awareness. 