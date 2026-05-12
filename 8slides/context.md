# MPS Presentation Project — Context for AI Contributors

This document is the **source of truth** for tone, structure, branding, and slide intent for the MPS Group digital presentation work. Any model or human continuing this project should read it before editing HTML slides, adding sections, or changing messaging.

---

## Project Overview

This repository supports a **client presentation for MPS Group** (industrial services: waste management, facilities/paint shop, cleaning, wastewater, and related markets). The deck is produced on behalf of the delivery partner (e.g., White Label Resell) to win and scope ongoing work.

**Purpose:** Position the team as a **premium** partner for **digital marketing, SEO, content, analytics, and hosting** — not as a generic dev shop or a process-consulting PDF.

**Audience posture:** MPS’s digital function is small; the story must emphasize **what they get** and **why it is safe to buy**, without teaching them enough to replicate the full stack in-house.

**Primary artifact:** `MPS Digital Transformation Presentation V2.html` — full proposal deck (navigation, slide picker, modular sections).

**Supplementary artifact:** `8slides/MPS-Supplementary-Deck.html` — isolated slides intended to be **merged later** into the primary deck (PHP, hosting, email deliverables, competitor research, workflow, article samples, access).

**Non-negotiable emphasis:** The presentation must focus on **outcomes and deliverables**, not internal processes, engineering playbooks, or “how we build it” detail.

---

## Core Presentation Philosophy

The AI (and any contributor) must internalize the following:

### Do **not**

- Expose **“secret sauce”** — no proprietary prompts, internal tooling steps, or agency trade secrets.
- Explain **implementation detail** (e.g., exact cron jobs, repo structure, or how engineers sequence tickets) unless the client explicitly asked for a technical appendix *and* that scope is approved.
- Produce **journey maps**, **dense flowcharts**, or **step-by-step technical diagrams** as the main visual for a slide.
- **Overload slides with text** — no walls of copy, inconsistent title sizes, or paragraph stacks that read like a document.
- Frame deliverables as **“here is how we work so you can DIY”** — that undermines the commercial goal.

### Do

- Show **what the client receives**: named artifacts, mockups, reports, environments, and measurable outcomes.
- Use **tangible deliverables** as the hero: “this is the thing in your hands / inbox / CMS.”
- Prefer **premium digital product visuals**: cards, dashboards, browser chrome, report covers, staged UI — **SaaS-style** clarity, not internal wiki diagrams.
- Ask on every slide: **“What value does the client receive?”** If the answer is process-only, redesign the slide.

---

## Design Direction

### Visual language (target)

- **Minimal text** — headlines + short supporting lines; bullets only when essential.
- **Large visuals** — mockups, UI cards, charts, and brand lockups dominate the canvas.
- **Product bundle feeling** — email pack + landing page + report reads as a **kit**, not a methodology slide.
- **Dashboard-style layouts** — KPI tiles, table excerpts, chart snippets where data is the proof.
- **Floating UI cards** — soft shadows, rounded corners, restrained borders; depth without clutter.
- **Mockups** — browser frames, WordPress admin chrome, email clients, analytics summaries — always in service of “you receive this.”
- **Clean spacing** — generous padding, aligned grids, no overlapping elements at common breakpoints.
- **Consistent typography** — one family (e.g., Inter) with a clear scale; no random font switches per slide.
- **Premium SaaS aesthetic** — calm neutrals, disciplined accent color, crisp hierarchy.

### Avoid

- **Developer-first slides** (code dumps, architecture unless sold as a separate technical scope).
- **Flowcharts everywhere** and **arrow spaghetti** as the default layout language.
- **Dense paragraphs** and inconsistent title treatment slide-to-slide.
- **Inconsistent typography** (mixed weights, sizes, or eyebrow patterns without a system).

---

## Branding Rules

Two visual systems coexist; **do not mix them on the same slide** without an explicit design decision.

### MPS branding (teal / light UI)

Use for:

- General **marketing** positioning.
- **Hosting** and **infrastructure** deliverables.
- **PHP / security / maintenance** risk and protection story.
- **Email marketing deliverables** (positioned as campaign assets, not “SEO Content AI”).
- **Platform access** and integrations overview (unless the slide is purely SEO research).

Reference implementation: MPS CSS variables and light cards in `MPS Digital Transformation Presentation V2.html` (`:root` — e.g., `--mps-primary`, light backgrounds).

### SEO Content AI branding (dark / gradient accent)

Use for:

