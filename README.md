# Alcanza Global Exim website

Marketing website for Alcanza Global Exim LLP: export of Indian spices and coconut, and local distribution in the UAE. Live on GitHub Pages.

## Files

- `index.html`, `about.html`, `gallery.html` – the published pages. Photos live in `images/` (free Unsplash photos, see `images/CREDITS.md`).
- `source/template.html` – the editable source. Run `python3 source/build.py source/template.html index.html` then `python3 source/pages.py index.html .` to rebuild; about and gallery reuse the home page's header, footer and styles. The gallery list `G` is in `source/pages.py`.

## Editing content

Lists near the top of the script in `source/template.html`:

- `P` – export product cards, `MORE` – "also available" chips
- `LF` and `LR` – local supply facts and the local range table (**sample data, replace before launch**)
- `MK` – markets, `ST` – order steps
- `RG` – registrations (shown as "In process" until numbers are added), `DC` – shipment documents

The quote form sends to the Trade Desk Supabase table `web_enquiries`. Partner & team login links to https://shafeqmohammed.github.io/Alcanza-trade-desk/.

Live: https://shafeqmohammed.github.io/alcanza-website/ (Option B: /option-b/)
