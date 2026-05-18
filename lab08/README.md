# Lab 08 — Introduction to Service Mesh with Istio
# Student: Safronenko Elizaveta
# C00290978

## Overview
In this lab, Istio was installed on a Minikube cluster, the Bookinfo sample application was deployed, exposed through an Istio Ingress Gateway, observed in Kiali, and configured with traffic management rules. 

## Tools
- Minikube
- kubectl
- istioctl
- PowerShell
- Kiali

## Tasks Completed

### Task A  Install Istio
- Installed Istio using the demo profile
- Verified `istio-system` pods
- Enabled automatic sidecar injection in the `default` namespace 

### Task B  Deploy Bookinfo
- Deployed `bookinfo.yaml`
- Verified all Pods were `2/2`
- Confirmed internal service communication using `curl` from the `ratings` Pod to `productpage` 

### Task C Expose Application
- Applied `bookinfo-gateway.yaml`
- Started `minikube tunnel`
- Accessed the app through the Istio Ingress Gateway
- Validated config with `istioctl analyze` 

### Task D Observe the Mesh
- Installed Istio add-ons
- Opened Kiali dashboard
- Observed live traffic between `productpage`, `details`, `reviews`, and `ratings` 

### Task E Apply Traffic Rules
- Applied `DestinationRule`
- Routed all traffic to `v1`
- Tested user-based routing for `jason`
- Applied 50/50 split between `reviews v1` and `reviews v3` 

## Key Files
- `samples/bookinfo/platform/kube/bookinfo.yaml`
- `samples/bookinfo/networking/bookinfo-gateway.yaml`
- `samples/bookinfo/networking/destination-rule-all.yaml`
- `samples/bookinfo/networking/virtual-service-all-v1.yaml`
- `samples/bookinfo/networking/virtual-service-reviews-test-v2.yaml`
- `virtual-service-reviews-50-v3.yaml` 

## Screenshots Included
- Istio control plane pods running
- Sidecar injection label
- Bookinfo Pods showing `2/2`
- `curl` output returning product page title
- Bookinfo page through gateway
- `istioctl analyze` output
- Kiali Graph
- Traffic split between `reviews v1` and `reviews v3` 

## Cleanup
```powershell
kubectl delete -f samples/bookinfo/platform/kube/bookinfo.yaml
kubectl delete -f samples/bookinfo/networking/bookinfo-gateway.yaml
kubectl delete -f samples/bookinfo/networking/destination-rule-all.yaml
kubectl delete -f samples/addons
istioctl uninstall --purge -y
kubectl delete namespace istio-system
kubectl label namespace default istio-injection-