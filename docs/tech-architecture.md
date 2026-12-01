# Website and tech architecture

| Layer | Choice |
|---|---|
| Framework | TanStack Start v1 (React 19, Vite, SSR on Cloudflare Workers / edge) |
| Styling | Tailwind CSS v4, shadcn/ui design tokens |
| Backend and database | Lovable Cloud / PostgreSQL (Supabase with row-level security) |
| Payments | Stripe Checkout with automatic tax (every line item needs a `tax_code`), Apple Pay on Safari, idempotent webhooks with backup verification |
| Quoting | Deterministic rule-based matcher against `PACKAGES`; manual-quote fallback if unmatched or non-white background |
| Transactional email | notify.azretrocurbappeal.com (email only, no SMS) |
| Hosting / builder | Lovable (preview: https://curb-appeal-retro.lovable.app) |

The site's source lives in Lovable, not in this repo.
