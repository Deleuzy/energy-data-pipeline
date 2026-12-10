#!/usr/bin/env bash
# One-time Azure setup. Run after `az login`. It creates:
#   * resource group rg-edp with the Container Apps from main.bicep
#   * an app registration that GitHub Actions logs in as through OIDC
#     (federated credentials for the staging and production environments,
#     so no client secret exists anywhere)
#   * a Contributor role for that identity on rg-edp only
#   * GitHub repository variables the CD workflow reads
# Cost: Container Apps consumption plan with scale to zero stays inside the
# monthly free grant for a demo like this.
set -euo pipefail
repo="Deleuzy/energy-data-pipeline"
rg="rg-edp"
location="${LOCATION:-swedencentral}"

az provider register -n Microsoft.App --wait
az group create -n "$rg" -l "$location" -o none
az deployment group create -g "$rg" -f "$(dirname "$0")/main.bicep" -o table

sub=$(az account show --query id -o tsv)
tenant=$(az account show --query tenantId -o tsv)
appid=$(az ad app create --display-name "github-$repo-cd" --query appId -o tsv)
az ad sp create --id "$appid" -o none || true
for envname in staging production; do
  az ad app federated-credential create --id "$appid" --parameters "{
    \"name\": \"gh-$envname\",
    \"issuer\": \"https://token.actions.githubusercontent.com\",
    \"subject\": \"repo:$repo:environment:$envname\",
    \"audiences\": [\"api://AzureADTokenExchange\"]}" -o none
done
az role assignment create --assignee "$appid" --role Contributor \
  --scope "/subscriptions/$sub/resourceGroups/$rg" -o none

gh variable set AZURE_CLIENT_ID -R "$repo" -b "$appid"
gh variable set AZURE_TENANT_ID -R "$repo" -b "$tenant"
gh variable set AZURE_SUBSCRIPTION_ID -R "$repo" -b "$sub"
gh variable set AZURE_RESOURCE_GROUP -R "$repo" -b "$rg"
echo "Done. The next CD run deploys to Azure Container Apps."
