# Lazy ASO skill

One App Store Optimization skill for Claude Code, Cursor, Codex and any agent that reads `SKILL.md`. It's built on measured data, not ASO folklore.

We followed **82,926 new apps across 350,712 App Store searches in 87 countries** and measured what got them into the top 10. Much of the standard advice didn't hold up:

| Common advice | What we measured |
|---|---|
| Title `Brand: Keyword` | Ranks like no keyword: **3.5%** of new apps in the top 3, against **9.1%** with the search first and **15.2%** with the name exactly the search |
| Target keywords where the top 10 is weak | **6%** in the top 3. Searches still free as a name: **43%** |
| You need ratings to rank | **67%** of new apps in a top 10 had under 10 ratings |
| Start with the biggest markets | Start where the name is free. English (U.K.) is read in **172 of 175** storefronts |
| More screenshots help rank | 3–4 screenshots: 12% top 3; 9+: 8% |

```
npx skills add dyuven123/lazy-aso-skills
```

Or as a Claude Code plugin:

```
/plugin marketplace add dyuven123/lazy-aso-skills
/plugin install lazy-aso-skills@lazy-aso-skills
```

## What to ask

- *"What should I call this app in the US and Germany?"*
- *"Which keywords can my new app actually rank for? Write the title, subtitle and keyword field."*
- *"Which countries and localizations should I add?"*
- *"Audit my app's ASO."*
- *"Should I build a habit tracker?"*
- *"Which of my apps should I focus on?"*

## How it works

[`SKILL.md`](skills/aso/SKILL.md) holds the rules and routes each task to a reference: [naming](skills/aso/references/naming.md), [keyword doors](skills/aso/references/keyword-doors.md), [listing](skills/aso/references/listing.md), [localization](skills/aso/references/localization.md), [niche check](skills/aso/references/niche-check.md), [portfolio](skills/aso/references/portfolio.md).

On its own, it checks live App Store results with two scripts. They use Apple's public iTunes Search API: no key, no signup, Python 3 only.

```
python3 skills/aso/scripts/niche_scan.py "habit tracker" --country us --feature widget
```

```json
{ "starts_with_search_top25": 4, "entered_last_12_months": 13, "of_them_over_100_ratings": 1, "feature_counts": { "widget": 23 } }
```

A widget isn't a difference in that niche: 23 of 47 apps already mention one.

## API key (optional)

A free key adds Apple's official search demand and the measured top-10 chance to the scripts: get one at [lazyaso.com/key](https://lazyaso.com/key). It allows 20 requests a day.

```
export LAZY_ASO_KEY=...
python3 skills/aso/scripts/lazy_aso_api.py keyword "sky map" --country us
```

`npx skills` needs Node 22+.

With [Lazy ASO](https://lazyaso.com/?ref=github-skills) connected, the same skill adds Apple's official search demand in 87 countries, a measured top-10 chance for every free name, daily ranks, and upload to App Store Connect after your yes.

## Research

- [New app names: what gets a new app into the top 10](https://lazyaso.com/research/new-app-names)
- [The ultimate ASO guide for indie developers](https://lazyaso.com/guides/ultimate-aso-guide)

## License

MIT
