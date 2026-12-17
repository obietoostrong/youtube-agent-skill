# Daily Short pipeline (for the scheduled task)

Goal: one new vertical Short per day for Stronger Daily (YouTube @strongerdaily9, TikTok @strongdaily9). Informative, factual, funny. 20-30 seconds.

## Steps
1. Pick ONE topic from the backlog below that is not in COVERED. Prefer a claim you can verify from a paper abstract (PubMed or the journal page) with WebSearch. If you cannot find a real source, pick another topic. Never state a health claim you did not find a source for. Say "abstract/summary only" if that is all you read.
2. Write `anim/script_dYYYYMMDD.py` like `script_d1.py`: SCENES list, each `dict(id=..., data=..., lines=[...])`. Use only these generic scene ids: `g_title` (data: title,size,big,bigsize,bigcolor), `g_card` (data: title,cite[3 lines],stats[[number,label]]), `g_bullets` (data: title,items[3]), `g_verdict` (data: title,stamp[1-2 lines],color), and end on the verdict (no separate cta scene). The first line must be the hook, a claim or question that is on screen from frame 0. `*word*` marks gold keywords. Add SOURCES keyed by scene id. Include "not medical advice" once.
3. Render: `cd anim && VW=1080 VH=1920 ENGINE=engine_short.html /opt/kokoro/v/bin/python build_anim.py script_dYYYYMMDD OUT_DIR [stills 3,8,14,20]`. First run with stills and LOOK at them (Read the PNGs) before the full render. Fix overlaps. If /opt/kokoro is missing the setup script did not run: say so.
4. Deliver with SendUserFile (the mp4), then in the final message give: title, YouTube description (with source link and 3-4 hashtags), TikTok caption (3-5 hashtags), and the best post times in US Eastern (YouTube ~5 PM, TikTok ~8 PM). State what you verified and what you could not.
5. Also paste the full script file (script_d....py) in your final message so it can be recovered; the container is lost afterwards.
6. Git pushes are blocked for scheduled sessions (403). Do not retry them.

## PRIORITY: monetization (set Dec 9)
Goal is earning as fast as the platforms honestly allow. That means: (1) subscriber/follower growth first (YPP needs subscribers; TikTok programs need followers), (2) every video ends by naming the series and asking for the follow in one line, (3) avoid the "template / mass-produced" look, since YouTube's inauthentic-content policy can remove monetization for the whole channel: vary the hook style, scene layout and angle across days, and add a genuine takeaway the viewer can use, (4) never claim earnings, never promise results, never buy followers or use engagement tricks.

## Channel safety checklist (YouTube monetization)
- Every YouTube description says: "Narration is AI-generated. Animation is original." and keeps the source link and the not-medical-advice line.
- Remind the owner to answer YouTube's altered/synthetic content question honestly at upload.
- Health claims: only what a real source supports, phrased as "linked to"/"found", never cure, treatment, diagnosis or guaranteed-result language, no advice to stop medication.
- Never reuse or reupload the same video under a new title (duplicates risk the reused/inauthentic content policy).
- Never copy another channel's script, title or footage.

## FORMAT MIX (set Dec 13: myth-only videos did not trend)
Our winners-by-pattern from the niche scan were outcome hooks ("what happens if you do X every day"), not myth checks. Alternate days between:
A) OUTCOME: "What happens if you [simple habit]?" answered by a real study (big number on screen, e.g. 10-20% lower risk). Say "linked to", never "causes".
B) MYTH: "[Belief]? Not so fast" with the verdict stamp.
Outcome ideas: walk daily, lift 1 hour a week (done), sleep 7-9 hours, drink water before meals, add 10 minutes of stairs, cut sitting, protein at breakfast. The verdict scene now shows a SUBSCRIBE button: keep the spoken follow ask short.

## Retention lessons (from the protein Short, YouTube Studio, Dec 7)
- Viewers held ~100% for the first ~6 s (the on-screen hook works), then dropped when the line explaining the study began, and fell again right when the standalone CTA scene started (~0:21 of 26 s).
- So: give the PAYOFF (the answer) within the first 5 seconds, then the source in one short line. No slow study-description lines before the payoff.
- Fold the follow ask into the verdict scene's last line. Do NOT add a separate `cta` scene; end right after the verdict.
- Target 15-22 seconds total, not 30-36.

## COVERED
stretching before workouts, cold plunge after lifting, no motivation habits, can't sleep room, always tired exercise, protein timing (long + 3 Shorts), creatine loading, muscle soreness, how many sets per week for growth, training to failure, 10,000 steps, coffee before a workout, fasted cardio, alcohol and muscle gain, lifting one hour a week (outcome format).

## Topic rules (set Dec 9 after views fell on gym-jargon topics)
- Pick BROAD topics a casual viewer feels personally: sleep, soreness, steps, weight loss, coffee, rest days, "will lifting make me bulky". Avoid gym jargon in the hook (sets, failure, loading, hypertrophy, RIR).
- The hook is the viewer's problem or a belief they hold, in plain words, e.g. "Sore after every workout?" or "Walk 10,000 steps or it doesn't count?".
- Broad topics so far did best (protein 845, motivation 556, tired 439, sleep 435) vs jargon topics (creatine 191, sets 50, failure 22). This is a hypothesis, not proven: judge each video only after 48 hours.

## DATA (Dec 17, owner's Studio, views in first 1d22h, last 10 Shorts)
10,000 steps 917; protein window 844; always tired 439; creatine loading 191; one night no sleep 80; sets 51; fasted cardio 28; alcohol 27; failure 25; women bulky 24 (not ours).
Rule: pick EVERYDAY-HABIT topics with a number people already know (steps, protein grams, hours of sleep, water, coffee, sitting). Avoid training jargon (sets, failure, fasted, alcohol gains). Small sample, keep testing.

## BACKLOG (broad, verify every claim from a real source first)
Is 10,000 steps a myth, does coffee before a workout help, does fasted cardio burn more fat, does lifting make women bulky, do you need rest days, morning vs evening workouts, does alcohol hurt muscle gain, does sweating mean fat loss, are cheat days useful, how long until you see results, does muscle turn into fat, is sitting all day undoing your workout, is breakfast the most important meal, how much sleep do you need to recover, do you really need to warm up, does age stop muscle building, does creatine make you bald (only with a real source).
