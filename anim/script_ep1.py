"""Episode 1 remake (vertical animated): does stretching before a workout prevent injury? Claims from Behm 2016, Cochrane (soreness only), Soligard 2008."""
TITLE = "Stretching Before a Workout: What Research Says"
SCENES = [
 dict(id="s_hook", lines=[
   "You stretch before every workout because someone told you it prevents *injury*.",
   "When researchers went looking for proof, they didn't find *much*."]),
 dict(id="s_injury", lines=[
   "A major twenty sixteen review looked at stretching and injury.",
   "Static stretching showed *no clear effect* on injury rates."]),
 dict(id="s_perf", lines=[
   "The same review found long static holds, a minute or more, were linked to a small to moderate drop in *performance*.",
   "Dynamic stretching, the moving kind, showed small *gains*."]),
 dict(id="s_sore", lines=[
   "What about next day soreness?",
   "A Cochrane review found stretching, before or after exercise, doesn't *meaningfully* reduce it."]),
 dict(id="s_warm", lines=[
   "What does help?",
   "In a twenty oh eight BMJ trial, young female footballers used a *twenty minute* warm up programme.",
   "The authors concluded it can *prevent injuries*.",
   "That's one sport and one age group, so treat it as a *hint*."]),
 dict(id="s_diy", lines=[
   "Here's a simple version.",
   "Two minutes of *easy cardio*, then leg swings and hip circles, then a lighter first set.",
   "That's general practice, not a result from those studies."]),
 dict(id="s_verdict", lines=[
   "So stretching before a workout isn't *proven* to protect you, and long holds can cost you *power*.",
   "Warm up first. This is not medical advice."]),
 dict(id="s_cta", lines=[
   "*Send* this to your gym friend.",
   "*Follow* for more fitness myths, checked."]),
]
SOURCES = {
 "s_injury": "Behm et al., 2016 · Appl Physiol Nutr Metab",
 "s_perf": "Behm et al., 2016 · Appl Physiol Nutr Metab",
 "s_sore": "Herbert, de Noronha & Kamper · Cochrane Review",
 "s_warm": "Soligard et al., 2008 · BMJ",
}
