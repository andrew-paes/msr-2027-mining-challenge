# M9: pacote bilateral de revisão contextual

Negativos originais: 22; positivos originais: 20.

Pacote diagnóstico, não aprovação nem precisão corrigida. Os grupos e julgamentos originais são exibidos: esta não é uma avaliação cega independente. Registrar a revisão no CSV, sem modificar a rodada 1. O contexto não define automaticamente uma nova unidade de bloco.

## Item 1: 07c9273003decd71, linha 37

```text
Repository: randalvance/game-map-maker
Path: openspec/changes/add-tilemap-painter-ui/specs/editor-shell/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Keyboard shortcuts
Sampled heading: -
Group: A
Original label: 0
Original categories: 
Original comment: power-user shortcuts, not a11y
```

**Linha amostrada:**

```text
The system SHALL bind the following shortcuts, active whenever keyboard focus is not on a text input or textarea:
```

**Contexto numerado:**

```text
34: 
35: ### Requirement: Keyboard shortcuts
36: 
37: The system SHALL bind the following shortcuts, active whenever keyboard focus is not on a text input or textarea:
38: 
39: | Key | Action |
40: |---|---|
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 2: 1b48cdb25e609c44, linha 165

```text
Repository: leonardoacosta/central-claude
Path: openspec/specs/audit-journeys/spec.md
Heading path: # audit-journeys Specification > ## Requirements > ### Requirement: ux-journey-auditor MUST consume artifacts read-only > #### Scenario: Analyst produces findings from artifacts
Sampled heading: -
Group: D
Original label: 0
Original categories: 
Original comment: meta: findings report format
```

**Linha amostrada:**

```text
- **AND** accessibility findings cite exact WCAG ratios from the axe JSON
```

**Contexto numerado:**

```text
162: 
163: - **WHEN** Phase 2b dispatches `ux-journey-auditor` for a journey with artifacts present
164: - **THEN** the analyst output JSON includes findings sourced from screenshots, axe JSONs, perf JSON, and responses.json
165: - **AND** accessibility findings cite exact WCAG ratios from the axe JSON
166: - **AND** perceived-performance findings cite measured FCP/TTI numbers in ms
167: 
168: #### Scenario: Analyst marks gaps as not_observed
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 3: 2ef7bccf0fe5f170, linha 80

```text
Repository: Trosky425/landingt-P
Path: openspec/specs/landing-quality/spec.md
Heading path: # Landing Quality Specification > ## Requirements > ### Requirement: Case Items as Real Buttons > #### Scenario: Native button semantics
Sampled heading: -
Group: D
Original label: 0
Original categories: 
Original comment: ambiguous (removing role=button/tabindex)
```

**Linha amostrada:**

```text
- AND no `role="button"` or manual `tabindex` remains on them
```

**Contexto numerado:**

```text
77: - GIVEN the case-items section
78: - WHEN inspected
79: - THEN every `.case-item` is a `<button>` element
80: - AND no `role="button"` or manual `tabindex` remains on them
81: - AND `data-service` attributes are unchanged
82: 
83: ### Requirement: Hero LCP Optimization
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 4: 30a1d08c51034fa8, linha 44

```text
Repository: dgtalbug/cerebro
Path: openspec/changes/ui-polish-export-code-guide/specs/data-export/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Export menu is accessible and discoverable
Sampled heading: #### Scenario: Keyboard navigation of export menu
Group: C
Original label: 0
Original categories: 
Original comment: scenario heading
```

**Linha amostrada:**

```text
#### Scenario: Keyboard navigation of export menu
```

**Contexto numerado:**

```text
41: - **WHEN** user views any export-enabled view (Artifacts, Evaluation, Importance, Explanations, Data)
42: - **THEN** an "Export" button with a download icon is visible in the top-right view-actions area
43: 
44: #### Scenario: Keyboard navigation of export menu
45: - **WHEN** user opens the Export dropdown via keyboard (Enter/Space on focused button)
46: - **THEN** focus moves into the dropdown and arrow keys navigate between CSV and PDF options
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 5: 3915f86c5f61098f, linha 21

```text
Repository: dallay/corvus
Path: openspec/changes/archive/2026-04-08-nothing-design-system/spec.md
Heading path: # Nothing Design System — Specification Index > ## Requirements Summary
Sampled heading: -
Group: A
Original label: 0
Original categories: 
Original comment: table enumerating categories
```

**Linha amostrada:**

```text
| web-styling | 5 (button styling, input styling, contrast ratios, focus states, reduced motion, touch targets) | 0 | 0 | 20 |
```

**Contexto numerado:**

```text
18: |--------|-------|----------|---------|-----------|
19: | design-tokens | 5 (color catalog, typography tokens, spacing tokens, radius tokens, motion tokens) | 2 (glass morphism governance, token catalog schema) | 2 (glass morphism, elevation category) | 18 |
20: | theming | 4 (theme switching, font loading, Tailwind v4 bridge, per-app migration) | 0 | 0 | 17 |
21: | web-styling | 5 (button styling, input styling, contrast ratios, focus states, reduced motion, touch targets) | 0 | 0 | 20 |
22: | **Total** | **14** | **2** | **2** | **55** |
23: 
24: ## Cross-References
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 6: 425ce3f9b15678fb, linha 35

```text
Repository: lukadevv/resume-craft
Path: openspec/specs/i18n-language-switcher/spec.md
Heading path: # i18n-language-switcher Specification > ## Requirements > ### Scenarios
Sampled heading: #### Scenario: Keyboard accessibility
Group: C
Original label: 0
Original categories: 
Original comment: scenario heading
```

**Linha amostrada:**

```text
#### Scenario: Keyboard accessibility
```

**Contexto numerado:**

```text
32: - WHEN user closes and reopens the browser
33: - THEN the site loads in German (via `localStorage` key `resume-craft-locale`)
34: 
35: #### Scenario: Keyboard accessibility
36: 
37: - GIVEN user tabs to the globe icon
38: - WHEN user presses Enter
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 7: 582a5d2e0c72febe, linha 74

