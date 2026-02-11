# Microservices Lab - Quick Start Guide

## 📁 Project Structure

```
microservices_lab/
├── users-deploy.yaml       # Users microservice (Deployment + Service)
├── catalog-deploy.yaml     # Catalog microservice (Deployment + Service)
├── orders-deploy.yaml      # Orders microservice (Deployment + Service)
├── gateway-ingress.yaml    # Ingress gateway for routing
├── deploy.sh               # Automated deployment script
├── cleanup.sh              # Automated cleanup script
└── README.md               # Detailed documentation
```

## 🚀 Quick Deployment

### Option 1: Automated Deployment (Recommended)

```bash
cd microservices_lab
./deploy.sh
```

The script will:
- ✅ Deploy all three microservices
- ✅ Deploy the Ingress gateway
- ✅ Wait for pods to be ready
- ✅ Show deployment status
- ✅ Provide configuration instructions

### Option 2: Manual Deployment

```bash
cd microservices_lab

# Deploy services
kubectl apply -f users-deploy.yaml
kubectl apply -f catalog-deploy.yaml
kubectl apply -f orders-deploy.yaml

# Deploy ingress
kubectl apply -f gateway-ingress.yaml

# Check status
kubectl get all
kubectl get ingress
```

## 🌐 Configure Access

### For Minikube:
```bash
echo "$(minikube ip) micro.local" | sudo tee -a /etc/hosts
```

### For Other Clusters:
```bash
# Get ingress IP
kubectl get ingress micro-ingress

# Add to /etc/hosts
echo "<INGRESS_IP> micro.local" | sudo tee -a /etc/hosts
```

## 🧪 Test the Services

```bash
# Test users service
curl http://micro.local/users

# Test catalog service
curl http://micro.local/catalog

# Test orders service
curl http://micro.local/orders
```

## 📊 Architecture Overview

```
┌─────────────────────────────────────────┐
│         Internet / Client               │
└──────────────┬──────────────────────────┘
               │
               │ http://micro.local/...
               ▼
┌──────────────────────────────────────────┐
│        NGINX Ingress Controller          │
│          (micro-ingress)                 │
│                                          │
│  Routes:                                 │
│  • /users   → users-svc:80              │
│  • /catalog → catalog-svc:80            │
│  • /orders  → orders-svc:80             │
└──────┬──────────┬──────────┬────────────┘
       │          │          │
       ▼          ▼          ▼
   ┌────────┐ ┌──────────┐ ┌─────────┐
   │users-  │ │catalog-  │ │orders-  │
   │svc     │ │svc       │ │svc      │
   │        │ │          │ │         │
   │ClusterIP│ │ClusterIP│ │ClusterIP│
   └───┬────┘ └────┬─────┘ └────┬────┘
       │           │             │
       ▼           ▼             ▼
   ┌────────┐ ┌──────────┐ ┌─────────┐
   │users-  │ │catalog-  │ │orders-  │
   │deploy  │ │deploy    │ │deploy   │
   │        │ │          │ │         │
   │nginx:  │ │nginx:    │ │nginx:   │
   │latest  │ │latest    │ │latest   │
   │        │ │          │ │         │
   │1 pod   │ │1 pod     │ │1 pod    │
   └────────┘ └──────────┘ └─────────┘
```

## 📝 Resource Specifications

### Deployments

| Service | Name           | Image        | Replicas | Port |
|---------|---------------|--------------|----------|------|
| Users   | users-deploy  | nginx:latest | 1        | 80   |
| Catalog | catalog-deploy| nginx:latest | 1        | 80   |
| Orders  | orders-deploy | nginx:latest | 1        | 80   |

### Services

| Service | Name        | Type      | Selector   | Port Mapping |
|---------|-------------|-----------|------------|--------------|
| Users   | users-svc   | ClusterIP | app: users | 80 → 80      |
| Catalog | catalog-svc | ClusterIP | app: catalog| 80 → 80     |
| Orders  | orders-svc  | ClusterIP | app: orders | 80 → 80     |

### Ingress

| Property | Value |
|----------|-------|
| Name     | micro-ingress |
| Host     | micro.local |
| Paths    | /users, /catalog, /orders |
| Backend  | Corresponding ClusterIP services |

## 🔧 Common Commands

### View Resources
```bash
kubectl get deployments
kubectl get services
kubectl get ingress
kubectl get pods
```

### View Logs
```bash
kubectl logs -l app=users
kubectl logs -l app=catalog
kubectl logs -l app=orders
```

### Scale Services
```bash
kubectl scale deployment users-deploy --replicas=3
kubectl scale deployment catalog-deploy --replicas=2
kubectl scale deployment orders-deploy --replicas=5
```

### Port Forward (for testing without Ingress)
```bash
kubectl port-forward service/users-svc 8080:80
kubectl port-forward service/catalog-svc 8081:80
kubectl port-forward service/orders-svc 8082:80
```

## 🧹 Cleanup

### Option 1: Automated Cleanup (Recommended)

```bash
./cleanup.sh
```

### Option 2: Manual Cleanup

```bash
kubectl delete -f gateway-ingress.yaml
kubectl delete -f users-deploy.yaml
kubectl delete -f catalog-deploy.yaml
kubectl delete -f orders-deploy.yaml
```

## 🎯 Next Steps

1. **Replace nginx with real services**: Build custom Docker images
2. **Add environment variables**: Use ConfigMaps and Secrets
3. **Implement health checks**: Add liveness and readiness probes
4. **Add resource limits**: Set CPU and memory limits
5. **Configure persistent storage**: Add PersistentVolumeClaims
6. **Set up monitoring**: Deploy Prometheus and Grafana
7. **Implement service mesh**: Add Istio or Linkerd

## 📚 Resources

- Full documentation: See `README.md`
- Kubernetes docs: https://kubernetes.io/docs/
- NGINX Ingress: https://kubernetes.github.io/ingress-nginx/

## ✅ Checklist

- [ ] Kubernetes cluster running
- [ ] kubectl installed and configured
- [ ] NGINX Ingress Controller installed
- [ ] Services deployed
- [ ] Ingress gateway configured
- [ ] /etc/hosts updated with micro.local
- [ ] Services tested and working

---

**Created**: October 2025  
**Version**: 1.0  
**Status**: Ready for deployment
