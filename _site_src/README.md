# Lavage Daba

GitHub Pages publishes the checked-in HTML. There is no JavaScript build, server or external CDN.

- Change package details, neighbourhoods, FAQs and suggestions in `_site_src/content.py`.
- Edit page sections, metadata, reservation links and schema in `_site_src/build.py`.
- Run `python3 -B _site_src/build.py` and commit the HTML with its source.
- The app support and privacy documents are standalone. App assistance and website bookings have separate telephone numbers.
- Serve from the repository root with `python3 -m http.server 4173 --bind 127.0.0.1`. Start at `http://127.0.0.1:4173/`.
- See the GitHub Actions workflow for Chrome and WebKit checks. The tests intercept WhatsApp navigation. No reservation is sent.

The three packs link straight to WhatsApp. The detailed form builds the message in the browser. The appointment is confirmed by the team. The hero switch loads its second image on demand. All photography is illustrative.

The site dispatches phone_click, whatsapp_click and booking_submit through gtag when present, or queues them in dataLayer. No measurement ID is set. These events describe clicks and form submissions, not confirmed bookings.
