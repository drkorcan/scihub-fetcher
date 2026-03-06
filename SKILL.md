---
name: scihub-fetcher
description: Fetches academic paper PDFs from Sci-Hub using DOI or URL. | DOI veya URL kullanarak Sci-Hub üzerinden bilimsel makale PDF'lerini indirir.
---

# Sci-Hub Fetcher

This skill enables you to automatically download full-text academic papers (PDFs) using Sci-Hub mirrors.

## Usage Scenarios

- "Download the paper with this DOI: 10.1038/s41586-021-03430-5"
- "Fetch this article from Sci-Hub: https://doi.org/10.1126/science.abc1234"
- "Find the PDF for this article and save it."

## How It Works

When triggered, the skill runs the `scripts/download.py` script in the background. This script:
1. Cleans the provided DOI.
2. Checks active Sci-Hub mirrors (e.g., sci-hub.se, sci-hub.st).
3. Locates the PDF download link and saves it to the `./fulltext` directory.

## Important Notes

- **Success Rate:** Only articles available in the Sci-Hub database can be downloaded.
- **File Path:** By default, all PDFs are saved in the `fulltext/` folder at the root of the project.
- **Dependencies:** Requires the `requests` and `beautifulsoup4` libraries to be installed.

## Command Structure

Gemini executes the following command in the background:
```bash
python <skill_path>/scripts/download.py "<DOI>" "<Article_Title>"
```
