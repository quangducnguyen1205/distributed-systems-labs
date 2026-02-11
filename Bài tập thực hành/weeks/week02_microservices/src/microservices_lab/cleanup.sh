#!/bin/bash
# cleanup.sh - Clean up all microservices lab resources

set -e

echo "=== Microservices Lab Cleanup Script ==="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

print_status() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    echo -e "${RED}✗${NC} kubectl not found. Please install kubectl first."
    exit 1
fi

# Ask for confirmation
echo "This will delete all microservices lab resources:"
echo "  - users-deploy deployment and service"
echo "  - catalog-deploy deployment and service"
echo "  - orders-deploy deployment and service"
echo "  - micro-ingress ingress"
echo ""
read -p "Are you sure you want to continue? (y/N): " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cleanup cancelled."
    exit 0
fi

echo ""
echo "Deleting resources..."
echo ""

# Delete ingress first
echo "1. Deleting Ingress gateway..."
kubectl delete -f gateway-ingress.yaml --ignore-not-found=true
print_status "Ingress gateway deleted"

# Delete services and deployments
echo ""
echo "2. Deleting Orders service..."
kubectl delete -f orders-deploy.yaml --ignore-not-found=true
print_status "Orders service deleted"

echo ""
echo "3. Deleting Catalog service..."
kubectl delete -f catalog-deploy.yaml --ignore-not-found=true
print_status "Catalog service deleted"

echo ""
echo "4. Deleting Users service..."
kubectl delete -f users-deploy.yaml --ignore-not-found=true
print_status "Users service deleted"

echo ""
print_status "Cleanup complete!"
echo ""
print_warning "Note: If you added 'micro.local' to /etc/hosts, you may want to remove it manually."
