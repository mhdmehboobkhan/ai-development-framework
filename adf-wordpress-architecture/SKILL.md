---
name: adf-wordpress-architecture
description: Design and implement editable WordPress content models, ACF or SCF fields, reusable sections and theme architecture.
disable-model-invocation: true
argument-hint: "[plan|build|review] [brief]"
---
# WordPress architecture
Inspect project instructions, existing theme/plugins, installed versions and approved design. Preserve working architecture. Default to plan/read-only when implementation is not explicitly requested. Read [content model](references/content-model.md), [theme and fields](references/theme-fields.md) and [migration](references/migration.md) as applicable.

## Workflow
1. Inventory pages, recurring entities, cards vs detail fields, relationships, filters, public slugs, global settings and editor tasks. Model reusable cross-page entities as CPTs, page-local repeated content as repeaters, grouping as taxonomies only where useful.
2. Select ACF PRO or Secure Custom Fields according to project; verify actual installed APIs and licensing. Do not install both or duplicate registration. Decide theme JSON vs companion functionality plugin per approved architecture.
3. Propose curated reusable sections, shared heading/settings fields, template hierarchy and default page behavior. Merge look-alike layouts with bounded variants. Use native Posts for blog and native menus.
4. Establish theme settings for branding, navigation, contact/booking, footer/legal, design tokens and utility defaults. Use structured fields and capability checks; do not expose arbitrary CSS/HTML to ordinary editors.
5. Implement approved model with stable prefixed keys, normalized data, context escaping, validation and graceful missing-plugin/empty-field behavior. Use attachment IDs and real content APIs.
6. Migrate using authorized idempotent scripts; preserve editorial changes, URLs and content provenance. Verify editor save, global setting propagation, template routes, empty values, permissions and sample exclusion.
Output: CPT/field map, section inventory, template map, settings, migration/SEO plan, editor guide and evidence.