```text
Repository: folivi/studio-manager
Path: openspec/specs/staff-and-instructor-management/spec.md
Heading path: # staff-and-instructor-management Specification > ## Requirements > ### Requirement: Staff invitations also support students
Sampled heading: -
Group: A
Original label: 0
Original categories: 
Original comment: FALSE POSITIVE: role='student' authorization
```

**Linha amostrada:**

```text
The existing staff-invitation flow SHALL accept `role='student'` so admins can onboard students via the same email-token mechanism as staff. On accept, the invitation creates a `member_of_school` row with the invited role on the accepting profile.
```

**Contexto numerado:**

```text
71: 
72: ### Requirement: Staff invitations also support students
73: 
74: The existing staff-invitation flow SHALL accept `role='student'` so admins can onboard students via the same email-token mechanism as staff. On accept, the invitation creates a `member_of_school` row with the invited role on the accepting profile.
75: 
76: #### Scenario: Invite a student
77: - **WHEN** an admin with `organization.invite_staff` on the org submits `POST /orgs/:orgId/invitations` with `role='student'` and a `school_id`
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 8: 60ee87e718808713, linha 94

```text
Repository: JoshEddie/CTRLplusList
Path: openspec/changes/archive/2026-05-27-test-segmented-control-system/specs/segmented-control-system/spec.md
Heading path: ## ADDED Requirements > ### Requirement: SegmentedControl keydown listener SHALL be scoped to the container element with [onChange] deps > #### Scenario: value change does NOT re-attach the listener
Sampled heading: -
Group: B
Original label: 0
Original categories: 
Original comment: test scenario; aria-label incidental
```

**Linha amostrada:**

```text
- **WHEN** `<SegmentedControl value="a" onChange={fn} tone="light" aria-label="g">` is rendered with a stable `onChange` reference, then rerendered with `value="b"` (and the same `onChange`), and `Element.prototype.addEventListener` is spied across both renders
```

**Contexto numerado:**

```text
91: 
92: #### Scenario: value change does NOT re-attach the listener
93: 
94: - **WHEN** `<SegmentedControl value="a" onChange={fn} tone="light" aria-label="g">` is rendered with a stable `onChange` reference, then rerendered with `value="b"` (and the same `onChange`), and `Element.prototype.addEventListener` is spied across both renders
95: - **THEN** the spy is called exactly once with `'keydown'` against the container element across the full lifecycle (the listener was attached at mount and NOT re-attached on the value change)
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 9: 64dd52ebe6085e3c, linha 245

```text
Repository: KeeperCommunity/bitcoin-keeper
Path: openspec/specs/subscription/spec.md
Heading path: # Subscription Specification > ## Requirements > ### Requirement: Tier Upgrade Modal
Sampled heading: -
Group: D
Original label: 0
Original categories: 
Original comment: plain language generic, not disability
```

**Linha amostrada:**

```text
Completing a subscription change (upgrade, downgrade, or billing interval change) MUST display a confirmation modal that communicates the outcome. The modal MUST use distinct visual treatment for upgrades versus downgrades and MUST describe the change in plain language.
```

**Contexto numerado:**

```text
242: 
243: ### Requirement: Tier Upgrade Modal
244: 
245: Completing a subscription change (upgrade, downgrade, or billing interval change) MUST display a confirmation modal that communicates the outcome. The modal MUST use distinct visual treatment for upgrades versus downgrades and MUST describe the change in plain language.
246: 
247: #### Scenario: Upgrade modal shown after successful tier upgrade
248: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 10: 699d69a62ab16bd9, linha 198

```text
Repository: corbaz/MDEditor
Path: openspec/changes/archive/decompose-app-into-components/spec.md
Heading path: # Spec: decompose-app-into-components > ## Acceptance scenarios > ### Scenario 6 — View-mode switching (E2E tests 4, 5, and 6)
Sampled heading: -
Group: B
Original label: 0
Original categories: 
Original comment: test scenario; role/aria incidental
```

**Linha amostrada:**

```text
**When** the user clicks ".md" inside `[role="group"][aria-label="View mode"]`
```

**Contexto numerado:**

```text
195: ### Scenario 6 — View-mode switching (E2E tests 4, 5, and 6)
196: 
197: **Given** the app is in editor mode  
198: **When** the user clicks ".md" inside `[role="group"][aria-label="View mode"]`  
199: **Then** `[data-testid="source-editor"]` is visible  
200: **And** `[data-testid="editor-wrap"]` is hidden
201: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 11: 6a0b2e293f99dc8a, linha 31

```text
Repository: BlackBeltTechnology/pi-agent-dashboard
Path: openspec/changes/add-wizard-launch-progress-log/specs/first-run-wizard/spec.md
Heading path: # first-run-wizard — delta > ## ADDED Requirements > ### Requirement: Bootstrap log surfaced in wizard window > #### Scenario: Accessibility live region
Sampled heading: -
Group: B
Original label: 0
Original categories: 
Original comment: test precondition
```

**Linha amostrada:**

```text
- **WHEN** a screen reader is attached
```

**Contexto numerado:**

```text
28: - **AND** the spinner + label SHALL still be visible above
29: 
30: #### Scenario: Accessibility live region
31: - **WHEN** a screen reader is attached
32: - **THEN** the pane SHALL be marked `role="log" aria-live="polite" aria-atomic="false"`
33: - **AND** new entries SHALL be announced without re-announcing existing entries
34: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 12: 71cfb745846deff1, linha 507

```text
Repository: elCorbacho/2026.01-backend-test
Path: openspec/changes/completar-fase-4-9-vista-openspec/specs/frontend/spec.md
Heading path: # Frontend Specification: OpenSpec & Skills Agent Teams View (Phases 4-9) > ## ADDED Requirements > ### Requirement 6.7: Color Contrast (WCAG AA) > #### Scenario: Accessibility checker validates contrast
Sampled heading: -
Group: B
Original label: 0
Original categories: 
Original comment: GIVEN precondition
```

**Linha amostrada:**

```text
- GIVEN page is analyzed with accessibility tool (e.g., axe, WCAG)
```

**Contexto numerado:**

```text
504: 
505: #### Scenario: Accessibility checker validates contrast
506: 
507: - GIVEN page is analyzed with accessibility tool (e.g., axe, WCAG)
508: - WHEN validator checks color contrast
509: - THEN all text colors meet WCAG AA standards
510: - AND dark theme also complies
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 13: 767b14fd71d1e9cc, linha 23

