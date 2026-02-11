#!/bin/bash
# deploy.sh - Quick deployment script for microservices lab

set -e

echo "=== Microservices Lab Deployment Script ==="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    print_error "kubectl not found. Please install kubectl first."
    exit 1
fi

print_status "kubectl found"

# Check if cluster is accessible
if ! kubectl cluster-info &> /dev/null; then
    print_error "Cannot connect to Kubernetes cluster. Please check your cluster connection."
    exit 1
fi

print_status "Connected to Kubernetes cluster"

# Deploy services
echo ""
echo "Deploying microservices..."
echo ""

echo "1. Deploying Users service..."
kubectl apply -f users-deploy.yaml
print_status "Users service deployed"

echo ""
echo "2. Deploying Catalog service..."
kubectl apply -f catalog-deploy.yaml
print_status "Catalog service deployed"

echo ""
echo "3. Deploying Orders service..."
kubectl apply -f orders-deploy.yaml
print_status "Orders service deployed"

echo ""
echo "4. Deploying Ingress gateway..."
kubectl apply -f gateway-ingress.yaml
print_status "Ingress gateway deployed"

# Wait for deployments to be ready
echo ""
echo "Waiting for deployments to be ready..."
kubectl wait --for=condition=available --timeout=60s deployment/users-deploy
kubectl wait --for=condition=available --timeout=60s deployment/catalog-deploy
kubectl wait --for=condition=available --timeout=60s deployment/orders-deploy

print_status "All deployments are ready!"

# Show status
echo ""
echo "=== Deployment Status ==="
echo ""
echo "Deployments:"
kubectl get deployments
echo ""
echo "Services:"
kubectl get services | grep -E "(NAME|users-svc|catalog-svc|orders-svc)"
echo ""
echo "Ingress:"
kubectl get ingress micro-ingress

# Get ingress IP
echo ""
echo "=== Configuration Instructions ==="
echo ""

INGRESS_IP=$(kubectl get ingress micro-ingress -o jsonpath='{.status.loadBalancer.ingress[0].ip}' 2>/dev/null)

if [ -z "$INGRESS_IP" ]; then
    # Try minikube
    if command -v minikube &> /dev/null; then
        INGRESS_IP=$(minikube ip 2>/dev/null)
        if [ -n "$INGRESS_IP" ]; then
            print_warning "Using Minikube IP: $INGRESS_IP"
        fi
    fi
fi

if [ -n "$INGRESS_IP" ]; then
    echo "Add this line to your /etc/hosts file:"
    echo ""
    echo "  $INGRESS_IP micro.local"
    echo ""
    echo "You can do this by running:"
    echo "  echo \"$INGRESS_IP micro.local\" | sudo tee -a /etc/hosts"
else
    print_warning "Could not determine Ingress IP. Please check manually with:"
    echo "  kubectl get ingress micro-ingress"
fi

echo ""
echo "=== Testing ==="
echo ""
echo "Once you've configured /etc/hosts, test the services:"
echo ""
echo "  curl http://micro.local/users"
echo "  curl http://micro.local/catalog"
echo "  curl http://micro.local/orders"
echo ""

print_status "Deployment complete!"
