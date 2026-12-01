"""Episode 1 content. Every claim here was checked against a search result (see SOURCES in episode notes)."""

CITE_BEHM = "Behm et al., 2016 · Applied Physiology, Nutrition, and Metabolism"
CITE_COCHRANE = "Herbert, de Noronha & Kamper · Cochrane Review"
CITE_SOLIGARD = "Soligard et al., 2008 · BMJ"

SCENES = {
    "hook": dict(
        kicker="MYTH CHECK", headline="STRETCH BEFORE YOU LIFT?", pose="toe_touch", hl=["thigh_R", "thigh_L"],
        lines=[
            "You stretch before every workout because someone told you it prevents injury.",
            "When researchers went looking for proof, they didn't find much.",
            "And one popular kind of stretch may leave you a little weaker.",
        ]),
    "rule": dict(
        kicker="THE RULE", headline="Touch your toes. Hold it. Stay safe.", pose="toe_touch", hl=[],
        lines=[
            "Touch your toes, hold it for thirty seconds, and you'll stay injury free.",
            "It's gym law. So let's test it.",
        ]),
    "injury": dict(
        kicker="INJURY", headline="No clear effect", pose="leg_swing", hl=["thigh_L"],
        card=[CITE_BEHM, "Review of static, dynamic and PNF stretching"],
        lines=[
            "A major 2016 review pulled together the research on stretching, performance and injury.",
            "Its finding on injury: static stretching and PNF stretching showed no clear effect on injury rates.",
            "For dynamic stretching, the review found no injury data at all.",
            "That doesn't prove stretching is useless. It means the proof isn't there.",
        ]),
    "strength": dict(
        kicker="PERFORMANCE", headline="Hold too long, lose power", pose="squat", hl=["thigh_L", "thigh_R"],
        card=[CITE_BEHM, "Static and PNF: small to moderate drop right after", "Dynamic: small gains"],
        lines=[
            "Same review, different question: what happens to performance right after you stretch?",
            "Static and PNF stretching were linked to small to moderate drops in performance, straight afterward.",
            "The drop was bigger when a single stretch was held for a minute or longer.",
            "Dynamic stretching, the moving kind, showed small gains instead.",
        ]),
    "soreness": dict(
        kicker="SORENESS", headline="Next-day soreness?", pose="stand", hl=[],
        card=[CITE_COCHRANE, "Stretching to prevent or reduce muscle soreness after exercise"],
        lines=[
            "What about the soreness the next day?",
            "A Cochrane review found that stretching, before or after exercise, doesn't meaningfully reduce muscle soreness in healthy adults.",
        ]),
    "warmup": dict(
        kicker="WHAT HELPS", headline="A structured warm-up", pose="jog", hl=[],
        card=[CITE_SOLIGARD, "20-minute warm-up programme in young female footballers"],
        lines=[
            "So what does the evidence support?",
            "A structured warm-up. In a 2008 trial in the BMJ, young female footballers used a twenty minute warm-up programme, and the authors concluded it can prevent injuries.",
            "That's one sport and one age group, so treat it as a strong hint, not a guarantee.",
            "The 2016 review's authors add that if you do stretch, do it inside a warm-up that finishes with dynamic movement.",
        ]),
    "diy": dict(
        kicker="TRY THIS", headline="A simple warm-up", pose="hip_circle", hl=[],
        bullets=["2 minutes of easy cardio", "Leg swings and hip circles", "First set at about half the weight"],
        note="General practice, not a result from the studies above",
        lines=[
            "Here's a simple version.",
            "Two minutes of easy cardio to raise your heart rate.",
            "Then leg swings and hip circles, to move each joint through its range.",
            "Then your first set at about half the weight. This is general practice, not a result from those studies.",
        ]),
    "verdict": dict(
        kicker="VERDICT", headline="Warm up first", pose="stand", hl=[],
        bullets=["Stretching before a workout: not proven to prevent injury",
                 "Long static holds: can cost you power",
                 "Stretch afterwards if it feels good"],
        note="General information, not medical advice. In pain? See a professional.",
        lines=[
            "The verdict: stretching before a workout isn't proven to protect you from injury, and long static holds can cost you power right when you need it.",
            "Warm up first. Stretch afterwards if it feels good.",
            "This is general information, not medical advice. If you're in pain, see a professional.",
            "Next video, another fitness claim, checked against the research. Subscribe if you want to see it.",
        ]),
}

LONG = ["hook", "rule", "injury", "strength", "soreness", "warmup", "diy", "verdict"]

# Shorts reuse scene sentences: (scene, [line indexes])
SHORTS = {
    "short1_injury": [("hook", [0, 1]), ("injury", [1, 3])],
    "short2_power": [("strength", [1, 2, 3])],
    "short3_warmup": [("warmup", [1]), ("diy", [1, 2, 3])],
}
