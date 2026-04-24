# GitHub Publish Checklist

Use this checklist before publishing the project to `github.com/DurellMarshall`.

## Recommended Repository

- Repository name: `revenue-ops-analytics-layer`
- Visibility: Public
- Description: `Revenue operations analytics layer with synthetic CRM, contract, invoice, and pipeline data modeled for Power BI executive reporting.`
- Topics: `power-bi`, `business-intelligence`, `analytics-engineering`, `data-quality`, `sql`, `python`, `revenue-operations`, `portfolio-project`

## Pre-Publish Review

- [ ] Confirm all data is synthetic.
- [ ] Confirm no employer, customer, vendor, or personal private data is included.
- [ ] Confirm screenshots are exported as PNG files.
- [ ] Confirm README screenshots render locally.
- [ ] Confirm the Power BI file can open.
- [ ] Confirm `python/generate_synthetic_data.py` and `python/build_curated_model.py` run successfully.
- [ ] Confirm SQL files are documentation-safe and do not include credentials.
- [ ] Confirm the resume, personal phone number, and private email are not included in the repo.
- [ ] Confirm local-only Carrd captures and job-search planning notes are ignored by git.

## Suggested GitHub Setup

```powershell
git init
git add .
git commit -m "Initial portfolio project: revenue ops analytics layer"
git branch -M main
git remote add origin https://github.com/DurellMarshall/revenue-ops-analytics-layer.git
git push -u origin main
```

Only run the remote/push commands after the GitHub repository exists and the final file review is complete.

## Portfolio Link Targets

After publishing, update:

- Notion portfolio project artifact link
- Super project button
- GitHub profile pinned repositories
- LinkedIn featured/project section
