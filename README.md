# Starry, Starry Night Quiz

Mobile-friendly practice quiz for the Georgia Science Olympiad 2026 **Starry, Starry Night** event
(elementary, Solar System year). 214 multiple-choice questions in eight categories: Constellations,
Stars & Deep-Sky, Celestial Sphere, Earth/Moon & Sun, Planets, Small Bodies & Dwarf Planets, Moons,
and Space Missions. Same sessions, progress bar, streaks and results screen as the Backyard Biologist quiz.

## Run locally
```bash
cd StarryStarryNight && python3 -m http.server 8000   # then open http://localhost:8000
```

## Publish with GitHub Pages
Repo Settings > Pages > Deploy from a branch > `main` / root, then open
`https://<user>.github.io/<repo>/`. Progress uses its own storage keys (`ssnquiz.*`).

## Where the content came from
- **Study reference deck:** a local PowerPoint (not in this repo) with photos of the student's cue cards, a fact-check
  panel for each, and gap slides for anything on the official list the cards did not cover.
- **Official scope:** Science Olympiad, Inc. 2026 Starry, Starry Night (Solar System) elementary rules:
  16 constellations with their stars/deep-sky objects, celestial sphere terms, seasons, moon phases, eclipses,
  planets, small bodies, dwarf planets, listed moons, outer solar system, and space missions.
  Georgia's own event page could not be fetched; Georgia ESO states it follows the national elementary manual,
  but confirm any Georgia-specific changes with the coordinators.
- **Questions:** `tools/core_questions.py` (constellations, stars, celestial sphere; source `cards`, checked against the
  rules) and `data/research_*.json` (researched questions, each with a source URL). Correct answer is listed first and
  the app shuffles. `tools/choice_patches.py` rewrites a few distractors for length balance.
  Rebuild with `python3 tools/build_questions.py`.

## Review before relying on it
These were not reviewed by a person yet. Things worth a quick look: constellation/star facts in
`core_questions.py` (written from general astronomy knowledge, not individually sourced); some researched URLs were
seen only in search results; time-sensitive facts (Saturn moon count, Europa Clipper, Artemis II, Parker Solar Probe)
carry dates in their explanations.
