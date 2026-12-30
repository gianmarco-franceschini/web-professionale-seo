# Professional Web Design & SEO

A reusable AI skill and standalone prompt for analyzing, improving, and building professional websites. It provides a structured workflow for visual design, web development, accessibility, performance, technical and on-page SEO, keyword research, and metadata writing.

Designed for marketers, freelancers, and professionals working with AI assistants. The skill instructions and standalone prompt are written in **Italian**; this README is in English.

## Main capabilities

- Audit existing websites and prioritize findings with supporting evidence.
- Define a visual direction based on the business, audience, and brand.
- Improve responsive layouts, navigation, calls to action, and accessibility.
- Review performance and technical implementation using available tools.
- Research keywords across the SEO tools you have (SEOZoom, Semrush, SISTRIX, Ahrefs, OpenSEO, Search Console) or from their CSV exports, with a no-subscription path based on reliable free sources.
- Plan page-level keywords and internal links, and write titles and meta descriptions with alternatives and a length check.
- Review crawlability, canonical URLs, robots directives, sitemaps, and structured data where relevant.
- Implement authorized changes and report what was proposed, applied, and verified.

## Files

| File | Purpose |
| --- | --- |
| `SKILL.md` | Skill instructions for compatible AI agents. |
| `references/` | SEO modules loaded on demand: audit, keywords, free sources, metadata, competitors, local SEO, Search Console setup, backlinks, monitoring, AI visibility, client report. |
| `scripts/unisci_keyword.py` | Merges keyword exports from different tools into one CSV, keeping each source's values separate. Python 3, no dependencies. |
| `scripts/estrai_metadati.py` | Reads title, description, H1, canonical and robots from public pages or a sitemap into a CSV. Python 3, no dependencies. |
| `scripts/controlla_metadati.py` | Counts characters and flags empty or duplicate titles and descriptions. Python 3, no dependencies. |
| `PROMPT-UNIVERSALE.txt` | The core web, keyword and metadata workflow as a standalone prompt, for assistants that cannot load skill folders. It does not include the `references/` modules or the scripts. |
| `README.md` | Overview, usage instructions, examples, and limitations. |

## Using the skill with compatible agents

The skill is plain Markdown with optional Python scripts and does not depend on a specific AI product. Tool names in the modules are examples: the agent uses whatever equivalent it has.

Import the whole skill folder (preferred, so the modules are available) or `SKILL.md` according to your platform's instructions. Installation paths and supported formats vary by product. Downloading this repository does not automatically install the skill in your account.

## Using the standalone prompt

Copy `PROMPT-UNIVERSALE.txt` into your assistant's custom instructions, project instructions, or the first message of a new conversation.

Instruction length limits and file support vary by platform. If necessary, attach the file and explicitly ask the assistant to follow it. Do not assume it has read an attachment without confirmation.

## What to provide

- The website URL or project files, or a description of the new website.
- The business, target audience, language, and relevant geographic area.
- The main goal, such as enquiries, bookings, or sales.
- Available brand materials, content, and technical constraints.
- Authorized access and the scope of changes, including whether publishing is permitted.

## Expected deliverables

Depending on the request and available tools, the workflow can produce:

- An audit with page or file references, evidence, impact, priorities, and recommended actions.
- A visual direction with reasons tied to the business and audience.
- A page-level SEO table covering intent, titles, descriptions, canonical URLs, and implementation status.
- Authorized code or content changes, with a record of the checks performed.
- A handover explaining results, unverified items, and remaining work.

The assistant should distinguish recommendations from applied changes and verified results.

## Example: audit an existing website

> Follow the skill instructions and audit [website URL]. Business: [business]. Audience: [audience]. Goal: [goal]. Language and location: [language and area]. For now, provide an audit with prioritized findings and a table of proposed titles and meta descriptions for the pages examined. Do not modify or publish the website.

## Example: improve an existing website

> Follow the skill instructions to improve this project. Website: [URL]. Authorized source files or CMS: [location]. Goal: [goal]. Preserve useful URLs and the brand identity. Apply appropriate design, development, and SEO improvements, then verify the result using the available tools. Publishing is outside the scope of this request.

## Example: create a new website

> Follow the skill instructions and create a website for [business], aimed at [audience], with the goal of [enquiries, bookings, or sales]. Language: [language]. Location: [area]. Required pages: [pages]. Available materials: [materials]. Stack or platform: [technology]. Prepare the website and page-level metadata, check mobile layouts and functionality, and identify anything missing before launch.

## Practical example: a junior marketer's portfolio

> Use the attached skill to review my digital marketing portfolio. I am a junior marketer looking for my first role in Verona, Italy. The audience is recruiters and marketing agencies. Website: [portfolio URL]. Focus on the homepage, profile, projects, and contact sections. Assess whether my work and skills are clear, check navigation and mobile usability where your tools allow it, and propose SEO titles and descriptions based on the actual content. Do not invent professional experience, clients, testimonials, or results. Deliver a prioritized audit first; do not modify or publish the website.

This is an example request, not a claim that a website audit has been performed.

## Requirements and limitations

These instructions guide an AI assistant; they do not add tools, accounts, or access permissions.

- Data from SEO suites requires your own account, connection or export, and may consume credits. The skill asks before spending them.
- Inspecting a live website requires browsing tools or materials supplied by the user.
- Applying changes requires authorized access to project files or a CMS.
- Measuring performance, checking functionality, and confirming indexing require appropriate tools or verified data.
- A text-only assistant can review supplied materials and produce recommendations, code, and instructions, but cannot automatically apply or verify changes.

Compatibility, instruction following, and results vary across AI platforms. Untested checks must be reported as unverified. Search rankings, rich results, and commercial outcomes are not guaranteed.

Publishing or changing production requires authorization from the user. Credentials and secrets must stay out of public files and repositories.

## Author

Gianmarco Franceschini