- **SEO strategy**, **content strategy**, **competitor organic research**, **SERP/content performance** storylines.
- **SEO content workflow** (the allowed workflow exception — still minimal).
- **Article proof** when framed as **SEO Content AI output** (dark section chrome can wrap proof; the **article HTML itself** should remain unaltered — see Article Examples).

Reference implementation: `.scai-slide`, `.scai-strat-slide` and related rules in the primary deck; supplementary deck mirrors the same split.

---

## Required Slides — Detailed Requirements

### Email Marketing Deliverables

**Intent:** Upsell or clarify optional **email / lifecycle** scope. Chris feedback: do **not** sell “cold email methodology” as a heavy process; engineers are constrained — keep scope realistic. Show **outcomes and artifacts**, not compliance lectures or send infrastructure deep-dives in the main story.

**What to show (visually):**

- **Email writing deliverables** — message bodies, variants, and layout that look like finished creative, not wireframe lorem.
- **Subject lines** — as part of the creative pack (A/B or multi-subject), shown as real lines on a card or device frame.
- **Sequences** — as a **stack or deck** of emails (cadence implied by numbered cards, not a Gantt chart).
- **Funnels** — implied by **landing page + email** pairing: same offer, same visual language — **not** a funnel SaaS map.
- **Landing pages** — simplified LP mock (hero, CTA, form) as a **deliverable surface** tied to the email.
- **Reporting dashboards** — compact chart + KPI strip: opens, clicks, conversions — **leadership-readable**.
- **Audience targeting** — show **two lanes** only: **existing list / customers** vs **net-new / cold list** — as labels on the bundle, not a lecture on data sourcing.
- **Existing vs new customer campaigns** — same visual system, different subtitle or card tab — keeps one slide family coherent.

**Rules:**

- **Deliverables visually** — “ebook / report / LP” energy: physicalized digital products.
- **Do not explain process** — no “step 1 warm inbox step 2…” on the hero slide.

---

### PHP + Security Slide

**Intent:** Justify **ongoing technical care** without turning the slide into a PHP tutorial.

**Content themes:**

- **Risks of outdated PHP and plugins** — downtime, failed upgrades, broken editor experience, CVE exposure (business language first).
- **Security support** — patching posture, monitoring, and risk reduction as **peace of mind**.
- **Compliance** — framed as **reduced incident risk** and audit readiness, not legal advice.
- **Maintenance** — continuity: site stays editable, publishable, and fast enough to support campaigns.

**Visual approach:**

- Three **tiles or cards**: runtime drift, plugin debt, editorial/business risk — each **one short line** + icon or monogram tile.
- Tone: **protection and reliability**, not fear-mongering.

---

### Hosting Deliverables

**Intent:** Show **what hosting with the partner includes** as a **product bundle** (servers, edge, backups, environments).

**Include explicitly:**

- **Cloudways-class managed hosting** (or the actual host name if contractually confirmed) — performance-oriented VPS narrative.
- **Cloudflare provisioning** — edge, DNS, SSL, caching/WAF at a high level.
- **Backups** — scheduled snapshots + **restoration** path called out.
- **Security checks** — posture and monitoring as part of the bundle.
- **Staging + production environments** — review before publish; separate URLs or paths.

**Critical messaging constraint:**

- **Must not imply replacing the client’s IT team.** Copy should allow **full partnership**, **partial access**, or **standalone** operation: “works alongside your IT” / “we can operate the stack you approve.”

**Avoid on this slide:**

- A laundry list of credentials the client must hand over (that belongs on the **access** slide if needed).

---

### Competitor Traffic Research Slides (two-part story)

**Intent:** Prove that **organic search and content** (especially **blogs / content URLs**) are a **growth lever** for competitors — using **data**, not assertions. Leadership may not believe “blogs matter” until they **see traffic tied to URLs**.

**Data source:** **Ahrefs** (or equivalent) exports prepared by SEO (e.g., **Haider**): top pages, top keywords, traffic estimates, **DR**, and URL-level attribution where possible so **blog posts** can be highlighted when they drive meaningful traffic.

**Slide A — Competitors provided by the client**

- Headline: this is **their requested list**.
- Visual: chart/table/matrix with **top pages**, **keywords**, **organic traffic**, **DR** — **placeholder bars acceptable until data is pasted**.
- If a competitor’s traffic is **not** blog-driven, **do not claim blogs** — show the numbers honestly; the narrative adapts.

**Slide B — Additional competitors discovered through research**