```text
Repository: Sigurdmazanti/dog-app
Path: openspec/specs/bosch-scraper/spec.md
Heading path: ## Requirements > ### Requirement: Scrape Bosch product pages > #### Scenario: Composition tabpanel is located via the tab link aria-controls attribute
Sampled heading: -
Group: B
Original label: 0
Original categories: 
Original comment: test step (aria-controls read)
```

**Linha amostrada:**

```text
- **WHEN** the `"Composition"` tab link is found within `ul.tabs-label-list` and its `aria-controls` attribute is read
```

**Contexto numerado:**

```text
20: - **THEN** the result SHALL contain the ingredients description formed by reading the trimmed text content of the tabpanel whose corresponding tab link text equals `"Composition"`
21: 
22: #### Scenario: Composition tabpanel is located via the tab link aria-controls attribute
23: - **WHEN** the `"Composition"` tab link is found within `ul.tabs-label-list` and its `aria-controls` attribute is read
24: - **THEN** the scraper SHALL select the tabpanel by that ID, not by positional index
25: 
26: #### Scenario: Analytical constituents are extracted from the Analytical components tabpanel
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 14: 772793fbc9ced42b, linha 64

```text
Repository: BqLee-AI/QuantAgent
Path: openspec/changes/add-semiconductor-mainagent-nvda-fixture/specs/semiconductor-mainagent-fixture/spec.md
Heading path: ## ADDED Requirements > ### Requirement: 后续媒体报道 record_only 去重
Sampled heading: -
Group: A
Original label: 0
Original categories: 
Original comment: FALSE POSITIVE: NVDA is a media-fixture proper noun
```

**Linha amostrada:**

```text
系统 SHALL 提供 NVDA 后续媒体报道 fixture，证明 MainAgent 能识别同主题一手事件已经行动和通知，在没有新增实质信息时只记录分析与评分，不生成 ActionPlan、不提交动作、不重复通知。
```

**Contexto numerado:**

```text
61: - **AND** MainAgent 不在 ActionPlan 或 IndustryAnalysis 中自行声明已经审批、真实成交或绕过风控
62: 
63: ### Requirement: 后续媒体报道 record_only 去重
64: 系统 SHALL 提供 NVDA 后续媒体报道 fixture，证明 MainAgent 能识别同主题一手事件已经行动和通知，在没有新增实质信息时只记录分析与评分，不生成 ActionPlan、不提交动作、不重复通知。
65: 
66: #### Scenario: 二手报道不重复提交
67: - **WHEN** fixture 输入晚于一手事件约 30 分钟的 NVDA 二手媒体报道，且 fake account context 返回同主题 recent action 和 recent notification
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 15: 79ab37216defd053, linha 449

```text
Repository: UndiFineD/obsidian-AI-assistant
Path: openspec/archive/cleanup-organize-docs/.checkpoints/checkpoint-20251024-054228-step12/spec.md
Heading path: # Specification: $Title > ## 5. Graphic and Ergonomic Charter > ### Visual Identity
Sampled heading: -
Group: A
Original label: 0
Original categories: 
Original comment: table header
```

**Linha amostrada:**

```text
| Background | #XXXXXX | R, G, B | [Where used] | [Contrast ratio] |
```

**Contexto numerado:**

```text
446: | Error | #XXXXXX | R, G, B | [Where used] | [Contrast ratio] |
447: | Text Primary | #XXXXXX | R, G, B | [Where used] | [Contrast ratio] |
448: | Text Secondary | #XXXXXX | R, G, B | [Where used] | [Contrast ratio] |
449: | Background | #XXXXXX | R, G, B | [Where used] | [Contrast ratio] |
450: 
451: **Accessibility Requirements**:
452: - WCAG 2.1 Level AA compliance
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 16: 8c4fdf82ea0565d1, linha 32

```text
Repository: Jity01/prompt-builder
Path: openspec/changes/feedback-reason-clarity/specs/feedback-reason/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Accessible labeling > #### Scenario: Assistive technology
Sampled heading: -
Group: B
Original label: 0
Original categories: 
Original comment: test precondition
```

**Linha amostrada:**

```text
- **WHEN** assistive technology exposes the feedback controls
```

**Contexto numerado:**

```text
29: 
30: #### Scenario: Assistive technology
31: 
32: - **WHEN** assistive technology exposes the feedback controls
33: - **THEN** the good and bad options and the reason field have discernible names that reference feedback quality and explanation
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 17: a52792ebb4de1d7d, linha 42

```text
Repository: ezefernandezyf/nexus-talent
Path: openspec/specs/app-shell-apex/spec.md
Heading path: # App Shell (Apex) Specification > ## Requirements > ### Requirement: AppLayout Suspense Fallback
Sampled heading: -
Group: D
Original label: 0
Original categories: 
Original comment: skeleton visual; aria-busy incidental
```

**Linha amostrada:**

```text
The AppLayout Suspense boundary SHALL render a layout-matching skeleton (`AppLayoutSkeleton`), not a bare `aria-busy` div or inline text.
```

**Contexto numerado:**

```text
39: - AND the `variant="app"` prop is used
40: 
41: ### Requirement: AppLayout Suspense Fallback
42: The AppLayout Suspense boundary SHALL render a layout-matching skeleton (`AppLayoutSkeleton`), not a bare `aria-busy` div or inline text.
43: 
44: #### Scenario: Lazy-loaded route is loading
45: - GIVEN a lazy-loaded route inside AppLayout
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 18: a7f9d33c3d3f40c8, linha 5

```text
Repository: thecharge/garden-planner
Path: openspec/specs/plain-language-docs/spec.md
Heading path: # plain-language-docs Specification > ## Purpose
Sampled heading: -
Group: D
Original label: 0
Original categories: 
Original comment: plain language for non-technical
```

**Linha amostrada:**

```text
Ensures all user-facing documentation uses plain language accessible to non-technical growers, with no unexplained developer jargon and honest caveats about current limitations.
```

**Contexto numerado:**

```text
2: 
3: ## Purpose
4: 
5: Ensures all user-facing documentation uses plain language accessible to non-technical growers, with no unexplained developer jargon and honest caveats about current limitations.
6: 
7: ## Requirements
8: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 19: b008d6b82b5a8cfe, linha 185

