# Azure deploy target (optional, not active yet)

The CD workflow deploys to Azure Container Apps as soon as the repository
variable `AZURE_CLIENT_ID` exists. Until then it runs each release on the
GitHub runner (see the main README).

To switch it on:

1. Make the GHCR package `energy-data-pipeline` public (GitHub, Packages,
   Package settings), so Azure can pull it without a registry password.
2. `az login`, then `infra/setup_azure.sh`.

What `setup_azure.sh` creates, and why:

| Thing | Why |
|---|---|
| Resource group `rg-edp` | Everything in one place, easy to delete with `az group delete -n rg-edp` |
| Container Apps environment and apps `edp-staging`, `edp-production` | From `main.bicep`. Consumption plan, 0 to 1 replica, so it costs nothing while idle |
| App registration with federated credentials | GitHub Actions logs in with a short lived OIDC token, only from the `staging` and `production` environments. No secret is stored |
| Contributor on `rg-edp` only | The pipeline can change these apps and nothing else in the subscription |

Not done: no Log Analytics workspace (to stay at zero cost), no custom domain,
no Azure OpenAI or AI Search.
