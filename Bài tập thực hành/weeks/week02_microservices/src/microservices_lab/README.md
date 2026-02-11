# Microservices Lab - Kubernetes Configuration

This directory contains Kubernetes manifests for a simple microservices architecture with three services and an Ingress gateway.

## Architecture

```
                    Internet
                        ↓
                 [micro.local]
                        ↓
                  micro-ingress
                  (Ingress)
                        ↓
        ┌───────────────┼───────────────┐
        ↓               ↓               ↓
   /users          /catalog        /orders
        ↓               ↓               ↓
   users-svc      catalog-svc     orders-svc
   (ClusterIP)    (ClusterIP)     (ClusterIP)
        ↓               ↓               ↓
  users-deploy   catalog-deploy  orders-deploy
  (nginx:latest) (nginx:latest)  (nginx:latest)
```

## Services

### 1. Users Service
- **Deployment**: `users-deploy`
- **Service**: `users-svc`
- **Replicas**: 1
- **Container**: nginx:latest
- **Port**: 80
- **Access Path**: `/users`

### 2. Catalog Service
- **Deployment**: `catalog-deploy`
- **Service**: `catalog-svc`
- **Replicas**: 1
- **Container**: nginx:latest
- **Port**: 80
- **Access Path**: `/catalog`

### 3. Orders Service
- **Deployment**: `orders-deploy`
- **Service**: `orders-svc`
- **Replicas**: 1
- **Container**: nginx:latest
- **Port**: 80
- **Access Path**: `/orders`

## Ingress Gateway

- **Name**: `micro-ingress`
- **Host**: `micro.local`
- **Annotation**: `nginx.ingress.kubernetes.io/rewrite-target: /`
- **Routes**:
  - `/users` → users-svc:80
  - `/catalog` → catalog-svc:80
  - `/orders` → orders-svc:80

## Files

```
microservices_lab/
├── users-deploy.yaml       # Users service deployment and service
├── catalog-deploy.yaml     # Catalog service deployment and service
├── orders-deploy.yaml      # Orders service deployment and service
└── gateway-ingress.yaml    # Ingress gateway configuration
```

## Prerequisites

- Kubernetes cluster (minikube, kind, or cloud provider)
- kubectl CLI tool
- NGINX Ingress Controller installed

### Install NGINX Ingress Controller (if not already installed)

For Minikube:
```bash
minikube addons enable ingress
```

For other Kubernetes clusters:
```bash
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.8.2/deploy/static/provider/cloud/deploy.yaml
```

## Deployment

### 1. Deploy All Services

Deploy all three microservices:

```bash
kubectl apply -f users-deploy.yaml
kubectl apply -f catalog-deploy.yaml
kubectl apply -f orders-deploy.yaml
```

Or deploy all at once:
```bash
kubectl apply -f users-deploy.yaml -f catalog-deploy.yaml -f orders-deploy.yaml
```

### 2. Deploy Ingress Gateway

```bash
kubectl apply -f gateway-ingress.yaml
```

### 3. Verify Deployments

Check deployments:
```bash
kubectl get deployments
```

Expected output:
```
NAME             READY   UP-TO-DATE   AVAILABLE   AGE
users-deploy     1/1     1            1           1m
catalog-deploy   1/1     1            1           1m
orders-deploy    1/1     1            1           1m
```

Check services:
```bash
kubectl get services
```

Expected output:
```
NAME          TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
users-svc     ClusterIP   10.96.xxx.xxx   <none>        80/TCP    1m
catalog-svc   ClusterIP   10.96.xxx.xxx   <none>        80/TCP    1m
orders-svc    ClusterIP   10.96.xxx.xxx   <none>        80/TCP    1m
```

Check ingress:
```bash
kubectl get ingress
```

Expected output:
```
NAME            CLASS   HOSTS         ADDRESS         PORTS   AGE
micro-ingress   nginx   micro.local   192.168.xx.xx   80      1m
```

### 4. Configure Local DNS

Add the following entry to your `/etc/hosts` file:

```bash
# For Minikube
echo "$(minikube ip) micro.local" | sudo tee -a /etc/hosts

# For other clusters (get the ingress IP first)
kubectl get ingress micro-ingress -o jsonpath='{.status.loadBalancer.ingress[0].ip}'
# Then add: <INGRESS_IP> micro.local
```

## Testing

### Test the Services

```bash
# Test users service
curl http://micro.local/users

# Test catalog service
curl http://micro.local/catalog

# Test orders service
curl http://micro.local/orders
```

### Test with Headers (verbose)

```bash
curl -v http://micro.local/users
curl -v http://micro.local/catalog
curl -v http://micro.local/orders
```

## Monitoring

### View Logs

```bash
# Users service logs
kubectl logs -l app=users

# Catalog service logs
kubectl logs -l app=catalog

# Orders service logs
kubectl logs -l app=orders
```

### Describe Resources

```bash
# Describe deployments
kubectl describe deployment users-deploy
kubectl describe deployment catalog-deploy
kubectl describe deployment orders-deploy

# Describe services
kubectl describe service users-svc
kubectl describe service catalog-svc
kubectl describe service orders-svc

# Describe ingress
kubectl describe ingress micro-ingress
```

## Scaling

Scale deployments up or down:

```bash
# Scale users service to 3 replicas
kubectl scale deployment users-deploy --replicas=3

# Scale catalog service to 2 replicas
kubectl scale deployment catalog-deploy --replicas=2

# Scale orders service to 5 replicas
kubectl scale deployment orders-deploy --replicas=5
```

## Cleanup

Remove all resources:

```bash
kubectl delete -f gateway-ingress.yaml
kubectl delete -f users-deploy.yaml
kubectl delete -f catalog-deploy.yaml
kubectl delete -f orders-deploy.yaml
```

Or delete all at once:
```bash
kubectl delete -f .
```

## Troubleshooting

### Pods not starting

Check pod status:
```bash
kubectl get pods
kubectl describe pod <pod-name>
```

### Ingress not working

1. Verify NGINX Ingress Controller is running:
```bash
kubectl get pods -n ingress-nginx
```

2. Check ingress logs:
```bash
kubectl logs -n ingress-nginx <ingress-controller-pod-name>
```

3. Verify DNS resolution:
```bash
ping micro.local
```

### Services unreachable

1. Check service endpoints:
```bash
kubectl get endpoints
```

2. Test service directly (port-forward):
```bash
kubectl port-forward service/users-svc 8080:80
curl http://localhost:8080
```

## Next Steps

To make this a real microservices application:

1. **Replace nginx with actual services**: Build custom Docker images for each service
2. **Add databases**: Deploy MongoDB, PostgreSQL, or other databases
3. **Implement service communication**: Use HTTP REST or gRPC between services
4. **Add ConfigMaps and Secrets**: Store configuration and sensitive data
5. **Set up monitoring**: Deploy Prometheus and Grafana
6. **Add service mesh**: Consider Istio or Linkerd for advanced traffic management
7. **Implement CI/CD**: Automate deployments with GitOps (ArgoCD, Flux)

## Resources

- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [NGINX Ingress Controller](https://kubernetes.github.io/ingress-nginx/)
- [Kubernetes Best Practices](https://kubernetes.io/docs/concepts/configuration/overview/)
