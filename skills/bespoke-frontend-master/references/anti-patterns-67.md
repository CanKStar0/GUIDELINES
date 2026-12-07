# The 67-Rule Anti-Pattern Catalog (Impeccable Standard)

Every line of code and rendered surface must pass these 67 deterministic checks:

### A. Visual Details (8 Rules)
1. `rule-codex-grid-background`: **BANNED.** Decorative grid-line backgrounds (`linear-gradient(...)` squares) are prohibited unless building an actual CAD canvas, graph editor, or map.
2. `rule-border-accent-on-rounded`: **BANNED.** Thick colored borders (2px-3px accent) on rounded cards (`rounded-2xl`) compete with content. Use subtle borders (`border-border/60`) or surface tinting.
3. `rule-glassmorphism`: **BANNED.** Decorative `backdrop-blur` and semi-transparent frosted cards without a functional layering/z-index need are forbidden.
4. `rule-side-tab`: **BANNED.** Decorative vertical stripe borders on one side of a card (`border-l-4 border-l-primary`) are strictly reserved for genuine Alert/Warning states. Never use on ordinary cards.
5. `rule-gpt-thin-border-wide-shadow`: **BANNED.** 1px hairline border + 24px-32px wide soft drop shadow used simultaneously is prohibited. Choose **either** a clean border **or** a subtle shadow.
6. `rule-repeating-stripes-gradient`: **BANNED.** 45-degree repeating gradient stripes used to fill empty space are forbidden. Use intentional whitespace.
7. `rule-over-round`: **BANNED.** Extreme border-radii (32px–44px) that warp cards into shapeless blobs are prohibited. Follow established radius tiers.
8. `rule-sketchy-svg`: **BANNED.** Crude, hand-coded wavy vector mascots or placeholder doodles are prohibited. Use high-fidelity assets or clean typography.

### B. Typography (11 Rules)
9. `rule-kicker-above-heading`: **STRICTLY PROHIBITED.** Uppercase, tracked-out label tags placed above headings (`FEATURES`, `OVERVIEW`, `WHY US`) are banned. Headings must stand strong on their own.
10. `rule-undersized-ui-text`: **BANNED.** Interactive controls, buttons, and navigation text smaller than 12px (e.g., `text-[9px]`, `text-[10px]`) are prohibited.
11. `rule-flat-type-hierarchy`: **BANNED.** Headings, subheadings, and body text rendered at near-identical sizes and weights (e.g., H2 at 17px, body at 15px) are prohibited. Establish clear optical scale.
12. `rule-icon-tile-stack`: **BANNED.** A rounded squircle with a colorful icon stacked directly above every feature heading is prohibited. Integrate icons inline with headings or let copy lead.
13. `rule-italic-serif-display`: **BANNED.** Randomly inserting an italic serif word inside a modern sans-serif headline (`Build the <em>future</em> today`) is prohibited.
14. `rule-hero-eyebrow-chip`: **BANNED.** Floating pill badges above the main hero headline (`✨ Introducing v2.0 →`) are prohibited. State value directly in the headline.
15. `rule-oversized-h1`: **BANNED.** Runaway 72px–96px headlines that swallow the entire viewport and push value propositions below the fold are prohibited.
16. `rule-extreme-negative-tracking`: **BANNED.** Crushed letter-spacing (`tracking-[-0.08em]` or tighter) that collides character glyphs is forbidden.
17. `rule-overused-font`: **BANNED.** Defaulting to Inter or Geist without evaluating brand identity is discouraged. Choose typography intentional for the domain.
18. `rule-all-caps-body`: **BANNED.** Uppercase styling on multi-line body paragraphs is prohibited. Use sentence case.
19. `rule-single-font`: **BANNED.** Monolithic single-weight typography without optical rhythm or contrast is prohibited.

### C. Color & Contrast (7 Rules)
20. `rule-radial-halo`: **BANNED.** Ambient glowing radial gradient orbs behind dark surfaces are prohibited.
21. `rule-radial-spotlight-glow`: **BANNED.** Soft spotlights placed behind text sections to simulate depth are prohibited.
22. `rule-ai-color-palette`: **BANNED.** Default purple-to-blue gradients, neon violet, and electric cyan are strictly forbidden.
23. `rule-dark-glow`: **BANNED.** Neon glowing borders and buttons in dark mode (`shadow-[0_0_20px_var(--color-cyan-500)]`) are prohibited.
24. `rule-gradient-text`: **BANNED.** Multi-color gradients applied to text (`bg-clip-text text-transparent`) are prohibited. Use high-contrast solid colors.
25. `rule-gray-on-color`: **BANNED.** Muted neutral gray text rendered over colored saturated backgrounds is prohibited (fails contrast).
26. `rule-cream-palette`: **BANNED.** Defaulting to warm washed-out beige/cream (`#f5efe2`) as a lazy substitute for a real color system is prohibited.

