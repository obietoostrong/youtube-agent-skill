# Daily Short pipeline (for the scheduled task)

Goal: one new vertical Short per day for Stronger Daily (YouTube @strongerdaily9, TikTok @strongdaily9). Informative, factual, funny. 20-30 seconds.

## Steps
1. Pick ONE topic from the backlog below that is not in COVERED. Prefer a claim you can verify from a paper abstract (PubMed or the journal page) with WebSearch. If you cannot find a real source, pick another topic. Never state a health claim you did not find a source for. Say "abstract/summary only" if that is all you read.
2. Write `anim/script_dYYYYMMDD.py` like `script_d1.py`: SCENES list, each `dict(id=..., data=..., lines=[...])`. Use only these generic scene ids: `g_title` (data: title,size,big,bigsize,bigcolor), `g_card` (data: title,cite[3 lines],stats[[number,label]]), `g_bullets` (data: title,items[3]), `g_verdict` (data: title,stamp[1-2 lines],color), and end on the verdict (no separate cta scene). The first line must be the hook, a claim or question that is on screen from frame 0. `*word*` marks gold keywords. Add SOURCES keyed by scene id. Include "not medical advice" once.
3. Render: `cd anim && VW=1080 VH=1920 ENGINE=engine_short.html /opt/kokoro/v/bin/python build_anim.py script_dYYYYMMDD OUT_DIR [stills 3,8,14,20]`. First run with stills and LOOK at them (Read the PNGs) before the full render. Fix overlaps. If /opt/kokoro is missing the setup script did not run: say so.
4. Deliver with SendUserFile (the mp4), then in the final message give: title, YouTube description (with source link and 3-4 hashtags), TikTok caption (3-5 hashtags), and the best post times in US Eastern (YouTube ~5 PM, TikTok ~8 PM). State what you verified and what you could not.
5. Git pushes are blocked for scheduled sessions (403). Do not retry them.

## Retention lessons (from the protein Short, YouTube Studio, Dec 7)
- Viewers held ~100% for the first ~6 s (the on-screen hook works), then dropped when the line explaining the study began, and fell again right when the standalone CTA scene started (~0:21 of 26 s).
- So: give the PAYOFF (the answer) within the first 5 seconds, then the source in one short line. No slow study-description lines before the payoff.
- Fold the follow ask into the verdict scene's last line. Do NOT add a separate `cta` scene; end right after the verdict.
- Target 15-22 seconds total, not 30-36.

## COVERED
stretching before workouts, cold plunge after lifting, no motivation habits, can't sleep room, always tired exercise, protein timing (long + 3 Shorts), creatine loading, muscle soreness, how many sets per week for growth, training to failure.

## BACKLOG
creatine and hair loss, does lifting stunt growth, does muscle turn to fat, rest between sets, is cardio killing gains, morning vs evening training, do you need to train to failure, walking steps and health, does fasted cardio burn more fat, do BCAAs matter if you eat enough protein, how long to see results, does sweating mean fat loss, are cheat days useful, does age stop muscle building.
