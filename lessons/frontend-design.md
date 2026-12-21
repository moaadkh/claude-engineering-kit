# Design for the Task and the Screen

Use when: designing or changing an interface, layout or interaction.

**For a new screen or redesign, name the user, the decision they need to make and the next action. Sketch the narrow and wide layouts with real content.**

## Give the product a recognizable identity

- Respect approved references and existing components. For new work, choose a visual direction grounded in the audience, product and content. Express it through type, composition, imagery and interaction.
- Cover the logo mentally. Could the page belong to any company? Preserve required branding in the actual output. Replace generic headlines, borrowed dashboard layouts and decorative filler with something specific to this product. Use cards for distinct objects and badges for meaningful status. Avoid putting every section in a rounded box.

## Make hierarchy visible

- **Spacing.** Align content to shared edges. Use a small spacing scale such as 4, 8, 12, 16, 24, 32 and 48 px. Keep labels close to their values. Leave more space between groups than within them.
- **Typography.** Choose a readable family with character and support for every required script. Define roles for headings, body, labels and data. Start body text around 16 px with 1.5 line height. Aim for 45–75 characters per line in Latin prose. Check real translations in the rendered output. In right-to-left layouts inspect mixed-direction numbers, code and operators at line breaks.
- **Color.** Assign reusable colors to surfaces, text, actions, focus and feedback. Reserve strong emphasis for priority actions. Pair status colors with words or symbols. Check contrast over actual backgrounds, including images and glass. Meet WCAG AA. For text, target at least 4.5:1 contrast for regular sizes and 3:1 for large type.

## Design desktop and mobile separately on one backend

- **Desktop.** Use a responsive grid and bounded reading widths. Keep related information side by side when comparison matters. Support keyboard navigation, visible focus and precise pointer interaction.
- **Mobile web.** Rethink navigation, content order, controls and gestures for a thumb and a small viewport. Keep the main action reachable. Aim for 44 × 44 CSS px touch targets. Account for safe areas and the keyboard. Choose breakpoints where content stops fitting.
- **Share behavior.** Reuse APIs, permissions, validation, state and components. Change the composition. A desktop results list beside a detail pane can become two mobile views. Back restores filters, selection and scroll position.

## Make movement useful

Keep native scrolling. Let a header compact as content moves, or pin a useful control while its section is visible. Never hijack scrolling. Prefer transforms and opacity, respect reduced motion and keep the final item clear of fixed controls.

## Check the running interface

Compare against the reference at matching widths. Try narrow, intermediate and wide screens, large text, keyboard and touch. Check loading, empty, error and success states. Verify smooth scrolling, stable transitions and recovery on representative hardware. After a resize or navigation, locate controls again by role and label. Confirm the resulting state before repeating an action.

## References

[Playwright locators](https://playwright.dev/docs/locators) · [Apple typography](https://developer.apple.com/design/human-interface-guidelines/typography) · [IBM Carbon spacing](https://carbondesignsystem.com/elements/spacing/overview/) · [Google adaptive layouts](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) · [Responsive web design](https://web.dev/articles/responsive-web-design-basics) · [Chrome scroll motion](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/shrinking-header-on-scroll) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Anthropic frontend design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)
