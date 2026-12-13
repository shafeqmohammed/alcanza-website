# Alcanza Global Exim website

Marketing website for Alcanza Global Exim LLP: export of Indian spices and coconut, and local distribution in the UAE. Live on GitHub Pages.

## Files

- `index.html` – the published page (one self-contained file: styles, logo and illustrations inline).
- `source/template.html` – the editable source. Run `python3 source/build.py source/template.html index.html` to rebuild; it inlines `source/logo.svg` and `source/icon.svg`.

## Editing content

Lists near the top of the script in `source/template.html`:

- `P` – export product cards, `MORE` – "also available" chips
- `LF` and `LR` – local supply facts and the local range table (**sample data, replace before launch**)
- `MK` – markets, `ST` – order steps
- `RG` – registrations (shown as "In process" until numbers are added), `DC` – shipment documents

The quote form sends to the Trade Desk Supabase table `web_enquiries`. Partner & team login links to https://shafeqmohammed.github.io/Alcanza-trade-desk/.
