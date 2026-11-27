# Tools — a resource-constrained founder's stack, by criteria

Use inside `arch`, `build`, `ops`, `metrics`, `automate`, `seo`, `support` and anywhere a founder asks "what should I use for X?". **Tools and prices change monthly; this file gives *selection criteria and examples*, not a ranking.** Before recommending a specific tool, check its current pricing, free-tier limits and status (a quick web search for the specific fact is allowed and encouraged; search generic category terms only, never the user's project details). Where infounder is unsure a tool still exists or its price, it says "check whether…". Evidence tags: `sources.md`.

## How to choose (applies to every category)
1. **Is it needed now?** Pre-PMF: a spreadsheet and Gmail beat a tool stack for the first ~50-100 users (`ai-era.md` §3).
2. **Time to first value:** can you be productive in an afternoon?
3. **Free tier or low floor,** and the **cliff** when you exceed it (`cost`).
4. **Data export and lock-in:** can you leave in a day with your data?
5. **Reliability and longevity:** acquisition or shutdown risk (vendors have vanished or changed terms: e.g., a popular merchant-of-record was absorbed by a larger payments company `[mixed: mor26]`).
6. **Security and privacy:** where data lives, subprocessors, SSO/MFA, retention, a DPA if you handle EU personal data (`legal`).
7. **Fewest tools wins;** one tool that's 80% right beats three that integrate badly.

## Categories, with examples (non-exhaustive; verify before use)
| Need | What to look for | Examples |
|---|---|---|
| **Hosting and deploy** | One-command deploys, preview environments, rollbacks, sane scaling and pricing | Vercel, Cloudflare, Fly.io, Render, Railway, a small VPS |
| **Database** | Managed Postgres with backups and point-in-time restore | Supabase, Neon, a cloud provider's managed Postgres |
| **Auth** | Don't build it; MFA, social login, per-user pricing cliff | Clerk, Supabase Auth, Auth0, Better Auth (self-hosted) |
| **Payments and tax** | Hosted checkout, subscriptions, dunning, tax handling; a **merchant of record** removes sales-tax/VAT filing for a higher fee | Stripe, Paddle, Polar, Lemon Squeezy (check status), PayPal |
| **Email** | Transactional vs marketing, deliverability tooling, SPF/DKIM/DMARC | Resend, Postmark, Loops, Buttondown, Beehiiv |
| **Product analytics** | Event tracking, funnels, session replay, consent handling, generous free tier | PostHog, Plausible, Umami, Mixpanel, Amplitude |
| **Error and uptime monitoring** | Alerts that wake you for real problems | Sentry, Better Stack, UptimeRobot |
| **Support** | Shared inbox, macros, help center, low floor | Crisp, Plain, Help Scout, Intercom (cost cliff) |
| **CRM and outreach** | A spreadsheet first; then a light CRM; separate cold-email domain | Attio, HubSpot Free, Pipedrive, Instantly-style senders (mind deliverability and terms) |
| **SEO and research** | Search Console is free and primary; add one keyword tool | Google Search Console, Ahrefs Webmaster Tools, Google Trends, Semrush |
| **Design** | Collaborative design, tokens, prototypes | Figma, Penpot, shadcn/ui, Tailwind |
| **Forms and scheduling** | Embedded forms, calendar links | Tally, Cal.com, Calendly |
| **Docs and notes** | Plain text you own | Markdown + git, Notion, Obsidian |
| **Automation** | Triggers + actions with logs and failure alerts | n8n, Zapier, Make, GitHub Actions, cron + scripts |
| **AI coding and agents** | Keeps a human in the diff; works with your repo and tests | Claude Code, Cursor, v0, Lovable/Bolt-style builders (review authz by hand: `engineering.md` §3) |
| **LLM APIs** | Quality, price, caching/batch discounts, data terms, rate limits | Anthropic, OpenAI, Google (verify current models and pricing) |
| **Legal and company** | Standard docs and filings | Stripe Atlas, Clerky, a startup lawyer for what templates don't cover |
| **Bookkeeping and banking** | Separate accounts, bank feeds, export, accountant-friendly | A business bank account, a bookkeeping app, a CPA |
| **Security hygiene** | Secrets and credentials out of your head and repo | A password manager, 2FA keys, a secrets manager, dependency audit in CI |

## A minimum stack for a solo web product (illustrative)
A framework you know + a managed Postgres + hosted auth + hosted checkout (or a merchant of record) + transactional email + error tracking + simple analytics + one deploy platform + a password manager + a business bank account. Everything else waits for a pain you've felt.

## Workflows that save the most founder-hours
Search Console + a weekly content brief (`seo`) · a spreadsheet CRM and a sequence template (`sell`) · a shared inbox with five macros (`support`) · a weekly metrics digest posted to yourself (`metrics`) · CI that runs the critical-path tests and a deploy you can roll back with one command (`build`) · a quarterly tool audit (`ops`) · a journal file in the repo (`log`).