```text
Repository: chrisnowlin/Musically-Nowlin-Games
Path: openspec/changes/archive/2025-10-23-add-rhythm-001-consolidated/specs/rhythm-001/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Accessibility
Sampled heading: #### Scenario: Screen reader support
Group: C
Original label: 0
Original categories: 
Original comment: scenario heading
```

**Linha amostrada:**

```text
#### Scenario: Screen reader support
```

**Contexto numerado:**

```text
182: - **AND** focus indicators are visible
183: - **AND** shortcuts are available
184: 
185: #### Scenario: Screen reader support
186: - **WHEN** screen reader is active
187: - **THEN** mode names are announced
188: - **AND** mode descriptions are read
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 20: e1b3c2dae94505ce, linha 24

```text
Repository: tobagin/karere
Path: openspec/changes/m24-release-prep/specs/release-tagging/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Metainfo carries a 4.0.0 release entry covering M7-M22 features
Sampled heading: -
Group: A
Original label: 0
Original categories: 
Original comment: release notes; accessibility is a list item
```

**Linha amostrada:**

```text
`data/io.github.tobagin.karere.metainfo.xml.in.in` SHALL contain a `<release version="4.0.0" date="YYYY-MM-DD">` element whose description enumerates every M7-M22 user-facing feature in plain language: engine switch to CEF/Chromium 148, multi-account auto-discovery, tray, portal notifications, spell-check, downloads, find-in-page, DevTools, zoom-per-account, paste bridge, accessibility, mobile responsive UI, and the preferences dialog.
```

**Contexto numerado:**

```text
21: 
22: ### Requirement: Metainfo carries a 4.0.0 release entry covering M7-M22 features
23: 
24: `data/io.github.tobagin.karere.metainfo.xml.in.in` SHALL contain a `<release version="4.0.0" date="YYYY-MM-DD">` element whose description enumerates every M7-M22 user-facing feature in plain language: engine switch to CEF/Chromium 148, multi-account auto-discovery, tray, portal notifications, spell-check, downloads, find-in-page, DevTools, zoom-per-account, paste bridge, accessibility, mobile responsive UI, and the preferences dialog.
25: 
26: #### Scenario: Release element present
27: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 21: e736bc4760ce4101, linha 170

```text
Repository: emalro/wings-nails-app
Path: openspec/changes/home-static-sections/specs/home-gallery/spec.md
Heading path: # Delta Spec: `home-gallery` (NEW capability) > ## Requirements > ### REQ-HGAL-040 — Lightbox: modal accesible (MUST)
Sampled heading: #### Scenario: aria-modal, role=dialog y focus trap activos
Group: C
Original label: 0
Original categories: 
Original comment: scenario heading
```

**Linha amostrada:**

```text
#### Scenario: aria-modal, role=dialog y focus trap activos
```

**Contexto numerado:**

```text
167: - Y el scroll del body queda desbloqueado (`document.body.style.overflow` vuelve a su valor previo)
168: - Y el foco vuelve al `<button>` thumbnail que abrió el lightbox
169: 
170: #### Scenario: aria-modal, role=dialog y focus trap activos
171: - DADO el lightbox abierto
172: - CUANDO un lector de pantalla inspecciona el DOM Y el usuario presiona Tab varias veces
173: - THEN el contenedor tiene `role="dialog"` y `aria-modal="true"` Y `aria-labelledby` apunta al heading con el `alt_text`
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 22: fad3cc54687b33aa, linha 34

```text
Repository: iwanfrancis/iwanfrancis.com
Path: openspec/changes/archive/2026-06-27-theme-feature-global-toggle/specs/theme-switching/spec.md
Heading path: ## MODIFIED Requirements > ### Requirement: Visitors can toggle the theme from anywhere on the site
Sampled heading: #### Scenario: Toggle is keyboard accessible
Group: C
Original label: 0
Original categories: 
Original comment: scenario heading
```

**Linha amostrada:**

```text
#### Scenario: Toggle is keyboard accessible
```

**Contexto numerado:**

```text
31:   example `/thingies`) and activates the theme toggle in the header
32: - **THEN** the site switches theme exactly as it would from the footer toggle
33: 
34: #### Scenario: Toggle is keyboard accessible
35: 
36: - **WHEN** a visitor focuses a theme toggle and activates it with the keyboard
37: - **THEN** the theme switches, and the control carries an accessible name stating
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 23: 04fcfff97c76a15d, linha 3

```text
Repository: b0x42/prizm
Path: openspec/specs/accessibility-contrast/spec.md
Heading path: ## ADDED Requirements
Sampled heading: ### Requirement: Background tint colours SHALL meet WCAG non-text contrast ratio
Group: -
Original label: 1
Original categories: compliance;visual
Original comment: WCAG non-text contrast
```

**Linha amostrada:**

```text
### Requirement: Background tint colours SHALL meet WCAG non-text contrast ratio
```

**Contexto numerado:**

