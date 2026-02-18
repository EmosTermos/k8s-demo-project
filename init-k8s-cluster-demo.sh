#!/usr/bin/env bash
set -euo pipefail

CLUSTER_NAME="k8s-demo"
KIND_NODE_IMAGE="kindest/node:v1.30.0"

apt-get install curl gpg apt-transport-https -y
curl -fsSL https://packages.buildkite.com/helm-linux/helm-debian/gpgkey | gpg --dearmor | sudo tee /usr/share/keyrings/helm.gpg > /dev/null
echo "deb [signed-by=/usr/share/keyrings/helm.gpg] https://packages.buildkite.com/helm-linux/helm-debian/any/ any main" | sudo tee /etc/apt/sources.list.d/helm-stable-debian.list
apt-get update
apt-get install helm

kind delete cluster --name "$CLUSTER_NAME" || true
kind create cluster --name "$CLUSTER_NAME" \
  --image "$KIND_NODE_IMAGE" \
  --config infra/cluster/kind-config.yaml

kubectl config use-context "kind-$CLUSTER_NAME"
kubectl get nodes

helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo add argocd https://argoproj.github.io/argo-helm
helm repo update

helm upgrade --install ingress-nginx ingress-nginx/ingress-nginx -n ingress-nginx --set controller.service.type=ClusterIP
helm upgrade --install argocd argocd -n argocd --create-namespace

docker build -t k8s-demo-api:local app/api
docker build -t k8s-demo-worker:local app/worker
docker build -t k8s-demo-frontend:local app/frontend

kind load docker-image k8s-demo-api:local --name k8s-demo
kind load docker-image k8s-demo-worker:local --name k8s-demo
kind load docker-image k8s-demo-frontend:local --name k8s-demo

kubectl apply -k infra/kustomize/overlays/local