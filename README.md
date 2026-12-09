# Lazy ASO skills

App Store skills for Claude Code, Cursor, Codex and any agent that reads `SKILL.md`, built on measured data instead of generic advice.

We followed **82,926 new apps across 350,712 App Store searches in 87 countries** and checked what got them into the top 10. Some popular advice didn't hold up:

- **"Brand: keyword" titles rank like no keyword at all.** 3.5% of new apps reach the top 3 that way, against 9.1% when the search comes first and 2.9% with no keyword.
- **"Find keywords where the top 10 is weak" didn't help.** New apps reached the top 3 there 6% of the time, against 12% on searches already crowded with apps named after them. What mattered was whether the search was still free as a name: 43%.
- **Ratings aren't the gate.** 67% of new apps in a top 10 had fewer than 10 ratings.

```
npx skills add dyuven123/lazy-aso-skills
```

Or as a Claude Code plugin:

```
/plugin marketplace add dyuven123/lazy-aso-skills
/plugin install lazy-aso-skills@lazy-aso-skills
```

## Skills

| Skill | Ask your agent | What it does |
|---|---|---|
| [app-name-check](skills/app-name-check) | "What should I call this app in the US and Germany?" | Reads your project, finds searches that fit, checks them against live App Store results, writes the name, subtitle and keywords |
| [app-store-keyword-doors](skills/app-store-keyword-doors) | "Which keywords can my new app actually rank for?" | Demand and winnability in one table; marks each search as a door, narrow or wall |
| [app-niche-check](skills/app-niche-check) | "Should I build a habit tracker?" | Five gates before you write code: banned categories, demand, a free name, a real difference, whether newcomers survive |
| [app-kill-or-grow](skills/app-kill-or-grow) | "Which of my apps should I focus on?" | Grow, fix or leave each app, from three numbers: real positions, installs, trials |

The scripts use Apple's public iTunes Search API. No key, no signup, no dependencies beyond Python 3:

```
python3 skills/app-niche-check/scripts/niche_scan.py "habit tracker" --country us --feature widget
```

```json
{ "starts_with_search_top25": 4, "entered_last_12_months": 13, "of_them_over_100_ratings": 1, "feature_counts": { "widget": 23 } }
```

A widget isn't a difference in that niche: 23 of 47 apps already mention one.

## Research

- [New app names: what gets a new app into the top 10](https://lazyaso.com/research/new-app-names)
- [The ultimate ASO guide for indie developers](https://lazyaso.com/guides/ultimate-aso-guide)

## Want the demand numbers too?

The public API shows who is already there, not how many people search. [Lazy ASO](https://lazyaso.com/?ref=github-skills) is a Mac app that gives your AI Apple's official search lists in 87 countries, every free name with a measured top-10 chance, daily rank checks and upload to App Store Connect.

## License

MIT