```text
1: ## ADDED Requirements
2: 
3: ### Requirement: Background tint colours SHALL meet WCAG non-text contrast ratio
4: All custom `Color.opacity()` values used as background tints on banners, borders, and interactive indicators SHALL produce a minimum 3:1 contrast ratio against the adjacent background in both light and dark mode.
5: 
6: #### Scenario: Sync error banner background meets contrast
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 24: 08262f8a6c515ac5, linha 31

```text
Repository: artiefy/artiefy
Path: openspec/changes/landing-page-v2/spec.md
Heading path: # Spec: landing-page-v2 > ## 2. Requirements > ### 2.2. Non-Functional Requirements
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;compliance;general;interaction
Original comment: NFR-4 accessibility
```

**Linha amostrada:**

```text
| NFR-4 | **Accessibility**                 | The page **MUST** meet WCAG 2.1 Level AA guidelines. All interactive elements (search bar, buttons) **MUST** be keyboard-navigable and have appropriate ARIA labels.                                        |
```

**Contexto numerado:**

```text
28: | NFR-1 | **Visual Elegance & Polish**      | The UI **MUST** adhere to high-quality design principles (spacing, typography, visual hierarchy). The final result **SHOULD** feel modern, trustworthy, and professional, avoiding generic "AI" aesthetics. |
29: | NFR-2 | **Performance (Core Web Vitals)** | The page **MUST** aim for a "Good" score on Core Web Vitals. Largest Contentful Paint (LCP) **SHOULD** be under 2.5s. The page **MUST NOT** have a blocking First Input Delay (FID).                        |
30: | NFR-3 | **SEO Friendliness**              | The page **MUST** include appropriate meta tags (`title`, `description`), a single `<h1>` tag in the hero, and semantic HTML structure (e.g., `<section>`, `<header>`) to facilitate indexing.              |
31: | NFR-4 | **Accessibility**                 | The page **MUST** meet WCAG 2.1 Level AA guidelines. All interactive elements (search bar, buttons) **MUST** be keyboard-navigable and have appropriate ARIA labels.                                        |
32: 
33: ## 3. Scenarios
34: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 25: 0b45f1b2a70a21bd, linha 137

```text
Repository: vezzadev/codjiflo
Path: openspec/specs/ui-primitives/spec.md
Heading path: # ui-primitives Specification > ## Requirements > ### Requirement: Accessibility Test Coverage
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;general;interaction
Original comment: ARIA contract test
```

**Linha amostrada:**

```text
The system SHALL include automated accessibility checks for the primitive layer: every primitive's unit tests MUST assert its core ARIA contract (role, accessible name, state attributes), AND keyboard-only end-to-end tests MUST cover modal focus trapping, tree navigation, and toggle button activation.
```

**Contexto numerado:**

```text
134: - **THEN** the rendered element exposes the corresponding `data-*` attribute, and the project's CSS targets that attribute exclusively to render the state (no `:hover`/`:active`/`:focus-visible`-only rules remain on these primitives)
135: 
136: ### Requirement: Accessibility Test Coverage
137: The system SHALL include automated accessibility checks for the primitive layer: every primitive's unit tests MUST assert its core ARIA contract (role, accessible name, state attributes), AND keyboard-only end-to-end tests MUST cover modal focus trapping, tree navigation, and toggle button activation.
138: 
139: #### Scenario: Primitive unit test asserts ARIA contract
140: - **WHEN** the `Button` primitive's test suite runs
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 26: 19c38304625e3213, linha 116

```text
Repository: MyEducationalRepos/clase03-agent
Path: openspec/changes/archive/2026-07-01-insurex-adk-claims-agent/specs/student-ui/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Accessibility
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;compliance;interaction;visual
Original comment: WCAG contrast keyboard aria-live
```

**Linha amostrada:**

```text
The UI SHALL meet WCAG 2.1 AA contrast for text and controls, support keyboard navigation (Tab through nav, Enter to send, Shift+Enter for newline), and use `aria-live="polite"` on the chat message region.
```

**Contexto numerado:**

```text
113: 
114: ### Requirement: Accessibility
115: 
116: The UI SHALL meet WCAG 2.1 AA contrast for text and controls, support keyboard navigation (Tab through nav, Enter to send, Shift+Enter for newline), and use `aria-live="polite"` on the chat message region.
117: 
118: #### Scenario: Keyboard send
119: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 27: 298fe6418e5cfb1c, linha 62

```text
Repository: charly-vibes/rizomas
Path: openspec/changes/add-plateau-visualizations/specs/plateaus/spec.md
Heading path: ## MODIFIED Requirements > ### Requirement: Scrolly Plateau — The Shaping
Sampled heading: -
Group: -
Original label: 1
Original categories: interaction
Original comment: reduced motion
```

**Linha amostrada:**

```text
- **Reduced motion**: Toggle transitions SHALL be instant without slide/fade animation.
```

**Contexto numerado:**

```text
59:     2.  A toggle allowing the user to switch between the base model response and an instruction-tuned response to the same prompt. The stark difference SHALL be visually highlighted.
60:     3.  A simplified interactive where the user plays the role of an RLHF rater, picking between two responses and seeing how their choices would theoretically shift the model's personality (e.g., along a helpful↔harmless axis).
61: - **Accessibility**: All text content SHALL be in the DOM. Toggle and rater controls SHALL have appropriate ARIA labels. Personality shift feedback SHALL be announced via `aria-live`.
62: - **Reduced motion**: Toggle transitions SHALL be instant without slide/fade animation.
63: - **Rhizome Connections**: → The Weight of Words, → What Is Quality?, → The Field Guide, → Learning Machines Learning Humans, → The Black Box Oracle, → The Automation of Cognition, → The Algorithm as Muse, → Near-Zero Cost Impact
64: 
65: #### Scenario: Scrolly steps advance on scroll
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 28: 2b32210c11a0f3d2, linha 134

```text
Repository: ccradle/findABed
Path: openspec/specs/coordinator-referral-banner/spec.md
Heading path: ## ADDED Requirements > ### Requirement: banner-wcag
Sampled heading: -
Group: -
Original label: 1
Original categories: compliance;semantic;visual
Original comment: role=alert contrast touch
```

**Linha amostrada:**

```text
The banner SHALL use role="alert", color tokens for dark mode, and meet WCAG 2.1 AA contrast and touch target requirements.
```

**Contexto numerado:**

```text
131: - **THEN** the banner SHALL update to "2 referrals waiting"
132: 
133: ### Requirement: banner-wcag
134: The banner SHALL use role="alert", color tokens for dark mode, and meet WCAG 2.1 AA contrast and touch target requirements.
135: 
136: #### Scenario: Screen reader announces banner
137: - **WHEN** the banner appears
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 29: 2c46fca721556cbb, linha 93

```text
Repository: SeanChenR/sdd-login-page
Path: openspec/specs/auth-ui/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Auth UI is accessible
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;compliance;interaction;visual
Original comment: ARIA keyboard contrast
```

**Linha amostrada:**

