# Azure DevOps Starter Pack (AKS + ACR + Key Vault + Terraform)

Azure-native mini platform showcasing enterprise-grade deployment patterns:
- Terraform (AzureRM) for IaC
- ACR for container registry
- AKS for Kubernetes runtime
- Key Vault + Secrets Store CSI Driver for secret mounting
- Public LoadBalancer service for API access

## Architecture
- FastAPI container image built locally and pushed to ACR
- AKS pulls image and runs it as a Deployment in `azds` namespace
- Key Vault secret `app-secret` is mounted into pods at `/mnt/secrets/app-secret`
- API reads the secret file and reports presence via `secret_present`

## Prerequisites
- Azure CLI
- Terraform
- Docker
- kubectl
- (Optional) Helm

## Deploy Infra (Terraform)
```bash
cd infra
terraform init
terraform apply
# Azure DevOps Starter Pack (AKS + ACR + Key Vault + Terraform)

Azure-native mini platform showcasing enterprise-grade deployment patterns:
- Terraform (AzureRM) for IaC
- ACR for container registry
- AKS for Kubernetes runtime
- Key Vault + Secrets Store CSI Driver for secret mounting
- Public LoadBalancer service for API access

## Architecture
- FastAPI container image built locally and pushed to ACR
- AKS pulls image and runs it as a Deployment in `azds` namespace
- Key Vault secret `app-secret` is mounted into pods at `/mnt/secrets/app-secret`
- API reads the secret file and reports presence via `secret_present`

## Prerequisites
- Azure CLI
- Terraform
- Docker
- kubectl
- (Optional) Helm

## Deploy Infra (Terraform)
```bash
cd infra
terraform init
terraform apply

Build & Push App

cd app
ACR_SERVER=$(cd ../infra && terraform output -raw acr_login_server)
docker build --no-cache -t "$ACR_SERVER/azds-api:dev" .
docker push "$ACR_SERVER/azds-api:dev"

Deploy to AKS

kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/secretproviderclass.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl -n azds rollout status deploy/azds-api

Test

EXTERNAL_IP=$(kubectl -n azds get svc azds-api-svc -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
curl "http://$EXTERNAL_IP/"
curl "http://$EXTERNAL_IP/health"

Expected:

/health -> {"status":"ok"}

/ -> {"msg":"i am alive","secret_present":true}
