# Instagram highlights blueprint

Nine highlights, each with a matching cover and Story graphic. Covers follow the style of big creator pages: a round badge, one clean icon, no text on the cover. They're restyled in Diner Red with cream icons and a checkered ring.

| # | Highlight name | Cover icon | Story graphic | Layout reference | What to save into it |
|---|---|---|---|---|---|
| 1 | Our Work | House number plate | `story-our-work.png` "FRESH CURB, FRESH LOOK!" | Hero photo + overlapping card, huge headline | Before/after photos, Reels of the crew painting |
| 2 | Pricing | Price tag | `story-pricing.png` stacked package cards | Stacked headline + cards | One Story per package; Elite marked most popular |
| 3 | Book Now | Calendar + check | `story-book-now.png` "Book your curb in 3 easy steps" | Hero photo + stacked headline | Text-us CTA, booking-page screen recording, CURB10 for first-timers |
| 4 | Service Areas | Map pin | `story-service-areas.png` city chips | Profile-header text post | City list; "text your ZIP and we'll check" |
| 5 | Reviews | Stars | `story-reviews.png` 5.0 Google rating card | Rating card | Screenshots of real Google reviews |
| 6 | Add-Ons | Truck | `story-add-ons.png` "One Truck, Many Tricks" 2x2 grid | Card grid | Bin cleaning, pressure washing, windows, junk haul (no prices) |
| 7 | Promos | $10 coupon | `story-promos.png` "First curb? Code CURB10" | "This or That" side-by-side | CURB10 (first-time customers) |
| 8 | FAQ | Speech bubble + ? | `story-faq.png` 4 numbered Q&As | Profile-header text post | Payment, weather, HOA, fees |
| 9 | Fonts | "123" between rules | `story-fonts.png` all 12 booking-page fonts | Grid | Font choices; real curbs in each font |

Also built: `assets/instagram/feed/feed-fonts.png`, a 1080 × 1350 feed post "PICK YOUR ADDRESS FONT".

## Specs
- **Covers:** 1080 × 1920 PNG; icon and ring inside the center circle so they survive Instagram's circle crop. Preview: `assets/instagram/highlight-covers/_preview-circle-crop.png`.
- **Stories:** 1080 × 1920 PNG. Checkered strip on top, logo, content, then a checkered strip and charcoal footer: "TEXT US (520) 736-2552" / "BOOK ONLINE azretrocurbappeal.com". Key content stays out of the top and bottom ~250 px (Instagram UI). Backgrounds rotate red / cream / charcoal.
- **Feed:** 1080 × 1350 PNG with the same footer.

## Open items before posting
See `docs/decisions-log.md`: the pricing and FAQ Stories still show "+ $10 travel fee" (conflicts with the Nov 23 decision), the fonts were stand-ins for Alfa Slab One / Pacifico, and the Reviews Story needs a real quote if you want one.

## Regenerating
Graphics are built from code in `tools/graphics/`. See that folder's README.
