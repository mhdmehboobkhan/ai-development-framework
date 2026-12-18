# WordPress guide

Figma is optional. Choose the master for a complete site; choose a specialist for a bounded task.

| Input | Mode |
|---|---|
| Business brief and assets | direct |
| Unapproved creative concept | prototype |
| Existing website | redesign |
| Approved artboards or Figma | design |
| Unfinished project | continue |


```text
/adf-wordpress-mvp-build direct
Business: [name]
Requirements: [brief]
Assets: [attachments]
Build a premium editable site. Present a working homepage before rolling out remaining pages.
```


```text
/adf-wordpress-mvp-build redesign
Existing site: [URL]
Inventory content and URLs, propose a new visual direction and preserve functionality and SEO.
```


```text
/adf-wordpress-mvp-build prototype
Create a local responsive HTML prototype for this brief. Wait for design approval before theme implementation.
```


```text
/adf-wordpress-mvp-build design
Approved design: [URL or export]
Inspect all artboards and implement all authorized routes and interactions. Complete the MVP autonomously; do not deploy.
```


```text
/adf-wordpress-mvp-build continue
Reconcile actual implementation against the approved design and route inventory; finish missing states.
```

## Specialists
- /adf-wordpress-ui-design: brand direction, typography, composition, responsive and interaction quality.
- /adf-wordpress-architecture: ACF/SCF, CPTs, relationships, settings, reusable sections and editor experience.
- /adf-wordpress-development: existing theme/plugin/Elementor issues, content safety and cache-aware maintenance.
The master explicitly reads sibling specialist instructions; no need to invoke all four. Respect existing stack; ACF and SCF are alternatives, not mandatory simultaneous installs.

## Review
Check all routes, editable content, real assets, responsive screenshots, long/empty content, keyboard, forms, errors, SEO and actual integration behavior. Missing services remain labeled previews or unavailable, never fake success. Do not publish without approval. Keep client documents in authorized project storage, not shared skills.
