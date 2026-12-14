# Beth Miller, LCSW Website

Created by Andrew Coad. Live at https://www.bethmillerlcsw.com (GitHub Pages, `main` branch).

## Structure

- `index.html`, `about/`, `adoption/`, `reviews/`, `faq/`, `forms/`, `contact/`: the pages
- `css/site.css`: all styles (plain CSS, no build step)
- `img/`: photos (resized for the web)
- `forms/downloads/`: client PDFs
- `_build/build.py`: generates the pages' HTML from the content it contains

## Editing

To change text, edit `_build/build.py` and run `python3 _build/build.py` from the repository root,
then commit the updated `index.html` files. Style changes go straight into `css/site.css`.