### D. Layout & Space (12 Rules)
27. `rule-nested-cards` (**CARDOCALYPSE BAN**): **STRICTLY PROHIBITED.** Wrapping every element in a card, and nesting cards inside cards (3–4 layers of borders and shadows) is forbidden. Use whitespace, dividers, and typography to structure hierarchy.
28. `rule-identical-card-grids`: **BANNED.** Copy-paste 3x3 identical card grids (icon + heading + 2-line text) are prohibited. Use varied, content-informed layouts (Bento, master-detail, asymmetric rhythm).
29. `rule-monotonous-spacing`: **BANNED.** Equal gaps everywhere (e.g., `gap-4` between everything regardless of relationship). Related items must be close (4–8px); distinct groups must be separated (24–32px).
30. `rule-numbered-section-labels`: **BANNED.** Placing `01`, `02`, `03` numbers beside headings when there is no sequential workflow is prohibited.
31. `rule-hero-metric-layout`: **BANNED.** Generic 3-card metric bars (`10M+ Users`, `99.9% Uptime`, `200ms Latency`) slapped under heros are prohibited.
32. `rule-line-length`: **BANNED.** Running body text lines exceeding 75–80 characters across wide screens are prohibited. Constrain via `max-w-prose` (65–75 chars).
33. `rule-heading-rhythm`: **BANNED.** Headings positioned closer to the preceding section than their own content are prohibited. Space above a heading must always exceed space below.
34. `rule-cramped-padding`: **BANNED.** Buttons or cards with cramped, suffocated padding (e.g., `py-0.5 px-2`).
35. `rule-body-text-viewport-edge`: **BANNED.** Text running flush against mobile viewport edges without gutter padding.
36. `rule-text-overflow`: **BANNED.** Single-line text overflowing containers or causing horizontal window scrolling.
37. `rule-clipped-overflow-container`: **BANNED.** Dropdowns, tooltips, or popovers getting clipped by parent containers with `overflow-hidden`.
38. `rule-edge-flush-cards`: **BANNED.** Cards touching horizontal carousel scroll edges without boundary padding.

### E. Motion (6 Rules)
39. `rule-pulsing-dot`: **BANNED.** Status dots pulsing continuously on static, unchanged states are prohibited. Motion is reserved for active live changes.
40. `rule-blinking-cursor`: **BANNED.** Blinking terminal cursors in static marketing copy are prohibited.
41. `rule-marquee`: **BANNED.** Auto-scrolling logo marquees that force users to wait or read at the machine's pace are prohibited unless pause controls exist.
42. `rule-bounce-easing`: **BANNED.** Bouncy, elastic, overshoot springs on dialogs, modals, and buttons are prohibited. Use crisp ease-out transitions.
43. `rule-layout-transition`: **BANNED.** Animating layout-triggering properties (`width`, `height`, `margin`, `padding`). Animate exclusively via `transform` and `opacity`.
44. `rule-image-hover-transform`: **BANNED.** Defaulting to 105% zoom or rotation on every image hover is prohibited.

### F. UX Writing & Copy (5 Rules)
45. `rule-marketing-buzzword`: **STRICTLY PROHIBITED.** Banned buzzwords: `Supercharge`, `Next-gen`, `Cutting-edge`, `State-of-the-art`, `Robust`, `Turnkey`, `End-to-end orchestration`, `Synergy`, `Paradigm shift`, `Holistic`, `Seamless integration`, `Hyper-scalable`, `Disruptive`, `Leverage`, `World-class`.
46. `rule-aphoristic-cadence`: **BANNED.** Slogan-like forced contrasts: *"Not a feature. A platform."*, *"Less noise. More signal."*
47. `rule-repeated-container-text`: **BANNED.** Repeating the exact same word in multiple slots of one card (e.g., Badge: "Ready", Title: "Ready", Button: "Ready").
48. `rule-em-dash-overuse`: **BANNED.** Inserting em-dashes (`—`) in every sentence as an AI writing tic.
49. `rule-theater-slop-phrase`: **BANNED.** Pretentious dismissals like *"We killed the growth theater."*

### G. Imagery (4 Rules)
50. `rule-shape-assembled-illustration`: **BANNED.** Meaningless arrangements of geometric shapes (rectangles, circles) posing as art.
51. `rule-organic-clip-path`: **BANNED.** Jagged, jagged-polygon clip paths trying to simulate torn paper or organic edges.
52. `rule-buried-raster`: **BANNED.** Images covered by 90%+ opaque color overlays that render the image invisible.
53. `rule-broken-image`: **BANNED.** Missing, empty, or unhandled image source paths.

### H. General Quality (10 Rules)
54. `rule-script-error`: Zero uncaught runtime JavaScript/TypeScript exceptions.
55. `rule-content-hidden-at-rest`: Content stuck at `opacity: 0` because an entrance animation failed to trigger is prohibited. Content must be visible by default.
56. `rule-justified-text`: Two-sided justified text (`text-justify`) on web is prohibited (causes whitespace rivers).
57. `rule-low-contrast`: All text must achieve WCAG 2.2 AA (4.5:1 normal, 3:1 large).
58. `rule-skipped-heading`: Skipping heading levels (H1 to H3) is prohibited.
59. `rule-tight-leading`: Body text leading less than 1.4 is prohibited.
60. `rule-tiny-text`: Body text under 14px is prohibited.
61. `rule-wide-tracking`: Letter spacing wider than `0.05em` on multi-line body text is prohibited.
62. `rule-fake-social-proof`: Banned avatar clusters with fake 5-star ratings (`[M][S][K][B] ★★★★★ 4.9/5`).
63. `rule-fake-telemetry`: Banned invented latency, uptime, and SLA statistics.

### I. Design System Fidelity (4 Rules)
64. `rule-design-system-font`: No fonts outside `DESIGN.md`.
65. `rule-design-system-color`: No colors outside semantic tokens in `DESIGN.md`.
66. `rule-design-system-radius`: No border radii outside the scale in `DESIGN.md`.
67. `rule-design-system-font-size`: No type sizes outside the scale in `DESIGN.md`.

