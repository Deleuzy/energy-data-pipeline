// Azure Container Apps for energy-data-pipeline: one environment, two apps
// (staging and production). Consumption plan, scale to zero, so idle cost is 0.
// Deployed once by infra/setup_azure.sh; after that CD only swaps the image.

param location string = resourceGroup().location
@description('Image to start with. CD replaces it on every release.')
param image string = 'ghcr.io/deleuzy/energy-data-pipeline:production'

resource env 'Microsoft.App/managedEnvironments@2024-03-01' = {
  name: 'edp-env'
  location: location
  // No Log Analytics workspace, to keep the cost at zero. Use
  // `az containerapp logs show` for live logs.
  properties: {}
}

resource apps 'Microsoft.App/containerApps@2024-03-01' = [for name in ['staging', 'production']: {
  name: 'edp-${name}'
  location: location
  properties: {
    managedEnvironmentId: env.id
    configuration: {
      activeRevisionsMode: 'Single'
      ingress: {
        external: true
        targetPort: 8000
        transport: 'auto'
      }
    }
    template: {
      containers: [
        {
          name: 'api'
          image: image
          resources: { cpu: json('0.25'), memory: '0.5Gi' }
          probes: [
            {
              type: 'Readiness'
              httpGet: { path: '/health', port: 8000 }
              periodSeconds: 10
            }
          ]
        }
      ]
      scale: { minReplicas: 0, maxReplicas: 1 }
    }
  }
}]

output stagingUrl string = 'https://${apps[0].properties.configuration.ingress.fqdn}'
output productionUrl string = 'https://${apps[1].properties.configuration.ingress.fqdn}'