- Headline: competitors **not on the original brief** but surfaced via research (e.g., **Perplexity-assisted discovery** + analyst memo).
- Same **Ahrefs-style metrics** for comparability.
- Purpose: show “**you didn’t ask about X, but X is eating organic share**” when true.

**Important:**

- **Visually prove** content marketing drives traffic **when the export supports it** (e.g., top landing URLs are `/blog/…` or resource URLs).
- If data does not support the blog thesis for a given competitor, **show traffic anyway** and avoid false causality.

**Branding:** These slides live under **SEO Content AI** visual system.

---

### SEO Content Workflow Slide

**This is one of the few allowed workflow slides** — still **minimal**, **modern**, and **visually clean** (horizontal stages, cards, or a single disciplined row — not a swimlane poster).

**Stages to include (conceptual order):**

1. **Intake** — guardrails: words/topics to avoid; imagery constraints if relevant.
2. **Keyword / topic filtering** — from research dataset, not from a black box explanation.
3. **Topic selection** — client/stakeholder picks from presented options.
4. **Content generation** — AI-assisted production as **capability**, not prompt engineering.
5. **Staging review** — readable preview in **staging**.
6. **Approval / disapproval** — clear binary outcome; disapproved → rewrite or remove.
7. **Production publishing** — approved items only; **on client timeline**.

**Rules:**

- Show **remediation exists** (rewrite/remove) without a dense decision tree.
- Optional: note that a **short workflow demo** (screen recording) can attach to this section in the merged deck.

**Branding:** SEO Content AI.

---

### Article Examples

**Intent:** Proof that generated **SEO informational content** is publication-ready.

**Rules:**

- Use **real generated articles** (existing HTML files in the repo, e.g., under `8slides/`).
- **Do not redesign** the article markup for the pitch — stakeholders must see **actual output**.
- Presentation chrome (slide frame, title, optional browser chrome) may wrap the article; **the article body stays authentic**.

**Technical note:** If embedding in iframes, opening the deck from `file://` may block sub-resources in some browsers — prefer a **local static server** when reviewing.

---

### Required Access Slide

**Intent:** Clarify **what access enables delivery and measurement**, without sounding adversarial or omniscient about their stack.

**Include:**

- **WordPress** — roles, staging + production, plugin/theme update path as needed for the scope sold.
- **Platform / tool access** — e.g., **Google Analytics**, **Search Console**, **Tag Manager**, and any BI/export tools **actually in scope**.
- **Infrastructure visibility** — only at the level required (host panel, DNS, Cloudflare) — **as agreed**, not as a demand slide.

**Tone:**

- Acknowledge the real stack may be unknown until discovery; **BuiltWith-style recon** is a hint, not gospel.

**Branding:** Typically **MPS** for a cross-cutting “access” slide unless the deck explicitly places it inside the SEO chapter.

---

## Technical Notes (for future AI systems)

- **Maintain consistent spacing and typography** across new slides; copy patterns from adjacent slides in `MPS Digital Transformation Presentation V2.html` before inventing new components.
- **Layouts must stay presentation-ready** at **16:9 full-screen** — test resize; avoid overlapping flex children and overflow clipping bugs (historical feedback: CodePen-era slides had overlap/responsive issues).
- **Modern UI composition** — grids, cards, restrained shadows; align to an implicit 8px or 4px rhythm where the codebase already does.
- **Visual storytelling first** — if a slide has more than ~2 short paragraphs of body copy, split or replace with visuals.
- **Every slide** should answer: **“What value does the client receive?”**
- **Merge strategy:** supplementary slides in `8slides/MPS-Supplementary-Deck.html` should eventually be **transplanted** into the primary deck with the same **nav / slide picker / progress** conventions and `data-nav-title` where titles are non-obvious.
- **Stakeholder feedback archive:** `8slides/chris'sfeedback.txt` — raw voice notes; align slide copy and structure with `context.md` and that file when they conflict, **resolve toward business intent** (deliverables, premium feel, no DIY teardown).

---

## Final Instruction

**Treat this file as the authoritative brief** for all future iterations of the MPS presentation: slide additions, redesigns, copy passes, and merge work. Preserve **business intent** (sell outcomes, protect methodology), **design consistency** (MPS vs SEO Content AI split, minimal text, productized visuals), and **honesty in data slides** (Ahrefs-backed, no fake blog causality).

When in doubt, **reduce text**, **increase product visuals**, and **move process detail out of the client-facing deck** (or to an appendix not shown in the main narrative).
