---
name: figma-code-connect
description: Figma Remote MCP and Code Connect implementation/verification skill ensuring UI changes reuse mapped design-system components, honor design tokens, cover all interactive states, and meet accessibility standards.
---

# Figma & Code Connect Skill

## When to Activate
Activate this skill whenever a ticket links Figma frames/components, modifies UI views, or runs the Product/UX Spec Liaison,Jira & Figma Spec Review Agent, or Visual QA Agent.

## Workflow & Verification Checklist

1. **Inspect Figma Context via Remote MCP First**
   - Fetch node structure, variables/tokens, auto-layout constraints, and Code Connect mappings from the linked Figma URL before creating or editing UI components.
   - Prefer existing Code Connect-mapped design system primitives over raw one-off HTML/CSS primitives.

2. **Design Tokens & Layout Fidelity**
   - Bind spacing, typography, color, border-radius, and elevation to repository design tokens/CSS variables—never hardcode arbitrary hex values or pixel magic numbers when a token exists.
   - Respect responsive behavior across mobile, tablet, and desktop breakpoints using fluid flex/grid layouts matching Figma auto-layout rules.

3. **Complete Interactive State Matrix**
   - Verify implementation of every required state:
     - `default` / populated
     - `loading` / skeleton
     - `empty` (zero-data CTA)
     - `error` / retryable failure
     - `disabled`, `hover`, `focus-visible`

4. **Accessibility (WCAG 2.2 AA)**
   - Ensure semantic landmarks/elements (`button`, `nav`, `dialog`, associated `label`), keyboard navigation + focus management, ARIA attributes where native semantics aren't sufficient, and accessible contrast ratios.
