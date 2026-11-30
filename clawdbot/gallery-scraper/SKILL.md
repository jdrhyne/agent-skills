---
name: gallery-scraper
description: Save visible gallery images from a user-selected gallery and page range using an authorized browser session or directly accessible image URLs.
---

# Gallery scraper

Identify the selected gallery, allowed image origins, page range and output directory. Use an attached, authorized browser for authenticated pages. Inspect visible image links or common data attributes with [the extraction helpers](scripts/extract_patterns.js). Check the original image URL in the page before assuming a thumbnail substitution works. Follow pagination only within the requested range.

Keep private URLs inside the browser when they contain credentials or signed query parameters. For images requiring login, use the site's ordinary download control in the attached browser. Leave locked or purchase-gated items alone. Stop on a denial or rate limit.

For public HTTPS image URLs on one approved origin, create a list with one URL per line and run:

```bash
bash scripts/download_gallery.sh urls.txt ./selected-gallery https://gallery.example/
```

The helper requires Python 3.8 or later. The third argument is the gallery referer. If public images are on a different approved CDN, set `GALLERY_IMAGE_HOST` to its exact hostname. The optional fourth argument limits concurrent downloads (1–8). The helper skips existing filenames, rejects duplicate names within the input and stops before the next batch on failure. Up to the configured number of requests may already be in flight. Check the resulting file count and inspect representative images before reporting completion.
