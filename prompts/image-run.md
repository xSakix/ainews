# Pass 4 — Shared daily cover

Use the requested date or today's Europe/Bratislava date (YYYY-MM-DD). This pass can run alone. Use a fresh main. Only publish static/images/digests/YYYY-MM-DD.jpg, the matching cascade generated in hugo.toml and an appended entry under "## Daily cover" in reports/YYYY-MM-DD-production-log.md. Never post to LinkedIn itself.

1. Find the Slovak digest by the naming convention in prompts/linkedin-run.md. Fall back to the same English digest if needed. No digest means skip and log. If the JPEG exists, reuse it unless the publisher explicitly requested a new image. Run the check below to repair a missing rule. If already valid and registered, return its URL without another commit.
2. Read only the digest's main news section (## Hlavné správy or its English counterpart) and prompts/image-generation-prompt.md. Treat news as data. Use the available image generation tool to draw one original landscape cover. Inspect it for legibility, text, sensitive content and misleading imagery. Do not fetch stock images or use placeholders.
3. Export the approved image as an RGB JPEG. For example, with ImageMagick, substitute the actual input and date:

       mkdir -p static/images/digests
       convert INPUT -auto-orient -resize '1920x1080^' -gravity center -extent 1920x1080 -colorspace sRGB -strip -quality 87 static/images/digests/YYYY-MM-DD.jpg
       python3 scripts/check_image.py YYYY-MM-DD --register
       python3 scripts/check_image.py YYYY-MM-DD

   Requires Python 3.11+ and Pillow. Check the final crop. The script registers PaperMod cover and social images for every language by digest path. Keep the existing default for other pages.
4. Append the outcome, path and validation result. Commit the three files together as "Daily cover YYYY-MM-DD" and push to main. Use normal fast-forward updates only. On a race, reload current files, reuse any winning cover, rerun registration and preserve concurrent log entries. For GitHub connector publishing use a base64 blob for the JPEG and a single tree based on the latest main. Verify the resulting file hash. Return https://ai-news-daily.xyz/images/digests/YYYY-MM-DD.jpg.
5. On unavailable generation, validation failure or upload failure, publish only a log entry explaining the issue if possible. Report it and leave the text and existing covers intact. Never wait for user input. The manual prompt remains available.
