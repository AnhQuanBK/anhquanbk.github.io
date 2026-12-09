# Practice tooling and measurement for osu!mania 7K (stable, with lazer and other games as optional tools)

Research date: 2026-12-09. Repository status was read from the GitHub API on that date (`pushed_at` = last push to any branch; "latest release" = GitHub latest release). Statements are labelled **[doc]** for official docs or source code, **[repo]** for a project's own README or metadata, and **[community]** for forum or user opinion.

## 1. Rate changing on stable beyond DT/HT, and lazer's rate options

### Takeaway
On stable, the standard tool for arbitrary rates is FunOrange's osu-trainer. It writes new, rate-changed .osu and audio files into your Songs folder. It still works on the 1.8.0 release from Dec 2023 but has not been updated since. Lazer has a built-in speed slider: DT goes from 1.01x to 2.00x and HT from 0.50x to 0.99x, in 0.01 steps. Only the default 1.5x and 0.75x speeds count as ranked. In osu!mania, both clients keep hit windows in real time when the rate changes, so rated practice keeps the same timing demands in milliseconds.

### Cited Findings
- **osu-trainer (FunOrange)** [repo] is described as "a program that allows you to modify the difficulty of a beatmap very quickly and easily". It generates new maps, which you can find in osu! by searching "osutrainer". It has profiles and hotkeys, so you can make maps without alt-tabbing. Generated maps use a lot of disk space ("333 mp3s * 3MB/mp3 = 1GB"). A Clean Up button deletes them after you delete the maps in osu!. It uses ProcessMemoryDataFinder to detect the current song and LAME for MP3 encoding. — [GitHub README](https://github.com/FunOrange/osu-trainer)
- **osu-trainer maintenance** [repo]: the latest release is **1.8.0 (2023-12-18)**. The last commit is 2023-12-18, "update libraries and fix song detection", and the last push is 2024-07-29. The repo is not archived and has about 451 stars. That means no releases for about 3 years as of Dec 2026, so treat it as unmaintained but usable. — [GitHub releases](https://github.com/FunOrange/osu-trainer/releases/latest), [repo](https://github.com/FunOrange/osu-trainer)
- The osu! wiki Community/Projects page lists osu-trainer as a tool for modifying a beatmap's speed rate and difficulty settings. It also lists "omtrc - osu!mania timerate changer", a mania-specific rate changer. — [osu! wiki: Projects](https://osu.ppy.sh/wiki/en/Projects)
- Other rate changers [repo]:
  - Topovn/osu-mania-rate-changer is a "2016 version of CloudHolic rate changer", last pushed 2023. — [GitHub](https://github.com/Topovn/osu-mania-rate-changer)
  - SHINKU1506/osu-mania-rate-change was pushed in Aug 2026. Its README was not checked. — [GitHub](https://github.com/SHINKU1506/osu-mania-rate-change)
  - Cyanistic/ruso is a cross-platform clone of osu-trainer, last pushed Oct 2023. Its author said they had to add mania support to the parser library themselves. — [GitHub](https://github.com/Cyanistic/ruso)
  - A Rust crate, rosu-rate-changer, also exists. — [lib.rs](https://lib.rs/crates/rosu-rate-changer)
- etterna2osu [repo] converts Etterna/StepMania charts to .osu. It can also generate **rates** with a custom increment, filter rates by MSD, and optionally change audio pitch. It uses MinaCalc v505 (Etterna 0.72.1) and can write the overall MSD or skillset MSD into difficulty names. Last push 2026-03-19. — [GitHub](https://github.com/bobermilk/etterna2osu)
- **Stable mania hit windows under rate mods** [doc]: "Rate-changing mods (Double Time, Half Time, and Nightcore) do not affect hit window durations in osu!mania." — [osu! wiki: osu!mania judgement](https://osu.ppy.sh/wiki/en/Gameplay/Judgement/osu!mania)
- Stable DT is 1.5x and does not raise pitch. Its score multiplier in mania is 1.00x. — [osu! wiki: Double Time](https://osu.ppy.sh/wiki/en/Gameplay/Game_modifier/Double_Time)
- **Lazer speed settings** [doc/source]:
  - `ModDoubleTime`: "Speed increase" from 1.01 to 2.00, Precision 0.01, default 1.5. It has an "Adjust pitch" toggle. The code has `Ranked => SpeedChange.IsDefault`. — [ppy/osu ModDoubleTime.cs](https://github.com/ppy/osu/blob/master/osu.Game/Rulesets/Mods/ModDoubleTime.cs)
  - `ModHalfTime`: from 0.50 to 0.99, Precision 0.01, also with `Ranked => SpeedChange.IsDefault`. — [ppy/osu ModHalfTime.cs](https://github.com/ppy/osu/blob/master/osu.Game/Rulesets/Mods/ModHalfTime.cs)
- **Lazer ranked or leaderboard status** [doc]:
  - "Only the default configuration of customisation options earns performance points, unless noted otherwise." DT and HT are pp-eligible, and "Configuring `Adjust pitch` is allowed".
  - "Scores of all mod combinations appear on leaderboards". So a custom rate such as 1.15x still shows on leaderboards but gives no pp.
  - Lazer scores count toward pp and the profile, but "Lazer scores do not show in stable".
  - Source: [osu! wiki: Lazer feature comparison](https://osu.ppy.sh/wiki/en/Client/Release_stream/Lazer/Feature_comparison)
- **Lazer mania hit windows under rate mods** [source]: `ManiaHitWindows` has a `SpeedMultiplier` "used to compensate for the playback speed… The goal of this multiplier is to keep hit windows independent of track speed." This matches stable. — [ppy/osu ManiaHitWindows.cs](https://github.com/ppy/osu/blob/master/osu.Game.Rulesets.Mania/Scoring/ManiaHitWindows.cs)
- **Mania DT/HT score multipliers** [community/doc]: lazer first gave HT/DT the usual multipliers, but the mania community asked for them to be removed (PR #25958). The mania community treats rate mods as "personal preference". — [osu! forum post](https://osu.ppy.sh/community/forums/posts/9667247)
- **Lazer version** [repo]: latest release 2026.1117.0-lazer (2026-11-17), with commits through 2026-12-09. Actively maintained. — [ppy/osu releases](https://github.com/ppy/osu/releases)
- **Stable vs lazer differences that affect transfer** [doc]:
  - **PERFECT (MAX) window**: on lazer, "The PERFECT judgement hit window scales with OD". On stable it was "a constant ±16 ms regardless of overall difficulty". The Classic mod reverts this.
  - **Hold notes**: on lazer, hold note heads and tails both give judgements (like ScoreV2), and hold ticks are removed.
  - **Scroll speed**: lazer limits extreme scroll speeds.
  - **Input and frame rate**: lazer "polls for input at 1,000 Hz regardless of FPS limiter".
  - **Grades**: lazer SS requires all GREAT or PERFECT. Stable SS uses 100%.
  - **Score cap**: lazer's Standardised scoring caps at 1,000,000.
  - Source: [Lazer feature comparison](https://osu.ppy.sh/wiki/en/Client/Release_stream/Lazer/Feature_comparison)

### Inferences
- osu-trainer outputs are new local beatmaps with a different hash, so stable cannot submit scores on them. They are pure practice. This was not stated explicitly in the sources found. BMS converts are usually unranked anyway, so for converted practice charts score submission is not a real loss.
- Because both clients keep mania hit windows in real time, a 1.1x rate keeps the same millisecond timing demand. Only density and reading speed go up. That makes rates a clean way to overload speed and stamina.
- For a stable main, lazer is good for quick rate testing (0.01 steps, no extra files). But on rice, the OD-scaled PERFECT window means MAX:300 ratios on lazer are not directly comparable to stable. At typical OD 8, the lazer MAX window is narrower than 16 ms only if OD scaling makes it so. The exact lazer formula was not retrieved, so this is a gap. Turning on the **Classic** mod in lazer restores the fixed 16 ms MAX window for closer parity.
- osu-trainer has not been updated in 3 years. If a future stable update breaks its memory reading (song detection), it may stop auto-detecting songs. Keep etterna2osu or a CLI rate changer as fallbacks.

### Gaps
- I did not confirm whether osu-trainer scales OD for mania or keeps the original OD. It is also unclear whether it handles 7K .osu files without issues. The README does not mention mania. A ruso author's note suggests the underlying parser originally lacked mania support. Test this locally.
- omtrc: the repo URL and maintenance status were not found.
- The exact lazer OD-to-PERFECT window formula was not retrieved.
- No source found on input-latency differences between stable and lazer, beyond the 1,000 Hz polling note.
- I did not check whether lazer's fun mods Wind Up, Wind Down and Adaptive Speed exist for mania, or what their ranges are.

## 2. Practice features: lazer and stable

### Takeaway
Lazer has the better practice tooling: replay seeking, mod presets, per-mod settings, in-gameplay settings changes, Difficulty Adjust (OD/HP) and arbitrary rates. Stable has none of these. In stable, practice means retrying, using the editor's test play from a chosen point, and using osu-trainer for rate and OD edits.

### Cited Findings
- On lazer, replay seeking is available (not on stable). Mod presets and per-mod settings are available. Difficulty Adjust (CS/AR/OD/HP) can be used from song select. Settings can be changed during gameplay. Holding Ctrl briefly shows the HUD. — [Lazer feature comparison](https://osu.ppy.sh/wiki/en/Client/Release_stream/Lazer/Feature_comparison)
- Difficulty Adjust has a 0.50x score multiplier in osu!mania. — [osu! wiki: Difficulty Adjust](https://osu.ppy.sh/wiki/Gameplay/Game_modifier/Difficulty_Adjust)
- Lazer's results screen: hover over the performance graph to see "average hit error and unstable rate". This only appears for a score that was just played, spectated or replayed. — [osu! wiki: Unstable rate](https://osu.ppy.sh/wiki/en/Gameplay/Unstable_rate)
- In stable, the 7K xK mod multiplier is 0.90x when converting from 8K/9K, and 0.66x to 0.86x for lower key-count conversions. It is not relevant for native 7K maps. — [osu! wiki: xK](https://osu.ppy.sh/wiki/it/Gameplay/Game_modifier/xK)

### Inferences
- Lazer workflow for a chorus or section drill: load the map in lazer, set DT or HT to a custom speed, then watch the replay and seek to the failure section. Lazer has no stable equivalent for this.
- A stable-only workflow could use osu-trainer to make 0.9x, 1.0x, 1.1x and 1.2x copies, plus the editor's test play from a timestamp for section practice. The editor test-play behaviour was not verified in sources.

### Gaps
- I did not find documentation on a dedicated "practice mode" in lazer (section looping or A-B repeat), or on stable's editor test play (F5/F6 from a timestamp). Status in December 2026 is unverified.
- No source checked on lazer's built-in latency certifier beyond its existence ("built-in latency certifier" at the bottom of settings, per the feature comparison page).

## 3. Measurement: hit error, UR, mean offset, overlays, trackers, skillset ratings

### Takeaway
- **Stable**: shows hit errors in-game with Score meter type set to "Hit error". UR is defined as standard deviation × 10.
- **Lazer**: measures UR in real time regardless of mods (since 2023.1130.0) and shows mean error and UR on the results screen.
- **tosu**: an active memory reader that supports both clients, feeds overlays and gives live pp for all modes.
- **Per-skillset ratings for .osu files**:
  - The most usable 7K option is the community "Sunny" star rating rework (Star-Rating-Rebirth). A 2026 browser extension shows its 7K values on osu! beatmap pages.
  - Etterna MSD only goes through etterna2osu (4K-oriented).

### Cited Findings
- **UR** [doc]: "calculated as the standard deviation of hit errors in milliseconds, multiplied by 10." With rate mods, older behaviour measured errors in beatmap time, so real-world UR was "effectively multiplied by that speed change". People used "converted UR" (UR/1.5 for DT, UR/0.75 for HT). Since lazer 2023.1130.0, "UR is measured using real-world time regardless of the mods used". — [osu! wiki: Unstable rate](https://osu.ppy.sh/wiki/en/Gameplay/Unstable_rate)
- **Stable options** [doc]:
  - Score meter type can be None, Colour or Hit error. Hit error "shows if the player had hit too early or too late", and the meter size can be adjusted.
  - Universal offset is "The offset (in milliseconds) that all beatmaps will use (in addition to the local offset)", with an offset wizard.
  - Source: [osu! wiki: Options](https://osu.ppy.sh/wiki/en/Client/Options)
- **Mania judgement windows** [doc]. Each value is the maximum hit error in ms; the window is about ±0.5 ms:
  - PERFECT (MAX/300g, 320): 16
  - GREAT: 64 − 3×OD
  - GOOD: 97 − 3×OD
  - OK: 127 − 3×OD
  - MEH: 151 − 3×OD
  - MISS: 188 − 3×OD
  - Maps converted from osu!standard use fixed windows instead (GREAT 34 if OD > 4).
  - ScoreV2 changes PERFECT to 24.9 − 1.1×OD for OD ≥ 5.
  - Accuracy weights: 320 and 300 both count 100%, 200 = 66.67%, 100 = 33.33%, 50 = 16.67%.
  - Source: [osu! wiki: osu!mania judgement](https://osu.ppy.sh/wiki/en/Gameplay/Judgement/osu!mania)
- **tosu** [repo]: "osu! Stable and Lazer memory reader and PP counters provider". It is compatible with gosumemory and StreamCompanion overlays and uses rosu-pp for all gamemodes. It has an `/api/calculate/pp` endpoint and an optional in-game overlay (`ENABLE_INGAME_OVERLAY=true`). Its dashboard runs at 127.0.0.1:24050. Latest release v4.26.3 (2026-10-23), last push 2026-11-29. Actively maintained. — [GitHub tosu](https://github.com/tosuapp/tosu)
- **gosumemory** [repo]: last release 1.3.9 and last push 2023-12-18. Effectively superseded by tosu. — [GitHub gosumemory](https://github.com/l3lackShark/gosumemory)
- **osu-tools** [repo]: ppy's "command line tools to get stuff done", including difficulty and pp calculation. It has no GitHub releases, and commits are active (last push 2026-12-08). — [GitHub ppy/osu-tools](https://github.com/ppy/osu-tools)
- **Official mania difficulty code** [repo]: PR #33411, "Implement difficulty evaluators in the osu! mania ruleset", was merged 2025-06-28. This shows ongoing official SR work. The PR content was not reviewed. — [ppy/osu PR #33411](https://github.com/ppy/osu/pull/33411)
- **Sunny rework / Star-Rating-Rebirth** [repo]: a community SR algorithm. `srcalc.exe` or a Python script rates .osu files placed in a folder. Last push 2025-04-15, about 46 stars. — [GitHub sunnyxxy/Star-Rating-Rebirth](https://github.com/sunnyxxy/Star-Rating-Rebirth)
- **mania-sunny-rework-web** [repo]: a Chrome/Edge extension (README in Chinese) for osu! beatmap pages. Last push 2026-08-09, 1 star, a single-developer hobby project. It shows:
  - Sunny Rework SR for 4K/6K/7K/10K
  - a **7K "Auto/Wild" dan estimate**
  - RC/LN dan classification
  - NM/DT/HT pp and a custom rate from 0.01x to 10x
  - judgement-count pp input
  - an HO (all-rice) toggle
  - Source: [GitHub inuiyumegan/mania-sunny-rework-web](https://github.com/inuiyumegan/mania-sunny-rework-web)
- Other community SR proposals [community]:
  - "Yet Another Mania Star Rating Rework" — [forum](https://osu.ppy.sh/community/forums/topics/857315)
  - Derrick97's proposal, which claims current SR inflates spam and underrates tech and jacks — [GitHub](https://github.com/Derrick97/OSU-Mania-Star-Rating)
  - ManiaStarReducer, which targets inflated short-LN patterns — [GitHub](https://github.com/osuripple/ManiaStarReducer)
- **Etterna MSD for osu! files**: no direct .osu-to-MSD calculator was found. etterna2osu runs MinaCalc v505 on Etterna/StepMania charts during conversion. — [GitHub etterna2osu](https://github.com/bobermilk/etterna2osu)
- A 4K dan overlay (danoverlay) classifies charts by skillset. Its changelog mentions "7K Official Support" (v2.1.1). The page warns that the classifier can misfire on hybrid charts. — [danoverlay](https://danoverlay.pages.dev/), [sitemap entry](https://danoverlay.pages.dev/sitemap.xml)
- **Replay analysers** [repo]: the mania replay analysers found are old and inactive: redcray/osuMania_replay_analyzer (2018) and bhonris/osu-mania-replay-analyzer (2017). — [GitHub redcray](https://github.com/redcray/osuMania_replay_analyzer), [GitHub bhonris](https://github.com/bhonris/osu-mania-replay-analyzer)
- danser-go (active, v0.12.1, Oct 2026) is an osu!standard visualiser and replay renderer. It is not mania-focused. — [GitHub danser-go](https://github.com/Wieku/danser-go)

### Inferences
- Suggested logging for each session: map, rate, OD, accuracy, MAX:300 ratio (320s ÷ 300s, from the results screen or tosu), UR, mean error and combo breaks.
  - Use **lazer** UR when comparing across rates, because it is in real time.
  - On **stable**, divide UR by the rate when using DT/HT. For osu-trainer maps, the audio itself is re-timed, so beatmap time is real time and no correction should be needed. This was not verified.
- A consistently non-zero mean error across sessions means the universal offset should be adjusted, not technique.
- For skillset tagging of practice maps, the Sunny-rework extension (7K Wild/Auto dan) is the closest thing to "MSD for 7K". It is a hobby project with an uncertain algorithm, so treat it as a coarse filter, not ground truth.

### Gaps
- Not researched within the call budget: osu!track, osu!daily, osu!stats, osu!Skills or other score-tracking sites. Their status in December 2026 is unknown.
- No current, maintained mania replay analyser (per-column timing, hit-error histograms) was found. Some may exist under names I did not search.
- Whether stable's in-game hit error meter shows UR numerically in mania, or only on hover, was not confirmed. The Unstable rate wiki page does not mention mania specifically.
- Collection Manager was confirmed active (v1.3.0, 2026-09-30, [GitHub](https://github.com/Piotrekol/CollectionManager)), but its feature list was not read.

## 4. Finding practice maps by pattern type

### Takeaway
osu!Collector is active (about 83k users, 18k collections, mode counts per collection), but there is no native 7K or pattern filter visible on the front page. Collection Manager (active, Sep 2026) imports and edits collections in stable. Pattern-specific 7K sourcing is mainly manual: osu! search with key-count and star filters, plus BMS tables and converts. I did not find good sources on dedicated 7K pattern packs.

### Cited Findings
- **osu!Collector** [site] is developed "mainly by FunOrange and mahloola". It has 83,030 users and 18,359 collections, and new collections were uploaded hours before the check. Each collection shows per-mode map counts (osu/taiko/mania/catch). There is an "App" page with paid supporter features, which the page does not detail. No 7K-specific filter was visible on the homepage. — [osucollector.com](https://osucollector.com/)
- **Collection Manager** (Piotrekol) [repo]: "An extensive tool for creating, editing, and exporting of osu! collections". Latest release v1.3.0 (2026-09-30). Active. — [GitHub](https://github.com/Piotrekol/CollectionManager)
- **etterna2osu** can bulk-convert Etterna/StepMania packs with MSD in the difficulty names, which is useful for skillset-labelled packs. Etterna content is predominantly 4K. — [GitHub etterna2osu](https://github.com/bobermilk/etterna2osu)
- **Sunny-rework extension**: adds a 7K dan and RC/LN classification to osu! beatmap pages, which helps screen maps during web browsing. — [GitHub](https://github.com/inuiyumegan/mania-sunny-rework-web)

### Inferences
- A practical pipeline:
  1. Search osu! for 7K ranked or loved maps in the target star band.
  2. Screen them with the Sunny extension (rice vs LN, 7K dan).
  3. Save them into pattern-named collections such as "7K chordjack 5-6*" or "7K stream 5*" with Collection Manager.
  4. Share or import collections through osu!Collector.

### Gaps
- The osu! wiki beatmap search page URL tried returned 404. I could not verify the exact advanced search syntax (e.g. `keys=7`, `stars>5`, `od>=8`) from a source. Verify it on the site itself.
- No verified source for curated **7K** pattern packs, such as the 7K Regular Dan course packs, or for osu!Collector 7K-by-pattern collections. These need a direct search on osu!Collector or the osu! forums.

## 5. Cross-training games: Quaver, Etterna, beatoraja

### Takeaway
Quaver is active (1.7.2.0, July 2026), open-source and on Steam. It supports 7K as one of its two main modes (7K+1 playable but unranked) and has fine-grained rate options, so it is the most relevant alternative 7K game. Etterna is active (v0.75.1, Sep 2026) and is the reference for skillset-rated practice, but its MSD and community are 4K-centred. beatoraja is relevant only as a source of converts.

### Cited Findings
- **Quaver** [repo/site]: "The ultimate community-driven, and open-source competitive rhythm game available on Steam". Latest release 1.7.2.0 (2026-07-04), last push 2026-12-05. The site shows about 945k players and 49k mapsets. — [GitHub Quaver](https://github.com/Quaver/Quaver), [quavergame.com](https://quavergame.com/)
- Quaver has 4K and 7K as its two main modes; 7K+1 maps are playable but not ranked. This is a secondary source (Chinese wiki mirror, not official). — [moegirl](https://zh.moegirl.org.cn/Quaver)
- Quaver v0.14 added half-step slow rates (0.55x, 0.65x, 0.75x…), "as many slower rate modifiers as faster ones". This is an old post, and current behaviour was not checked. — [Quaver blog](https://blog.quavergame.com/quaver-014-update)
- Quaver ranking criteria and process docs: [Criteria](https://quavergame.com/wiki/Ranking/Criteria), [Process](https://quavergame.com/wiki/Ranking/Process)
- **Etterna** [repo]: "Advanced cross-platform rhythm game focused on keyboard play". Latest release v0.75.1 (2026-09-08), last push 2026-11-13. — [GitHub etterna](https://github.com/etternagame/etterna)

### Inferences
- For a stable 7K rice player, Quaver is the only cross-training game with a ranked 7K ecosystem. Its in-game rate modifiers make rate drilling easy without generating files. Its timing windows and scoring differ from stable (not verified here), so compare only within Quaver.
- Etterna can be used for skillset-tagged practice mainly through etterna2osu conversions. Its native 7K support and rating were not verified.

### Gaps
- Not verified: Quaver's in-game rate range and steps today, its 7K difficulty rating system, its judgement windows versus osu!mania, and whether it can import osu!mania maps directly.
- Etterna's 7K keymode support and whether MSD applies to 7K were not verified within the call budget.

## 6. Input and hardware relevant to timing

### Takeaway
Officially documented settings:
- **Stable frame limiter**: Optimal (8× refresh rate, capped at 960 fps) is the default. Unlimited is "not recommended".
- **Offset**: universal offset plus offset wizard, with per-map local offset added on top.
- **Mania scroll options**: BPM-scaled scroll and per-beatmap scroll memory, both off by default.
- **Lazer input**: polls input at 1,000 Hz regardless of FPS.

Keyboard specifics (polling rate, NKRO for 7-key chords, switches) were not covered by sources gathered here.

### Cited Findings
- Stable frame limiter options [doc]:
  - VSync: refresh rate
  - Power Saving: 2× refresh rate
  - Optimal: 8× refresh rate, capped at 960 fps; the default
  - Unlimited: gameplay only, "not recommended" because of stutters
  - Source: [osu! wiki: Options](https://osu.ppy.sh/wiki/en/Client/Options)
- Stable "Scale osu!mania scroll speed with BPM" and "Remember osu!mania scroll speed per-beatmap" are both disabled by default. In other words, the default is fixed scroll speed. — [osu! wiki: Options](https://osu.ppy.sh/wiki/en/Client/Options)
- Stable universal offset is added to the local (per-map) offset, and there is an offset wizard. — [osu! wiki: Options](https://osu.ppy.sh/wiki/en/Client/Options)
- Lazer "polls for input at 1,000 Hz regardless of FPS limiter". The page says "Above a certain threshold there is no reason to run at higher frame rates" and points to a built-in "latency certifier". — [Lazer feature comparison](https://osu.ppy.sh/wiki/en/Client/Release_stream/Lazer/Feature_comparison)

### Inferences
- In stable, keep fixed scroll (BPM scaling off) for rice, so reading speed stays constant between maps and rates. Note that osu-trainer rate maps change the BPM. With fixed scroll this does not change the on-screen note speed, which is a reason to keep BPM scaling off.
- Calibrate universal offset from the average hit error on several consistent rice maps, not from the offset wizard alone. Re-check after any change to the audio device or output mode.

### Gaps
- No sources gathered on keyboard polling rate, NKRO or anti-ghosting for 7-key chords (S D F Space J K L), switch choice, or stable's audio latency settings (e.g. ASIO/WASAPI on newer stable builds). These need separate research.
- I did not verify how lazer displays scroll speed (ms-based) or the community convention for fixed vs BPM-scaled scroll in 7K.