```text
All interactive elements SHALL have appropriate ARIA attributes, keyboard navigation support, and sufficient color contrast ratios (WCAG AA minimum).
```

**Contexto numerado:**

```text
90: 
91: ### Requirement: Auth UI is accessible
92: 
93: All interactive elements SHALL have appropriate ARIA attributes, keyboard navigation support, and sufficient color contrast ratios (WCAG AA minimum).
94: 
95: #### Scenario: Form is operable by keyboard
96: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 30: 3741c66aaa0fd62e, linha 24

```text
Repository: outfabric/hubrityp
Path: openspec/changes/archive/2026-06-08-fix-session-room-ui/specs/telepsicologia-in-call-chat/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Chat drawer UI conforms to the Sálvia design system
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;compliance;general;semantic;visual
Original comment: role=log aria-live focus contrast
```

**Linha amostrada:**

```text
The chat drawer SHALL follow `docs/design-system/rules.md` so it is visually consistent with the rest of the platform and with its sibling `prontuario-call-drawer`. The drawer header, scrollable message list, and message input SHALL share a single consistent horizontal inset (no region flush against the drawer edge and no mismatched left edges between header, messages, and input). The message input region SHALL use the platform drawer-footer convention — a plain `surface` background separated by a top border (`border-t border-border`) — rather than a one-off `surface-muted` band. Typography SHALL use the design-system scale tokens (`caption` for sender name/timestamp, `body-sm` for message text) rather than arbitrary pixel values. Spacing SHALL use multiples of 4. The calm, left-aligned "sender-name eyebrow + message text" layout SHALL be preserved (no chat bubbles, no per-sender alignment). Accessibility SHALL be maintained: the message list keeps `role="log"` + `aria-live="polite"`, standalone icon controls keep PT-BR `aria-label`s, interactive elements keep a visible focus ring, and color contrast meets WCAG 2.1 AA.
```

**Contexto numerado:**

```text
21: 
22: ### Requirement: Chat drawer UI conforms to the Sálvia design system
23: 
24: The chat drawer SHALL follow `docs/design-system/rules.md` so it is visually consistent with the rest of the platform and with its sibling `prontuario-call-drawer`. The drawer header, scrollable message list, and message input SHALL share a single consistent horizontal inset (no region flush against the drawer edge and no mismatched left edges between header, messages, and input). The message input region SHALL use the platform drawer-footer convention — a plain `surface` background separated by a top border (`border-t border-border`) — rather than a one-off `surface-muted` band. Typography SHALL use the design-system scale tokens (`caption` for sender name/timestamp, `body-sm` for message text) rather than arbitrary pixel values. Spacing SHALL use multiples of 4. The calm, left-aligned "sender-name eyebrow + message text" layout SHALL be preserved (no chat bubbles, no per-sender alignment). Accessibility SHALL be maintained: the message list keeps `role="log"` + `aria-live="polite"`, standalone icon controls keep PT-BR `aria-label`s, interactive elements keep a visible focus ring, and color contrast meets WCAG 2.1 AA.
25: 
26: #### Scenario: Header, messages, and input share one horizontal inset
27: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 31: 4e4b2ee1ce074f60, linha 4

```text
Repository: chunkai1312/formoatlas
Path: openspec/changes/archive/2026-04-27-add-home-page-and-market-overview-route/specs/topbar-navigation/spec.md
Heading path: ## MODIFIED Requirements > ### Requirement: TopBar navigation links
Sampled heading: -
Group: -
Original label: 1
Original categories: general
Original comment: logo accessibility text
```

**Linha amostrada:**

```text
應用程式 TopBar SHALL 顯示 `FormoAtlas` 產品名稱，LOGO accessibility text SHALL 使用 FormoAtlas identity，且 logo 與產品名稱 SHALL 作為回首頁 `/` 的連結。TopBar SHALL 顯示「大盤總覽」、「資金流向」與「熱門個股」三個功能導覽連結，以填色 pill 樣式呈現 active 狀態。
```

**Contexto numerado:**

```text
1: ## MODIFIED Requirements
2: 
3: ### Requirement: TopBar navigation links
4: 應用程式 TopBar SHALL 顯示 `FormoAtlas` 產品名稱，LOGO accessibility text SHALL 使用 FormoAtlas identity，且 logo 與產品名稱 SHALL 作為回首頁 `/` 的連結。TopBar SHALL 顯示「大盤總覽」、「資金流向」與「熱門個股」三個功能導覽連結，以填色 pill 樣式呈現 active 狀態。
5: 
6: - 產品名稱顯示為 `FormoAtlas`
7: - LOGO alt text 使用 `FormoAtlas logo`
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 32: 4ee1bee137e36383, linha 163

```text
Repository: commercetools/nimbus
Path: openspec/specs/nimbus-search-input-field/spec.md
Heading path: # Specification: SearchInputField Component > ## Requirements > ### Requirement: Validation State Management > #### Scenario: Required state
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;semantic
Original comment: aria-required communicates required state to AT
```

**Linha amostrada:**

```text
- **AND** input SHALL have aria-required="true"
```

**Contexto numerado:**

```text
160: - **THEN** SHALL pass isRequired to FormField.Root
161: - **AND** FormField SHALL display required indicator in label
162: - **AND** SearchInput SHALL receive isRequired via props cloning
163: - **AND** input SHALL have aria-required="true"
164: 
165: #### Scenario: Disabled state
166: - **WHEN** isDisabled prop is set
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 33: 53674625a48d2fb8, linha 69

```text
Repository: thecharge/garden-planner
Path: openspec/specs/accessibility/spec.md
Heading path: # accessibility Specification > ## Requirements > ### Requirement: Screen-reader labels on every interactive element
Sampled heading: -
Group: -
Original label: 1
Original categories: motor_cognitive;semantic
Original comment: same
```

**Linha amostrada:**

```text
Every interactive element rendered from `@garden/ui` MUST carry an `accessibilityLabel` (or equivalent) that describes its purpose in plain language. Decorative images MUST carry `accessibilityRole="image"` with `accessibilityLabel=""` or `importantForAccessibility="no"`.
```

**Contexto numerado:**

