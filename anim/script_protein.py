"""Long-form: Does Protein Timing Even Matter? *word* = gold keyword. Claims from PubMed abstracts (Schoenfeld 2013, Morton 2018, Schoenfeld 2017 PeerJ title)."""
TITLE = "Does Protein Timing Even Matter? The Anabolic Window, Checked"
SCENES = [
 dict(id="hook", lines=[
   "You finish your last set and *sprint* to your shaker bottle.",
   "Because someone told you the *anabolic window* closes in thirty minutes.",
   "Miss it, and your *gains* go in the trash. Apparently.",
   "So today we check what the research actually found. And it's *not* what the supplement aisle wants you to hear."]),
 dict(id="window", lines=[
   "The idea sounds *scientific*. After training, your muscles are hungry.",
   "So you need protein *fast*, or the door slams shut.",
   "It's a great story. It also sells a lot of *powder*.",
   "But a great story and *good evidence* are two different things."]),
 dict(id="study1", lines=[
   "In 2013, researchers pooled the controlled trials on *protein timing*.",
   "They looked at strength in twenty studies, and muscle growth in *twenty three* studies.",
   "Only *randomized* trials with decent quality scores made the cut."]),
 dict(id="adjusted", lines=[
   "First, a simple pooled look showed a *small to moderate* bump in muscle growth for timing.",
   "No significant effect on *strength*.",
   "But then they accounted for the other differences between studies.",
   "And once they did, the timing effect on both strength and muscle growth was *not significant*."]),
 dict(id="predictor", lines=[
   "So what did *explain* the results?",
   "For muscle growth, the strongest predictor was *total protein intake*.",
   "Not when you ate it. *How much* you ate.",
   "The authors wrote that the results refute the idea that timing around training is *critical*."]),
 dict(id="morton", lines=[
   "Okay, so how *much* protein is enough?",
   "A 2018 review in the British Journal of Sports Medicine pooled *forty nine* studies and over *eighteen hundred* people.",
   "Protein supplementation during resistance training increased *strength* and lean mass."]),
 dict(id="plateau", lines=[
   "But here's the catch. Past about *one point six* grams per kilogram per day, extra protein stopped adding further lean mass gains.",
   "That's the point where the curve goes *flat*.",
   "Your wallet, on the other hand, keeps going *up*."]),
 dict(id="math", lines=[
   "Let's make that *practical*. Roughly one point six grams per kilo.",
   "A seventy kilo person: about *one hundred twelve* grams a day.",
   "Eighty kilos: about *one twenty eight*. Ninety kilos: about *one forty four*.",
   "In pounds, that's roughly *three quarters* of a gram per pound of body weight."]),
 dict(id="peerj", lines=[
   "One more test. Does it matter if you take protein *before* or *after* you train?",
   "A 2017 trial compared exactly that, with the *same dose* both ways.",
   "Its title says it all: pre versus post exercise protein had *similar effects* on muscular adaptations."]),
 dict(id="caveats", lines=[
   "Now, the *fine print*, because we do facts here.",
   "These are *averages*, not guarantees for every body.",
   "The 2018 review found age and training experience change how much protein *helps*.",
   "And this is general information, *not medical advice*."]),
 dict(id="practical", lines=[
   "So what do you *actually do*?",
   "Step one: hit your *daily protein* number.",
   "Step two: eat it *when it's convenient*. Before, after, or at dinner.",
   "The shake in your bag is fine. It's just *not magic*."]),
 dict(id="verdict", lines=[
   "The verdict: the thirty minute anabolic window is *mostly a myth*.",
   "Total daily protein matters. *Timing* matters much less than you were told.",
   "Walk *slowly* to your shaker. The door isn't closing."]),
 dict(id="cta", lines=[
   "*Send* this to the friend who sprints to the shaker.",
   "And *subscribe* for more fitness myths, checked against the research."]),
]
SOURCES = {
 "study1": "Schoenfeld, Aragon & Krieger, 2013 · J Int Soc Sports Nutr",
 "adjusted": "Schoenfeld, Aragon & Krieger, 2013 · J Int Soc Sports Nutr",
 "predictor": "Schoenfeld, Aragon & Krieger, 2013 · J Int Soc Sports Nutr",
 "morton": "Morton et al., 2018 · Br J Sports Med",
 "plateau": "Morton et al., 2018 · Br J Sports Med (fat-free mass)",
 "peerj": "Schoenfeld et al., 2017 · PeerJ",
 "caveats": "Morton et al., 2018 · Br J Sports Med",
}
