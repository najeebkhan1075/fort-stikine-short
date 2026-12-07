# Fort Stikine — build notes (Queue 2 #9, GitHub after Eastland)

## Verified facts (see SCRIPT.md for sources)
- SS Fort Stikine, 7,142 GRT British freighter built 1942 Prince Rupert;
  Birkenhead 24 Feb 1944 via Gibraltar/Port Said/Karachi, arrived Bombay
  (Mumbai) 12 Apr 1944, berthed Victoria Dock awaiting unloading.
- ~1,395 tons explosives incl. 238 tons sensitive "A" explosives,
  torpedoes, mines, shells, Spitfires, timber, scrap iron, and gold
  bullion in 31 wooden crates (4 bars each; bar weight accounts differ,
  script avoids it).
- Karachi: ~8,700 cotton bales + lubricating oil barrels loaded into the
  same ship; Captain Alexander James Naismith protested. Cotton smoulders.
- 14 Apr 1944 afternoon smoke/fire in No. 2 hold (inquiry: cotton bales
  probably the seat); firefighters fought hours; first explosion ~4:07pm,
  second ~30 min later; burning cotton/oil/debris rained over docks/homes,
  ~2 sq km ablaze.
- Deaths estimated 800-1,300 (official 740), thousands injured, 66-71
  firemen killed, 13 ships lost, 27 vessels sunk/damaged, ~80,000 homeless.
  Fires 3 days to control; 8,000 men, 7 months, ~500,000 tons debris.
  Government accepted responsibility, paid compensation.
- Gold bars flung far (one ~a mile); almost all recovered; dredging found
  intact bars as late as Feb 2011, returned to government.
- Sensitive handling: no jokes about deaths, no bodies, explosion distant
  golden, toll over memorial wreath, lightness only cotton/matches analogy.

## Build
- Template: eastland-short (team's own code), renamed fortstikine.
- Script 229 words, 18 sentences. Voice avocado_v2:vdc_3756 speed 135,
  66.269 s, 3.46 words/s. TOTAL 1988 frames, 30 fps, 10 shots
  (shots.json). Composition FortStikineShort.
- Audio mix.wav 66.269 s, -14.0 LUFS, true peak -1.2 dBTP,
  music +3 dB / SFX -6 dB. Explosion anchor 34.6 s.
- tsc clean. Stills inspected frames 80,230,370,560,790,1050,1200,1450,
  1700,1900 (out/stills/y_*); fire/smoke/steam scales reduced after first
  pass, analogy bookcase scaled 0.58 with cream cotton-coloured books.
- 2K test: 5 frames at scale 1.3333 (out/stills/z2k_*), verify 1440x2560.

## Render (GitHub, after Eastland)
- Workflow: ~/workspace/fort-stikine-workflow-render.yml — 20 ranges
  covering frames 0-1987 (8x100 + 12x99 = 1988), frames-XX backups,
  image2 -framerate 30 before -i, per-range count check, numpy+pillow QA
  (failure fails job), artifact fort-stikine-final, no -shortest.
- Parent: push repo najeebkhan1075/fort-stikine-short (execution-risk),
  add workflow via GitHub web UI (CLI token lacks workflow scope),
  trigger fresh run, assign watchman.
- On finish: verify EXACTLY 1988 frames, 1440x2560, 30 fps, ending,
  blackdetect; save out/fort-stikine/video.mp4; GitHub Release v1.0;
  curl-verify; numbered delivery; Drive upload "3D 2k shorts"
  (jibooooo1075@gmail.com) number+name; title/hashtags file; start next
  queued story (Richard Montgomery) on GitHub immediately.
