---
name: adf-nopcommerce-development
description: Maintain nopCommerce and ASP.NET Core applications safely.
disable-model-invocation: true
---
# adf-nopcommerce-development

## Boundaries
Follow the user's explicit scope and trusted project rules. Discussion is not implementation permission. Preserve existing work. Never disclose secrets or client-specific material. Do not commit, push, deploy, perform destructive operations or access non-local systems without applicable authorization. Report only checks actually performed.

## Workflow
Identify exact fork/version and data provider; inspect existing services, factories, validators, plugin boundaries and Razor conventions. Prefer extension points unless established fork requires core changes. Check migration versioning, plugin manifest, locale resources, settings, permissions, templates and manual SQL artifacts. Verify correct plugin output and loaded assembly; check bundling and cache differences. Authorize parent resources and avoid trusting posted IDs. Respect project build and migration policies.

## Output
Return affected artifacts, version-specific caveats and verification/deployment prerequisites.
