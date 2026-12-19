---
title: Documenting Guide
---

# Documenting Guide

Write only useful task guides for users and practical setup pages for contributors.
Put user workflows in **Guides**, feature reference in **Wiki**, and contributor
workflows in **Development**.

The site is built with [VitePress](https://vitepress.dev/) from the Markdown in
`docs/`. The built site is not committed; GitHub Actions builds and publishes it.

## Setup

Install [Node.js](https://nodejs.org/) 22 or newer, then from the repository root:

```sh
cd docs
npm install
```

## Choose and Edit a Page

First update an existing guide if it covers the workflow. Add a page only for
a distinct user task, feature reference, or contributor workflow. Pages live in
`docs/guides/`, `docs/wiki/` and `docs/development/`; `docs/index.md` is the landing page.

```markdown
---
title: My Page
---

# My Page

Content here.
```

New pages are **not** added to the navigation automatically. Add them to the
`sidebar` (and, for a new section, the `nav`) in `docs/.vitepress/config.mts`.

- File names are lowercase with dashes; `style-guide.md` becomes `/development/style-guide`.
- Link to other pages with a relative path and no extension, like `[Style Guide](./style-guide)`
  or `[Installation](../guides/installation)`.
- Images go in `docs/public/img/` and are used as `/img/name.png`.
- Keep pages short. A guide should list prerequisites, give numbered steps and say what success looks like.

VitePress supports extras such as `::: tip` containers; see its
[Markdown reference](https://vitepress.dev/guide/markdown).

## Author Variables

Use double braces in Markdown or frontmatter, for example `\{\{blender_min}}` or
`[Download AetherBlend](\{\{latest_release_zip}})`. They are replaced when the
site is built, including the hero buttons on `docs/index.md`.

| Variable | Value |
|----------|-------|
| `\{\{blender_min}}` | Minimum Blender version from the add-on manifest (major.minor) |
| `\{\{ab_version}}` | AetherBlend version from the add-on manifest |
| `\{\{ab_github}}` | AetherBlend GitHub project URL |
| `\{\{latest_release_repo}}` | AetherBlend drag-and-drop install URL |
| `\{\{latest_release_zip}}` | AetherBlend plain ZIP download URL |
| `\{\{meddle_version}}` | Meddle Tools release version |
| `\{\{meddle_github}}` | Meddle Tools GitHub project URL |
| `\{\{meddle_latest_repo}}` | Meddle Tools drag-and-drop install URL |
| `\{\{meddle_latest_zip}}` | Meddle Tools plain ZIP download URL |
| `\{\{ffgear_version}}` | FFGear release version |
| `\{\{ffgear_github}}` | FFGear GitHub project URL |
| `\{\{ffgear_latest_repo}}` | FFGear drag-and-drop install URL |
| `\{\{ffgear_latest_zip}}` | FFGear plain ZIP download URL |

Release values come from the shared Blender repository's newest release
compatible with AetherBlend's minimum Blender version, not an independent
GitHub "latest" lookup. `*_repo` links add the repository and Blender-version
parameters to the ZIP URL; they are not repository JSON URLs. `meddle_*` means
the **Meddle Tools Blender add-on**, not the Meddle game plugin.

The values are loaded in `docs/.vitepress/facts.mts`. To show placeholder syntax
literally in text or inline code, prefix each opening brace with a backslash.
Don't use placeholders inside fenced code blocks.

## Preview and Build

From the `docs` folder:

```sh
npm run dev      # live preview, usually http://localhost:5173
npm run build    # writes the site to docs/.vitepress/dist
npm run preview  # serves the built site
```

If the release metadata can't be fetched, the preview still starts and download
links point to `#`; `build` stops with an error instead.

## Publishing

`.github/workflows/update-docs.yml` builds and deploys the site to GitHub Pages
when docs change on `main`, after a release, and daily to pick up new Meddle Tools
and FFGear releases.