```text
66: 
67: ### Requirement: Screen-reader labels on every interactive element
68: 
69: Every interactive element rendered from `@garden/ui` MUST carry an `accessibilityLabel` (or equivalent) that describes its purpose in plain language. Decorative images MUST carry `accessibilityRole="image"` with `accessibilityLabel=""` or `importantForAccessibility="no"`.
70: 
71: #### Scenario: TalkBack announces the capture button
72: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 34: 53674625a48d2fb8, linha 110

```text
Repository: thecharge/garden-planner
Path: openspec/specs/accessibility/spec.md
Heading path: # accessibility Specification > ## Requirements > ### Requirement: Invisible-UI overlay pattern for spatial focus
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;motor_cognitive
Original comment: same
```

**Linha amostrada:**

```text
The system SHALL render a transparent, accessible React `View` over every spatial object that must be focusable by a screen reader (detected boundary corner, sector polygon vertex, compliance overlay region). Each invisible `View` MUST carry an `accessibilityLabel`, `accessibilityRole`, and `accessibilityHint` that together describe the object's purpose in plain language. The invisible `View` MUST track the object's projected screen rectangle as the camera pose changes (throttled per the spatial-topography performance requirement).
```

**Contexto numerado:**

```text
107: 
108: ### Requirement: Invisible-UI overlay pattern for spatial focus
109: 
110: The system SHALL render a transparent, accessible React `View` over every spatial object that must be focusable by a screen reader (detected boundary corner, sector polygon vertex, compliance overlay region). Each invisible `View` MUST carry an `accessibilityLabel`, `accessibilityRole`, and `accessibilityHint` that together describe the object's purpose in plain language. The invisible `View` MUST track the object's projected screen rectangle as the camera pose changes (throttled per the spatial-topography performance requirement).
111: 
112: #### Scenario: TalkBack focuses a detected boundary corner
113: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 35: 54f96c4329fd3a2d, linha 16

```text
Repository: ke22/world-cup-2026
Path: openspec/specs/accessible-chart-edition/spec.md
Heading path: # accessible-chart-edition Specification > ## Requirements > ### Requirement: High-contrast color tokens meeting WCAG 2.1 AA > #### Scenario: Body text contrast verified
Sampled heading: -
Group: -
Original label: 1
Original categories: general;visual
Original comment: contrast >=7:1
```

**Linha amostrada:**

```text
- **THEN** all body text elements SHALL have a contrast ratio ≥ 7:1 against the page background, verifiable via Chrome DevTools Accessibility panel or axe-core audit
```

**Contexto numerado:**

```text
13: #### Scenario: Body text contrast verified
14: 
15: - **WHEN** the page is rendered with default OS settings
16: - **THEN** all body text elements SHALL have a contrast ratio ≥ 7:1 against the page background, verifiable via Chrome DevTools Accessibility panel or axe-core audit
17: 
18: #### Scenario: Interactive element contrast verified
19: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 36: 5d6923bbcf9ca87e, linha 330

```text
Repository: pablo-albaladejo/kaiord
Path: openspec/changes/archive/2026-05-01-calendar-coaching-redesign/specs/spa-calendar/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Empty-day affordance is always visible and reveals a menu
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;general;interaction;semantic
Original comment: WAI-ARIA menu keyboard
```

**Linha amostrada:**

```text
The trigger and menu SHALL be fully keyboard-accessible: Tab focuses the trigger, Enter/Space opens the menu, arrow keys navigate items, Escape closes the menu. The menu SHALL implement the WAI-ARIA Menu pattern per "Tooltip and popover keyboard accessibility" — `role="menu"` on the popover, `role="menuitem"` on each option, focus trapped while open.
```

**Contexto numerado:**

```text
327: 
328: On viewports where `@media (hover: none)` matches (touch devices), the trigger SHALL render permanently in its expanded "+ Add" form (not the faint baseline) since there is no hover state to reveal richer affordances. The menu opens on tap.
329: 
330: The trigger and menu SHALL be fully keyboard-accessible: Tab focuses the trigger, Enter/Space opens the menu, arrow keys navigate items, Escape closes the menu. The menu SHALL implement the WAI-ARIA Menu pattern per "Tooltip and popover keyboard accessibility" — `role="menu"` on the popover, `role="menuitem"` on each option, focus trapped while open.
331: 
332: To avoid tab-order noise across the 7-day grid, each `DayColumn` SHALL act as a single tab stop (`role="group"` with a roving tabindex pattern). Tab moves between columns; arrow keys (Left/Right between columns, Up/Down within a column) move focus among the column's interactive items including the empty-day trigger. The first interactive item in each column receives focus when the column is reached via Tab; subsequent arrow-key presses traverse the cards and the empty-day trigger in their visual order.
333: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 37: 74f6675f66b31d77, linha 49

```text
Repository: miguelaleiva/protectora-mascotas-frontend
Path: openspec/changes/premium-aesthetic-redesign/specs/form-ux-improvement/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Forms SHALL maintain accessibility standards
Sampled heading: -
Group: -
Original label: 1
Original categories: compliance;interaction
Original comment: WCAG labels errors keyboard
```

**Linha amostrada:**

```text
Login and Register forms SHALL maintain WCAG 2.1 AA compliance with proper labels, error announcements, and keyboard navigation.
```

**Contexto numerado:**

