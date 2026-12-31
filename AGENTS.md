# AGENTS.md

Guidance for AI coding agents working in this repository.

## About this repo

Course materials for CS 213, AI Programming 2, at Lane Community College. The site is published with GitHub Pages from the `docs/` folder and built with Jekyll (`jekyll-theme-primer`, kramdown).

- Edit the `.md` files in `docs/`. The `.html` files are generated at build time and are not stored in the repo.
- Relative links between `.md` pages are converted to `.html` links automatically. Keep links relative.
- The home page, `docs/index.html`, is plain HTML with no front matter. It does not use the layout or breadcrumb navigation.

## Key files

| File | Purpose |
|---|---|
| `docs/CS213_Syllabus.md` | Course syllabus. Dates, CRNs, and office hours change each term. |
| `docs/_config.yml` | Site title, description, theme, kramdown settings, and `breadcrumb_names`. |
| `docs/_layouts/default.html` | Page layout with breadcrumb navigation. Copy of the theme's layout; change it with care. |
| `docs/_includes/head-custom.html` | Added to every page's `<head>`: TOC script, link icons, Mermaid rendering. |
| `lychee.toml`, `.lycheeignore` | Link checker settings. |

## Conventions

- Keep Markdown compatible with GFM input, as configured in `docs/_config.yml`.
- Preserve existing front matter. A page with front matter is rendered through the layout; a page without it is not.
- Don't commit generated output such as `_site/` or `.html` copies of `.md` pages.
- Don't change `docs/_config.yml` `title`/`description` without asking. They currently refer to CS 212 while the syllabus is for CS 213.

## Checks

- `.github/workflows/link-check.yaml` builds `docs/` with the GitHub Pages builder and runs lychee on the output. It runs on pushes to `main` and pull requests that touch `docs/`, plus weekly. `lychee.toml` and `.lycheeignore` configure lychee. Before adding a link, confirm it resolves.
- To preview locally, build `docs/` with Jekyll if it is installed. GitHub Pages builds the site when changes reach `main`.

## Git

- Do all work on `main`. This project has only one developer, so don't create or suggest feature branches.
- Commit only when asked. Write commit messages that say what changed and why, in the imperative mood.
- Never commit secrets or `.DS_Store` files.
