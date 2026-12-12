# Essex Paranormal — Complete Website Restoration

## Source of truth

Restored from the complete customer website represented by Cloudflare Worker `essex-paranormal`, production version **241** (version ID `2e33fdd9-4f54-4d13-8a2f-1aafcea352b2`). Its source annotation identifies commit `39a6f6c535c2efd618ab80f005d329a61e926032`.

The restored public asset tree is based on that production snapshot. The current production domain was checked against the version-specific URL; the homepage, Shop, author page, Media Archive, ParaMeet 2027 and Project Biggin returned byte-for-byte identical page responses.

## Restored customer content

- Homepage and original Meet Lewis section, retaining Lewis McDiarmid's existing biography and photograph.
- Author showcase for *The Terrified Investigator — Book One: The Darkness Beneath*.
- Original front and back book covers and poster artwork.
- Original 34-second trailer. The source fragments were restored and the playback MP4 rebuilt using `scripts/prepare-book-media.py`; the rebuilt playback file matches the production asset checksum.
- Original Amazon short link retained exactly as supplied: https://amzn.eu/d/0eZYsLry.
- Original Shop page at `/shop/`, including its Wix Stores destinations.
- Media Archive at `/media-archive/`, including the gallery index, images and archive scripts.
- ParaMeet 2027 page and poster.
- Project Biggin page and artwork.
- Investigation archive, HMP Ashwell, Grain Battery and Beelitz-Heilstätten pages and photographs.
- Existing homepage sections for experiences, upcoming events, gallery, community, social links and contact.
- Existing legal page and legacy route handling.

## Shop and external provider

The original external shop provider is **Wix Stores**. The original catalogue and checkout are not duplicated or replaced.

- Shop catalogue: https://lewismcdiarmid.wixsite.com/my-site-2/category/all-products
- Book product page: https://lewismcdiarmid.wixsite.com/my-site-2/product-page/the-terrified-investigator-book-one-the-darkness-beneath

Both Wix destinations responded successfully during the 12 December 2026 check. The live Wix catalogue showed the book at £9.99 and in stock, and the Essex Road Trip product at £9.99 and out of stock. These values remain controlled by Wix and are not hard-coded into this website.

The original Amazon short link returned HTTP 404 during the same check. It has deliberately not been replaced with an unverified link.

## Booking and payment protection

The existing `/booking-events` and `/bookings.html` customer booking journey and calendar are retained from the production website snapshot. Existing Supabase public-content and SumUp/payment integrations have not been reconfigured. No booking, payment, customer record, Supabase data or Control Room published content was changed.

The Shop's existing Wix booking-state handling is retained separately; it is not a replacement for the website booking calendar.

## Withdrawn content

The withdrawn Moira Furnace event listing and its public artwork remain removed, consistent with production version 241. They have not been reintroduced.

## Build and verification

- Original book media source fragments restored.
- Trailer assembly and checksum verification passed.
- Book page renderer completed.
- JavaScript syntax checks passed for the Worker, homepage, author, shop, investigations, Media Archive and ParaMeet scripts.
- `books.json` and Media Archive gallery JSON validation passed.
- Wrangler dry-run completed successfully.
- Production page and asset checks were read-only.

## Release boundary

This restoration is prepared on `feature/ghost-hunt-booking-banner-2026-12-12`. It is not merged into `main` and has not been deployed to production. The existing production website and customer booking/payment data remain untouched.

The supplied Ghost Hunt banner is a separate follow-on change and must use the exact original artwork; no substitute or placeholder artwork is included here.