```text
46: - **AND** the button has appropriate padding and border-radius
47: 
48: ### Requirement: Forms SHALL maintain accessibility standards
49: Login and Register forms SHALL maintain WCAG 2.1 AA compliance with proper labels, error announcements, and keyboard navigation.
50: 
51: #### Scenario: Form accessibility
52: - **WHEN** a user navigates the form with keyboard
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 38: ad2ac024abe66210, linha 257

```text
Repository: SeanChenR/vellum
Path: openspec/specs/a11y/spec.md
Heading path: # a11y Specification > ## Requirements > ### Requirement: Icon-only buttons must declare an accessible label
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;general
Original comment: icon button aria-label
```

**Linha amostrada:**

```text
The system SHALL ensure that every `<button>` element whose only visible content is an SVG icon or an image (i.e., the button has no rendered text node) declares an `aria-label` (or `aria-labelledby`) attribute whose value comes from the i18n namespace. The system SHALL provide a static lint-style test (`apps/web/src/a11y/icon-button-audit.test.ts`) that scans every TSX source file under `apps/web/src/` (excluding test files) and fails when it finds an icon-only button without an accessible label.
```

**Contexto numerado:**

```text
254: ---
255: ### Requirement: Icon-only buttons must declare an accessible label
256: 
257: The system SHALL ensure that every `<button>` element whose only visible content is an SVG icon or an image (i.e., the button has no rendered text node) declares an `aria-label` (or `aria-labelledby`) attribute whose value comes from the i18n namespace. The system SHALL provide a static lint-style test (`apps/web/src/a11y/icon-button-audit.test.ts`) that scans every TSX source file under `apps/web/src/` (excluding test files) and fails when it finds an icon-only button without an accessible label.
258: 
259: #### Scenario: Audit fails on icon-only button without aria-label
260: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 39: de37ad1bf5735c12, linha 144

```text
Repository: oinsio/clear-progress
Path: openspec/specs/upload-error-messages/spec.md
Heading path: # Capability: Upload Error Messages > ## Requirements > ### Requirement: Rejected files error message for multi-file drop
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;semantic
Original comment: role=alert screen reader
```

**Linha amostrada:**

```text
When files are rejected during a multi-file drop, the error message SHALL list the filenames of rejected files. The message SHALL be localized and use `role="alert"` for screen reader announcement. Implements FR7, UX3, UX4 of attachment-drag-and-drop.
```

**Contexto numerado:**

```text
141: 
142: ### Requirement: Rejected files error message for multi-file drop
143: 
144: When files are rejected during a multi-file drop, the error message SHALL list the filenames of rejected files. The message SHALL be localized and use `role="alert"` for screen reader announcement. Implements FR7, UX3, UX4 of attachment-drag-and-drop.
145: 
146: #### Scenario: Error lists rejected filenames
147: 
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 40: dedc93ea55547bde, linha 48

```text
Repository: royvillasana/VortSpec
Path: openspec/changes/archive/2026-07-04-implement-design-inspector/specs/inspector-components/spec.md
Heading path: ## ADDED Requirements > ### Requirement: Checks row
Sampled heading: -
Group: -
Original label: 1
Original categories: compliance;interaction;visual
Original comment: same
```

**Linha amostrada:**

```text
Below the preview, a CHECKS row SHALL display computed checks: variant render coverage (e.g., "Renders 9/9"), text contrast ratio against WCAG AA, hit target size (>= 44px), and focus state presence. Failed checks SHALL link to their corresponding issue.
```

**Contexto numerado:**

```text
45: - **AND** the edit SHALL be offered as an IRPatch ("Apply as change") rather than mutating silently
46: 
47: ### Requirement: Checks row
48: Below the preview, a CHECKS row SHALL display computed checks: variant render coverage (e.g., "Renders 9/9"), text contrast ratio against WCAG AA, hit target size (>= 44px), and focus state presence. Failed checks SHALL link to their corresponding issue.
49: 
50: #### Scenario: Checks row displays pass/fail
51: - **WHEN** the Button component passes all variant renders but fails focus state check
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 41: dfbb7074c925b63d, linha 187

```text
Repository: silviot/nc_kyutai_live_transcriptions_go
Path: openspec/changes/implement-go-transcription/specs/transcription/spec.md
Heading path: # Specification: Live Transcription Service (Go) > ## ADDED Requirements > ### Requirement: Transcript Delivery
Sampled heading: -
Group: -
Original label: 1
Original categories: media
Original comment: closed captions
```

**Linha amostrada:**

```text
The transcription service SHALL deliver transcripts to Nextcloud Talk as closed captions via HPB.
```

**Contexto numerado:**

```text
184: ---
185: 
186: ### Requirement: Transcript Delivery
187: The transcription service SHALL deliver transcripts to Nextcloud Talk as closed captions via HPB.
188: 
189: #### Scenario: Transcript Routing
190: - **WHEN** Modal provides transcript token
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

## Item 42: ebe647d6fd3dbb24, linha 267

```text
Repository: Ezequiel-Alarcon/Food-Store-Gestion
Path: openspec/changes/archive/2026-05-14-checkout-frontend/specs/checkout-card-payment/spec.md
Heading path: ## ADDED Requirements > ### Non-functional Requirements
Sampled heading: -
Group: -
Original label: 1
Original categories: assistive_technology;compliance;general;semantic;visual
Original comment: NFR-CP05 accessibility
```

**Linha amostrada:**

```text
- **NFR-CP05 — Accessibility:** El formulario del Brick debe ser navegable por teclado. Los mensajes de error y éxito deben ser anunciados por lectores de pantalla (`role="alert"`, `aria-live="polite"`). El contraste de color debe cumplir WCAG AA.
```

**Contexto numerado:**

```text
264: - **NFR-CP02 — Polling Limit:** El polling de estado de pago no debe exceder 30 requests (90 segundos máximo). Al alcanzar el límite, se informa al usuario y se detiene el polling.
265: - **NFR-CP03 — Responsive Design:** La página de checkout debe ser responsive (mobile-first). En desktop, el resumen del pedido se muestra en una columna lateral derecha; en mobile, el resumen colapsa arriba del formulario de pago.
266: - **NFR-CP04 — Toast Notifications:** Toda acción del usuario debe tener feedback visual vía toast: pago creado (info), pago aprobado (success), pago rechazado (error), error de red (error), dirección agregada (success), pedido creado (info).
267: - **NFR-CP05 — Accessibility:** El formulario del Brick debe ser navegable por teclado. Los mensajes de error y éxito deben ser anunciados por lectores de pantalla (`role="alert"`, `aria-live="polite"`). El contraste de color debe cumplir WCAG AA.
268: - **NFR-CP06 — No Card Data Logging:** El frontend no debe loguear ni almacenar en localStorage/sessionStorage ningún dato de tarjeta ni el token de pago. El token solo debe estar en memoria durante el request al backend.
```

**Revisão humana:** julgamento ___; categorias ___; justificativa ___; avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.

