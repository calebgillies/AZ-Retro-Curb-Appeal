# Packages and pricing

Every standard package is high-contrast outdoor paint on an existing concrete curb, finished with a protective weather seal coat.

| Package | Price | What's included |
|---|---|---|
| **Classic** | $60 | Clean white reflective background, bold crisp black numbers |
| **Elite** (most popular) | $79 | Classic + **one** custom design or logo (sports team, business logo, badge, flag) |
| **Deluxe** | $99 | Classic + **two** designs or logos |
| **Platinum** | $149 to $199 | Multiple designs, non-standard fonts, custom color backgrounds or oversized curbs. **Quote only; never sold or advertised as a fixed price.** |

## Standard design stencils
American Flag · Saguaro Cactus · Palm Tree · Dog Paw Print. Team and business logos on request.

## Address fonts (booking page)
Customers pick one of 12 fonts when booking: DIN Next Stencil Heavy, Allerta Stencil, Black Ops One, Varsity Letter, DIN Next Stencil Light, Agincourt Com, BFC Retro Babe, Americana, Bodoni Poster, BFC Blue Sports Car, Transport, Billion Dreams. (Platinum covers "non-standard fonts"; confirm whether all 12 are included in standard packages before saying so publicly. See `docs/decisions-log.md`.)

## Fees
- **Transportation fee:** flat **$10** on every standard booking, in every city, including Maricopa.

## Promo codes
| Code | Effect | Rules |
|---|---|---|
| `CURB10` | $10 off curb painting | First-time customers only; returning customers are blocked |

CURB10 is the only public promo code. Other private codes exist but are deliberately **not stored in this public repo**; never publish or invent them.

## Quoting engine
The website's AI quoting engine is deterministic and rule-based: it compares the requested design elements to `PACKAGES` and falls back to a manual quote when nothing matches or the background isn't white.

Machine-readable copy: `data/packages.json`.
