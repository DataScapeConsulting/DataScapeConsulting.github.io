# Kavexis website

Quarto source for the Kavexis website (formerly DataScape): AI consulting, GeoAI, R training, tutorials and a blog.

## What's inside

```
_quarto.yml                 site settings, navbar, footer, theme
assets/kavexis.scss         brand theme (navy and off-white from the keystone logo, Inter + IBM Plex Sans)
assets/img/                 Kavexis logo, navbar mark, favicons and social card (favicon.ico sits at the root)
index.qmd                   home page
consulting.qmd              consulting services
urban-graphs.qmd            urban graph analytics offer
city-graphs.qmd             city graph datasets, with the free Polokwane sample
graph-builder.qmd           city graph builder service (early access)
training/spatial-graphs.qmd paid Spatial graphs in R workshop
assets/data/                downloadable sample data (city graph sample ZIP)
training/index.qmd          training overview
training/r-intermediate/    free course: 4 modules + course home (CC BY-SA 4.0)
training/spatial-r/         free course: spatial data in R with sf, 4 modules + course home (CC BY-SA 4.0)
tutorials/                  tutorial listing + 3 tutorials (cell-site KPIs, property-roll joins, reshaping KPI exports)
blog/                       blog listing + a sample post
about.qmd, contact.qmd, 404.qmd
.github/workflows/publish.yml   GitHub Actions workflow that publishes to GitHub Pages
_freeze/                    saved results of the R code (commit this folder)
TODO.md                     the details still to fill in (kept out of git by .gitignore)
```

## Preview and render on your laptop

You need [Quarto](https://quarto.org/docs/get-started/) (1.6 or newer) and R with these packages:

```r
install.packages(c("rmarkdown", "knitr", "dplyr", "tidyr", "ggplot2", "sf", "units", "scales"))
```

Then, in this folder:

```bash
quarto preview     # live preview in your browser, reloads as you edit
quarto render      # builds the whole site into _site/
```

## Add a blog post or tutorial

Make a new folder with an `index.qmd`, for example `blog/my-new-post/index.qmd`:

```yaml
---
title: "My new post"
description: "One sentence that says what the reader will get."
date: "2027-01-15"
author: "Kavexis"
categories: [R, GeoAI]
image: thumbnail.png   # optional
---
```

It appears on the blog page, the home page and the RSS feed automatically. Put tutorials in `tutorials/` the same way.

## Publish from the GitHub organisation

The site is meant to stand on its own as Kavexis, so publish it from a GitHub organisation rather than a personal account.

### 1. Set up the organisation (once)

1. Create a free organisation on GitHub named for the firm.
2. In the organisation's **People** page, set your own membership to **Private**.
3. Set the git identity for this folder to a DataScape name and email, so commits don't carry a personal name:

   ```bash
   git config user.name  "DataScape"
   git config user.email "DataScapeConsulting@protonmail.com"
   ```

### 2. Choose how the site is hosted

**Option A: public repo + GitHub Pages (free).**
Create a public repo in the organisation named `<org>.github.io`; the site is then served at `https://<org>.github.io/`. Set `site-url` in `_quarto.yml` to that address, push to `main`, and the workflow in `.github/workflows/publish.yml` builds the site into a `gh-pages` branch. Then in **Settings > Pages** choose **Deploy from a branch**, `gh-pages`, `/ (root)`.
Note: a public repo's Activity page records which signed-in GitHub account pushed each change.

**Option B: private repo + a static host (free).**
Keep the repo private in the organisation and connect it to a static host such as Cloudflare Pages or Netlify (build command `quarto render`, output folder `_site`, or upload the rendered `_site` folder). Nothing about the repo is public, and you'd normally use your own domain.

### Keep the frozen R results up to date

The workflow doesn't run R. Whenever you change R code in a page, run `quarto render` locally and commit the updated `_freeze/` folder.

### Custom domain

To use your own domain, add a `CNAME` file with the domain to the project, list it under `project: resources:` in `_quarto.yml`, set the domain in the host's settings, and point your DNS at the host. Turn on WHOIS privacy when you register the domain.

## Credits and licences

- Site content © Kavexis.
- The intermediate R course is adapted from the topics of Bastián Olea Herrera's Spanish tutorial [*Herramientas básicas para programar con R*](https://bastianolea.rbind.io/blog/r_introduccion/r_intermedio/) (CC BY-SA 4.0), rewritten in English with new examples. The course is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- Design ideas drawn from [cararthompson.com](https://www.cararthompson.com/) and [ivelasq.rbind.io](https://ivelasq.rbind.io/).
