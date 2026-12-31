# Git workflow and deployment notes

## Suggested commit sequence
```bash
git init
git add index.html style.css README.md
git commit -m "Create responsive portfolio homepage"
git add projects/python
git commit -m "Add Python project demonstrations"
git add projects/web
git commit -m "Add responsive web design projects"
git add projects/ai docs
git commit -m "Document AI-assisted project and workflow"
```

## Push to GitHub
Create an empty repository on GitHub, then run:
```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/mahesh-github-portfolio.git
git push -u origin main
```

## GitHub Pages
Repository → Settings → Pages → Deploy from a branch → `main` → `/ (root)` → Save.

## Final checks
- Open the deployed site on desktop and mobile.
- Click every navigation and project link.
- Run both Python scripts from their own folders.
- Check spelling, profile links and email address.
- Keep screenshots of actual test runs in `assets/screenshots/`.
- Do not claim a deployment or test is complete until you have performed it.
