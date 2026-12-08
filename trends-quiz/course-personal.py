# Chemistry quiz, Tuesday Dec 8 2026: reactivity and periodic trends.
# Sources: CosmeticAura's Dec 3 class notes (Reactivity) and his CK-12 Chapter 6 Cornell notes.
# Class versions win: fluorine is 4.0 on the class scale (CK-12 says 3.98), Zeff = protons minus kernel electrons.

UP = ["increases", "goes up", "up", "increase", "higher", "gets higher", "gets bigger", "bigger", "larger", "gets larger", "it increases", "it gets bigger", "it goes up", "it gets larger"]
DOWN = ["decreases", "goes down", "down", "decrease", "lower", "gets lower", "gets smaller", "smaller", "decreasing", "it decreases", "it gets smaller", "it goes down"]

COURSE = {
 "name": "Chemistry",
 "eyebrow": "Reactivity and periodic trends",
 "intro": "Tuesday's quiz: why elements react, and the three big trends (atomic radius, ionization energy, electronegativity) plus ion size.",
 "goal": 94,
 "choose": True,
 "sync": True,
 "noAudio": True,
 "voice": True,
 "tools": True,
 "noNotes": True,
 "aiLimit": {"day": 250, "big": 5, "chars": 20000, "turns": 40},
 "judge": "Spelling does not matter (the teacher does not take points off for it). Mark on the chemistry: the right direction of a trend and the right reason. A trend answer without a reason only gets the trend point.",
 "tip": "Start with the check. It covers everything, in priority order, and tells the page what you already know.",
 "tests": [{
  "id": "monday",
  "label": "Tuesday",
  "name": "Reactivity and periodic trends",
  "blurb": "Octet, atomic radius and Zeff, ionization energy and shielding, electronegativity, ion size.",
  "date": "2026-12-08",
  "must": [
   "Reactive elements bond easily to reach an octet (8 valence electrons).",
   "Groups 1A to 3A lose electrons (cations, +). Groups 5A to 7A gain electrons (anions, −).",
   "Atomic radius = half the distance between the nuclei of two neighbouring bonded atoms. Smaller across, bigger down.",
   "Zeff = nuclear charge (protons) minus kernel (inner) electrons. Higher Zeff pulls electrons closer.",
   "Ionization energy = energy needed to remove a valence electron. Up across, down down a group.",
   "Shielding: more inner electrons block the nucleus, so the valence electron is easier to take.",
   "Electronegativity = ability of an atom to attract electrons in a bond. Fluorine is highest (4.0). Up across, down a group.",
   "The closer to francium (bottom left), the more metallic and the more easily it loses electrons.",
   "Cations are smaller than their atom. Anions are bigger than their atom.",
   "Exceptions: Al is lower than Mg, and O is lower than N, in ionization energy."
  ],
  "boards": [{
   "id": "trends",
   "title": "The one idea behind every trend",
   "notes": [
    "Two things decide everything: how many energy levels, and how hard the nucleus pulls (Zeff).",
    "Across a period: same levels, more pull. Atoms shrink, hold electrons tighter.",
    "Down a group: more levels, more shielding. Atoms grow, let go of electrons.",
    "So radius goes one way, ionization energy and electronegativity go the other."
   ],
   "next": {"go": "monday-check", "btn": "Take the check"},
   "steps": [
    {"say": "Every trend on Monday's quiz comes from one tug of war. The nucleus pulls on the valence electrons. Two things decide who wins.",
     "board": [{"t": "title", "text": "One tug of war"},
               {"t": "list", "items": ["**Energy levels**: how far away the valence electrons are", "**Proton pulling power**: how hard the nucleus pulls (Zeff)"]}]},
    {"say": "Effective nuclear charge, Zeff, is the pull the valence electrons really feel. Take the protons and subtract the kernel electrons, the inner ones that sit in the way.",
     "board": [{"t": "box", "text": "Zeff = protons − kernel (inner) electrons"},
               {"t": "x", "text": "Sodium: 11 protons, 10 inner electrons. Zeff = +1"},
               {"t": "x", "text": "Chlorine: 17 protons, 10 inner electrons. Zeff = +7"}],
     "ask": {"q": "Magnesium has 12 protons and 10 inner electrons. What is its Zeff?", "a": "+2", "accept": ["2", "2+", "plus 2"], "why": "12 protons minus 10 kernel electrons leaves +2."}},
    {"say": "Now go across a period, left to right. The number of energy levels stays the same, but Zeff goes up. A stronger pull on the same shells squeezes the atom smaller.",
     "board": [{"t": "compare", "a": {"h": "Across a period", "lines": ["same energy levels", "Zeff goes up", "atom gets **smaller**"]},
                "b": {"h": "Down a group", "lines": ["one more energy level each row", "more shielding", "atom gets **bigger**"]}}],
     "ask": {"q": "Which is bigger: sodium or chlorine?", "a": "sodium", "accept": ["na"], "why": "Same period, so same levels, but chlorine's Zeff is +7 against sodium's +1. Chlorine is pulled in tighter."}},
    {"say": "Down a group, each row adds a whole energy level. The valence electron is farther away and more inner electrons shield it. Distance and shielding win over the extra protons, so the atom gets bigger.",
     "board": [{"t": "x", "text": "Li (2 levels) → Na (3) → K (4) → Rb (5) → Cs (6)"},
               {"t": "good", "text": "More levels = bigger atom, even with more protons"}]},
    {"say": "Ionization energy is the energy needed to pull off a valence electron. If the electron is held tightly, it costs a lot. So ionization energy runs opposite to size.",
     "board": [{"t": "box", "text": "Small atom, tight grip → high ionization energy"},
               {"t": "box", "text": "Big atom, shielded electron → low ionization energy"}],
     "ask": {"q": "Down a group, does ionization energy increase or decrease?", "a": "decreases", "accept": DOWN, "why": "The valence electron is farther away and more shielded, so it is easier to remove."}},
    {"say": "Electronegativity is how strongly an atom pulls electrons toward itself in a bond. It follows ionization energy: up across a period, down a group. Fluorine is the top at 4.0.",
     "board": [{"t": "list", "items": ["Fluorine: highest, **4.0**", "Near francium: lowest, the most metallic", "Noble gases are usually left out (they rarely bond)"]}],
     "ask": {"q": "Which element has the highest electronegativity?", "a": "fluorine", "accept": ["f"], "why": "Top right (not counting noble gases): small atom, high Zeff, one electron short of an octet."}},
    {"say": "Last, ions. Lose electrons and the ion shrinks. Gain electrons and it grows. That is it. Now take the check.",
     "board": [{"t": "compare", "a": {"h": "Cation (+)", "lines": ["lost electrons", "**smaller** than the atom", "Na⁺ < Na"]},
                "b": {"h": "Anion (−)", "lines": ["gained electrons", "**bigger** than the atom", "Cl⁻ > Cl"]}}]}
   ]
  }],
  "topics": [

   {"id": "react",
    "title": "Reactivity and the octet",
    "notes": [
     {"key": "Atoms react to reach an **octet**: 8 valence electrons, like a noble gas. Reactive elements bond easily to make compounds."},
     {"p": "Metals on the left are only 1 to 3 electrons past a full shell, so losing them is the short way to an octet. Nonmetals on the right are 1 to 3 short, so gaining is shorter. Whichever is fewer electrons wins."},
     {"table": {"head": ["Group", "Valence e⁻", "Does what", "Ion"],
                "rows": [["1A (alkali metals)", "1", "loses 1", "+1, like Na⁺"],
                         ["2A (alkaline earth)", "2", "loses 2", "+2, like Mg²⁺"],
                         ["3A", "3", "loses 3", "+3, like Al³⁺"],
                         ["4A", "4", "usually shares", "rarely an ion"],
                         ["5A", "5", "gains 3", "−3, like N³⁻"],
                         ["6A", "6", "gains 2", "−2, like O²⁻"],
                         ["7A (halogens)", "7", "gains 1", "−1, like Cl⁻"],
                         ["8A (noble gases)", "8 (He 2)", "nothing", "already full"]]}},
     {"h": "Which ones are most reactive?"},
     {"list": ["**Metals**: the closer to francium (bottom left), the more reactive. They lose electrons more easily the bigger they are. Li reacts with water, K catches fire, Rb and Cs explode.",
               "**Nonmetals**: the closer to fluorine (top right), the more reactive. Small atoms pull a new electron in hardest. Fluorine is the most reactive nonmetal.",
               "**Noble gases**: already have an octet, so they barely react."]},
     {"p": "Your notes also say the loss or gain of electrons changes the atom's radius. That is the ion size topic."},
     {"ex": {"q": "Sulfur is in group 6A. What ion does it form?",
             "steps": ["6 valence electrons.", "Gaining 2 reaches 8. Losing 6 would be much harder.", "Gaining 2 electrons gives 2 extra negative charges."],
             "a": "S²⁻ (sulfide), charge −2"}}
    ],
    "lesson": [
     {"teach": "Reactive elements bond easily with other elements to make compounds. The reason is the **octet**: atoms want 8 valence electrons, like a noble gas.",
      "eg": "Na has 1 valence electron. Losing it leaves a full shell of 8 underneath.",
      "try": [["How many valence electrons make an octet?", "8", ["eight"]]]},
     {"teach": "Groups **1A to 3A** have 1 to 3 valence electrons, so they **lose** electrons. Losing electrons makes a positive ion.",
      "eg": "Mg (2A) loses 2 → Mg²⁺",
      "try": [["Do group 1A to 3A elements lose or gain electrons?", "lose", ["lose electrons", "they lose"]],
              ["What charge does a group 2A ion have?", "+2", ["2+", "plus 2", "positive 2"]]]},
     {"teach": "Groups **5A to 7A** have 5 to 7 valence electrons, so they **gain** electrons. Gaining electrons makes a negative ion.",
      "eg": "Cl (7A) gains 1 → Cl⁻",
      "try": [["Do group 5A to 7A elements lose or gain electrons?", "gain", ["gain electrons", "they gain"]],
              ["What charge does a group 6A ion have?", "-2", ["2-", "−2", "2−", "minus 2", "negative 2"]]]},
     {"teach": "**Noble gases** (8A) already have an octet, so they are the least reactive group.",
      "eg": "He, Ne, Ar: no need to lose or gain anything.",
      "try": [["Which group is the least reactive?", "noble gases", ["8a", "group 18", "noble gas", "group 8a", "18"]]]},
     {"teach": "Metals get **more** reactive going down and left, toward **francium**. Bigger atoms lose their valence electron more easily.",
      "eg": "Li fizzes in water. K bursts into flame. Cs explodes.",
      "try": [["Which is more reactive: lithium or potassium?", "potassium", ["k"]]]},
     {"teach": "Nonmetals get **more** reactive going up and right, toward **fluorine**. Small atoms pull a new electron in hardest.",
      "eg": "Halogen reactivity: F > Cl > Br > I",
      "try": [["Which halogen is the most reactive?", "fluorine", ["f"]]]}
    ],
    "cards": [
     ["Why do reactive elements bond with other elements?", "to reach an octet", ["octet", "to get an octet", "to get 8 valence electrons", "8 valence electrons", "full outer shell", "to get a full outer shell", "to fill their outer shell"], "An octet (8 valence electrons) is stable, like a noble gas. Bonding is how they get there."],
     ["How many valence electrons are in an octet?", "8", ["eight"], "Octet means eight. Helium is the one exception: it is full with 2."],
     ["Elements in groups 1A to 3A tend to do what with electrons?", "lose them", ["lose", "lose electrons"], "They have only 1 to 3 valence electrons, so losing them is the shortest way to a full shell."],
     ["Elements in groups 5A to 7A tend to do what with electrons?", "gain them", ["gain", "gain electrons"], "They are 1 to 3 electrons short of 8, so gaining is shorter than losing 5 to 7."],
     ["What charge does an aluminum (3A) ion have?", "+3", ["3+", "plus 3", "positive 3"], "Al loses its 3 valence electrons, leaving 3 more protons than electrons."],
     ["What charge does a nitrogen (5A) ion have?", "-3", ["3-", "−3", "3−", "minus 3", "negative 3"], "N has 5 valence electrons and gains 3 to reach 8."],
     ["What charge does a halogen ion have?", "-1", ["1-", "−1", "1−", "minus 1", "negative 1", "-"], "Halogens have 7 valence electrons and gain 1 to reach 8."],
     ["Which group is least reactive because it already has an octet?", "noble gases", ["8a", "group 18", "noble gas", "group 8a", "18"], "Their outer shell is already full, so they have no reason to lose or gain electrons."],
     ["Which is more reactive: sodium or cesium?", "cesium", ["cs"], "Cesium is farther down, closer to francium. Its valence electron is farther out and easier to lose."],
     ["Which is more reactive: fluorine or iodine?", "fluorine", ["f"], "For nonmetals, reactivity goes up toward the top right. Small fluorine pulls an extra electron in hardest."],
     ["Metal reactivity increases toward which element in the bottom left?", "francium", ["fr"], "Your notes: the closer to francium, the more active the metal."],
     ["How many electrons does a group 4A element like carbon need to reach an octet?", "4", ["four"], "Carbon has 4 valence electrons, so it is 4 away either way. That is why it usually shares electrons."]
    ],
    "written": [
     {"q": "Explain why sodium forms Na⁺ but chlorine forms Cl⁻. Use the word octet.",
      "model": "Sodium is in group 1A and has 1 valence electron, so it loses that one electron to reach an octet in the shell below and becomes Na⁺. Chlorine is in group 7A with 7 valence electrons, so it gains 1 electron to reach an octet and becomes Cl⁻.",
      "marks": ["sodium has 1 valence electron and loses it", "chlorine has 7 valence electrons and gains 1", "both do it to reach an octet (8)", "losing makes a positive ion, gaining makes a negative ion"]},
     {"q": "Potassium reacts more violently with water than lithium does. Explain why.",
      "model": "Potassium is lower in group 1 than lithium, so its valence electron is in a higher energy level, farther from the nucleus and more shielded. It is easier to lose, so potassium reacts more easily and more violently.",
      "marks": ["potassium is lower in the group (closer to francium)", "more energy levels, valence electron farther away and more shielded", "so it loses its electron more easily"]}
    ]},

   {"id": "radius",
    "title": "Atomic radius and Zeff",
    "notes": [
     {"key": "Atomic radius = **half the distance between the nuclei** of two neighbouring atoms bonded together (in a molecule or crystal)."},
     {"p": "You can't measure the edge of an electron cloud, it has none. So chemists measure nucleus to nucleus and halve it."},
     {"p": "Radius depends on two things from your notes: the **number of energy levels**, and **proton pulling power** (PPP). More protons can pull electrons in stronger."},
     {"formula": "Zeff = nuclear charge − number of kernel electrons"},
     {"p": "**Zeff** (effective nuclear charge) is the pull the valence electrons actually feel. Kernel electrons are the inner, non valence ones. They sit between the nucleus and the valence electrons and cancel part of the pull."},
     {"img": "img/nacl.svg", "alt": "Sodium and chlorine both have 3 energy levels. Sodium's Zeff is +1, chlorine's is +7, so chlorine is smaller."},
     {"table": {"head": ["Period 3", "Protons", "Kernel e⁻", "Zeff", "Radius (pm)"],
                "rows": [["Na", "11", "10", "+1", "186"], ["Mg", "12", "10", "+2", "160"], ["Al", "13", "10", "+3", "143"],
                         ["Si", "14", "10", "+4", "118"], ["P", "15", "10", "+5", "110"], ["S", "16", "10", "+6", "104"], ["Cl", "17", "10", "+7", "99"]]}},
     {"img": "img/radius.svg", "alt": "Arrows on the periodic table: radius gets smaller across a period and bigger down a group"},
     {"guide": {"title": "Which atom is bigger?",
                "rows": [["Different rows?", "the one lower down is bigger", "K is bigger than Na"],
                         ["Same row?", "the one more to the left is bigger", "Mg is bigger than S"],
                         ["Down and to the left?", "both point the same way: definitely bigger", "Cs is bigger than F"]],
                "then": "Units: picometers (pm), 1 pm = 10⁻¹² m."}},
     {"ex": {"q": "Rank K, Na and Mg from largest to smallest.",
             "steps": ["K is in period 4, Na and Mg are in period 3. K has an extra energy level, so it is the biggest.",
                       "Na and Mg are in the same period. Na is farther left with a smaller Zeff (+1 against +2).",
                       "So Na is bigger than Mg."],
             "a": "K > Na > Mg"}}
    ],
    "lesson": [
     {"teach": "**Atomic radius** is half the distance between the nuclei of two neighbouring atoms that are bonded together.",
      "eg": "Two Cl atoms in Cl₂ have nuclei 198 pm apart, so the radius of Cl is 99 pm.",
      "try": [["Atomic radius is half the distance between the ___ of two bonded atoms.", "nuclei", ["nucleus", "nucleuses"]],
              ["Two bonded atoms have nuclei 200 pm apart. What is the atomic radius in pm?", "100", ["100 pm", "100pm"]]]},
     {"teach": "Radius is affected by the **number of energy levels** and by **proton pulling power**: more protons pull electrons in stronger.",
      "eg": "More levels makes an atom bigger. More pull makes it smaller.",
      "try": [["Besides proton pulling power, what else affects atomic radius?", "number of energy levels", ["energy levels", "energy level", "the number of energy levels", "shells", "number of shells"]]]},
     {"teach": "**Zeff** = protons minus kernel (inner) electrons. It is the pull the valence electrons really feel.",
      "eg": "Na: 11 − 10 = +1. Cl: 17 − 10 = +7.",
      "try": [["Sulfur has 16 protons and 10 kernel electrons. What is its Zeff?", "+6", ["6", "6+", "plus 6"]],
              ["What does the kernel in kernel electrons mean?", "inner electrons", ["inner", "the inner electrons", "non valence electrons", "nonvalence electrons", "core electrons", "core"]]]},
     {"teach": "Across a period (left to right), the energy levels stay the same but Zeff goes up. Stronger pull, so radius **decreases**.",
      "eg": "Na 186 pm → Cl 99 pm",
      "try": [["Across a period, what happens to atomic radius?", "decreases", DOWN]]},
     {"teach": "Down a group, each row adds an energy level. That outweighs the extra protons, so radius **increases**.",
      "eg": "Li 152 pm → Na 186 → K 227 → Cs 265",
      "try": [["Down a group, what happens to atomic radius?", "increases", UP],
              ["Why is radius bigger down a group even with more protons?", "more energy levels", ["energy levels", "more shells", "added energy levels", "extra energy levels", "more energy levels and shielding"]]]},
     {"teach": "So the **largest** atoms are at the bottom left (near Fr) and the **smallest** at the top right.",
      "eg": "Cs is huge. F and He are tiny.",
      "try": [["Which is bigger: magnesium or sulfur?", "magnesium", ["mg"]]]}
    ],
    "cards": [
     ["Define atomic radius.", "half the distance between the nuclei of two bonded atoms", ["half the distance between neighbouring nuclei", "half the distance between neighboring nuclei", "half the distance between two nuclei", "1/2 the distance between nuclei", "half the distance between nuclei"], "You can't see the edge of the electron cloud, so chemists measure nucleus to nucleus and halve it."],
     ["Across a period, atomic radius does what?", "decreases", DOWN, "Same number of energy levels, but more protons (higher Zeff) pull them in tighter."],
     ["Down a group, atomic radius does what?", "increases", UP, "Each row adds an energy level, and that outweighs the extra protons."],
     ["Write the formula for Zeff.", "protons minus kernel electrons", ["nuclear charge minus kernel electrons", "zeff = protons - kernel electrons", "protons - kernel electrons", "nuclear charge - kernel electrons", "z - kernel electrons", "protons minus inner electrons", "nuclear charge minus inner electrons"], "Kernel electrons sit between the nucleus and the valence electrons and cancel part of its pull."],
     ["What is the Zeff of chlorine (17 protons, 10 kernel electrons)?", "+7", ["7", "7+", "plus 7"], "17 − 10 = +7. That matches its 7 valence electrons."],
     ["What is the Zeff of lithium (3 protons, 2 kernel electrons)?", "+1", ["1", "1+", "plus 1"], "3 − 2 = +1."],
     ["What does PPP stand for in your notes?", "proton pulling power", ["protons pulling power", "proton pull power"], "More protons means more pulling power on the electrons."],
     ["Which is bigger: lithium or cesium?", "cesium", ["cs"], "Cesium has 6 energy levels, lithium 2. Down a group means bigger."],
     ["Which is bigger: sodium or chlorine?", "sodium", ["na"], "Same period. Sodium's Zeff is +1, chlorine's +7, so chlorine is pulled in smaller."],
     ["Which corner of the periodic table has the largest atoms?", "bottom left", ["lower left", "bottom left near francium", "near francium", "francium"], "Most energy levels (bottom) and lowest Zeff (left)."],
     ["What unit is atomic radius usually measured in?", "picometers", ["pm", "picometer", "picometres", "picometre"], "1 pm = 10⁻¹² m. Atoms are tiny."],
     ["Two bonded identical atoms have nuclei 240 pm apart. What is the atomic radius?", "120 pm", ["120", "120pm"], "Radius is half of the nucleus to nucleus distance: 240 ÷ 2 = 120."]
    ],
    "written": [
     {"q": "Explain why atomic radius decreases from sodium to chlorine across period 3. Use Zeff.",
      "model": "Sodium and chlorine both have 3 energy levels, so their valence electrons are in the same level. Chlorine has more protons, so its Zeff is +7 compared with +1 for sodium (protons minus the 10 kernel electrons). The stronger pull draws the electrons closer, so chlorine's radius is smaller.",
      "marks": ["same number of energy levels across the period", "Zeff increases (Na +1, Cl +7, or more protons with the same kernel electrons)", "stronger pull brings electrons closer, so the radius decreases"]},
     {"q": "Potassium has more protons than sodium, but potassium is the larger atom. Explain why.",
      "model": "Potassium is one row lower, so it has one more energy level than sodium. Its valence electron is farther from the nucleus and shielded by more inner electrons. The extra energy level outweighs the extra protons, so potassium is larger.",
      "marks": ["potassium has an extra energy level", "valence electron is farther away and more shielded", "this outweighs the extra protons"]}
    ]},

   {"id": "ie",
    "title": "Ionization energy and shielding",
    "notes": [
     {"key": "Ionization energy = the **energy required to remove a valence electron** from an atom (kJ/mol)."},
     {"p": "**Electron shielding**: the more inner electrons there are, the easier it is for the valence electrons to be taken. The inner electrons block the nucleus's pull."},
     {"img": "img/ieen.svg", "alt": "Ionization energy and electronegativity go up across a period and down a group gets lower. Highest near F, lowest near Fr."},
     {"table": {"head": ["Trend", "Direction", "Why"],
                "rows": [["Across a period", "increases", "more protons, same shielding, tighter grip"],
                         ["Down a group", "decreases", "electron is farther out and more shielded"]]}},
     {"table": {"head": ["Group 1", "1st ionization energy (kJ/mol)"],
                "rows": [["Li", "520"], ["Na", "496"], ["K", "419"], ["Rb", "403"], ["Cs", "376"]]}},
     {"p": "Your notes: **the closer an element is to francium, the more active it is.** Low ionization energy means the electron comes off easily, and that is what makes a metal reactive."},
     {"h": "The jump"},
     {"p": "After the valence electrons are gone, the next one comes from an inner shell, much closer to the nucleus. Lithium: 1st ionization energy 520, 2nd about 7300 kJ/mol. A huge jump tells you the atom ran out of valence electrons."},
     {"h": "Two dips that break the trend"},
     {"anim": "iedips"},
     {"list": ["**Al is lower than Mg.** Al's electron comes from 3p, which is shielded by the 3s electrons too.",
               "**O is lower than N.** Oxygen has one paired p electron. Paired electrons repel, so one leaves more easily."]},
     {"ex": {"q": "Which has the higher first ionization energy: Na or Cl? Why?",
             "steps": ["Both are in period 3, so same energy levels and same shielding.", "Cl has 17 protons, Na 11. Cl holds its electrons tighter.", "Removing an electron from Cl costs more energy."],
             "a": "Cl (1251 kJ/mol against 496 for Na)"}}
    ],
    "lesson": [
     {"teach": "**Ionization energy** is the energy required to remove a valence electron from an atom. Unit: kJ/mol.",
      "eg": "Na + energy → Na⁺ + e⁻",
      "try": [["Ionization energy is the energy needed to ___ a valence electron.", "remove", ["take", "take away", "pull off", "pull"]]]},
     {"teach": "**Shielding**: inner electrons block the nucleus's pull. The more inner electrons, the easier the valence electron is to take.",
      "eg": "K has 18 inner electrons, Li has 2. K's valence electron comes off much more easily.",
      "try": [["More shielding makes ionization energy higher or lower?", "lower", ["low", "decreases", "lowers it", "it decreases", "goes down", "smaller", "less"]]]},
     {"teach": "Across a period, ionization energy **increases**. More protons, same shielding, so the electron is held tighter.",
      "eg": "Na 496 → Cl 1251 kJ/mol",
      "try": [["Across a period, ionization energy does what?", "increases", UP]]},
     {"teach": "Down a group, ionization energy **decreases**. The electron is farther out and more shielded.",
      "eg": "Li 520 → Cs 376 kJ/mol",
      "try": [["Down a group, ionization energy does what?", "decreases", DOWN],
              ["Which has the lower ionization energy: Li or Cs?", "cs", ["cesium"]]]},
     {"teach": "Low ionization energy = loses electrons easily = **more reactive metal**. That is why elements near francium are the most active.",
      "eg": "Cs and Fr give up their electron with almost no push.",
      "try": [["Does a very reactive metal have a high or low ionization energy?", "low", ["lower", "low ionization energy"]]]},
     {"teach": "Once the valence electrons are gone, the next one comes from an inner shell, so the energy **jumps** hugely.",
      "eg": "Li: 1st = 520, 2nd ≈ 7300 kJ/mol",
      "try": [["Why is lithium's 2nd ionization energy so much bigger than its 1st?", "the 2nd electron is an inner electron", ["inner electron", "it comes from an inner shell", "inner shell", "it is a kernel electron", "kernel electron", "closer to the nucleus", "inner"]]]},
     {"teach": "Two dips: **Al < Mg** (Al's 3p electron is shielded by 3s) and **O < N** (O's paired p electrons repel).",
      "eg": "Both are lower than the trend predicts.",
      "try": [["Which has the higher ionization energy: nitrogen or oxygen?", "nitrogen", ["n"]]]}
    ],
    "cards": [
     ["Define ionization energy.", "energy needed to remove a valence electron", ["energy required to remove a valence electron", "energy to remove an electron", "the energy needed to remove an electron from an atom", "energy needed to remove an electron", "energy required to remove an electron"], "Your notes: the amount of energy required to remove a valence electron."],
     ["Across a period, ionization energy does what?", "increases", UP, "More protons with the same shielding hold the electrons tighter."],
     ["Down a group, ionization energy does what?", "decreases", DOWN, "The valence electron is farther away and more shielded, so it is easier to pull off."],
     ["What is electron shielding?", "inner electrons blocking the nucleus's pull", ["inner electrons block the pull of the nucleus", "inner electrons block the nucleus", "inner electrons blocking the pull on valence electrons", "inner electrons shield valence electrons from the nucleus"], "Inner (kernel) electrons sit between the nucleus and the valence electrons."],
     ["More inner electrons make valence electrons easier or harder to remove?", "easier", ["easier to remove"], "Your notes: the more inner electrons, the easier it is for valence electrons to be taken."],
     ["Which has the higher ionization energy: sodium or chlorine?", "chlorine", ["cl"], "Same period, but chlorine has more protons pulling on the same shells."],
     ["Which has the lower ionization energy: lithium or potassium?", "potassium", ["k"], "Potassium's valence electron is two energy levels farther out and more shielded."],
     ["What unit is ionization energy measured in?", "kJ/mol", ["kilojoules per mole", "kj per mol", "kj mol", "kjmol"], "Energy per mole of atoms."],
     ["Which has the higher ionization energy: magnesium or aluminum?", "magnesium", ["mg"], "An exception: aluminum's electron comes from 3p, which is shielded by the 3s electrons."],
     ["Which has the higher ionization energy: nitrogen or oxygen?", "nitrogen", ["n"], "An exception: oxygen's paired p electrons repel, so one comes off more easily."],
     ["Elements closer to which element are the most active metals?", "francium", ["fr"], "Lowest ionization energy is at the bottom left, so those metals lose electrons most easily."],
     ["Lithium's 1st ionization energy is 520 kJ/mol. Is its 2nd much bigger or about the same?", "much bigger", ["bigger", "much larger", "larger", "much higher", "higher", "way bigger"], "The 2nd electron comes from the inner shell, close to the nucleus (about 7300 kJ/mol)."]
    ],
    "written": [
     {"q": "Explain why ionization energy decreases down group 1, from lithium to cesium. Use the word shielding.",
      "model": "Going down the group, each element has one more energy level, so the valence electron is farther from the nucleus. There are also more inner electrons shielding it from the nucleus's pull. So it is held less tightly and takes less energy to remove.",
      "marks": ["more energy levels, valence electron farther from the nucleus", "more inner electrons shield it (shielding)", "weaker pull, so less energy is needed to remove it"]},
     {"q": "Why is oxygen's first ionization energy lower than nitrogen's, even though oxygen is to the right?",
      "model": "Oxygen has 4 electrons in its 2p sublevel, so one p orbital holds a pair. The paired electrons repel each other, so one of them is easier to remove. Nitrogen's three 2p electrons are all unpaired, so none of them is pushed out like that.",
      "marks": ["oxygen has a paired p electron", "paired electrons repel", "so one is easier to remove than nitrogen's unpaired electrons"]}
    ]},

   {"id": "en",
    "title": "Electronegativity and metallic character",
    "notes": [
     {"key": "Electronegativity = an atom's **ability to attract electrons** when it forms a bond."},
     {"p": "**Fluorine** is the most electronegative element: **4.0** on the Pauling scale (your notes call the unit paulings). CK-12 gives the exact value as 3.98. Use 4.0 on the quiz, as in class."},
     {"p": "It follows ionization energy for the same reasons. Small atoms with a high Zeff pull hard on shared electrons."},
     {"table": {"head": ["Trend", "Direction", "Why"],
                "rows": [["Across a period", "increases", "higher Zeff, smaller atom, stronger pull"],
                         ["Down a group", "decreases", "more energy levels and shielding, weaker pull"]]}},
     {"table": {"head": ["Period 2", "Li", "Be", "B", "C", "N", "O", "F"],
                "rows": [["Electronegativity", "1.0", "1.6", "2.0", "2.6", "3.0", "3.4", "4.0"]]}},
     {"h": "Metallic character"},
     {"list": ["Your notes: **the closer elements are to Fr, the more electrons they lose and the more metallic they become.**",
               "Metals have low electronegativity and **lose** electrons. Nonmetals have high electronegativity and **gain** electrons.",
               "Most metallic: bottom left (Cs, Fr). Most nonmetallic: top right (F).",
               "Noble gases usually get no electronegativity value, because they rarely bond."]},
     {"guide": {"title": "Electronegativity or electron affinity?",
                "rows": [["Pull on electrons **in a bond**", "electronegativity, a scale with no energy unit", "F = 4.0"],
                         ["Energy released when a **lone** atom gains an electron", "electron affinity, in kJ/mol", "halogens release the most"]]}},
     {"ex": {"q": "Which atom pulls the shared electrons harder in H–Cl, and why?",
             "steps": ["Find the electronegativities: H is 2.2, Cl is 3.2.", "The higher value pulls harder.", "Cl is a halogen, near the top right, one electron short of an octet."],
             "a": "Cl, so the electrons sit closer to the chlorine"}}
    ],
    "lesson": [
     {"teach": "**Electronegativity** is an atom's ability to attract electrons when it forms a bond.",
      "eg": "In HCl, chlorine pulls the shared electrons toward itself.",
      "try": [["Electronegativity is an atom's ability to ___ electrons in a bond.", "attract", ["pull", "attract electrons", "pull in"]]]},
     {"teach": "**Fluorine** is the most electronegative element, **4.0** on the Pauling scale.",
      "eg": "Nothing pulls electrons harder than fluorine.",
      "try": [["What is fluorine's electronegativity?", "4.0", ["4", "4.0 paulings", "4 paulings", "3.98"]]]},
     {"teach": "Across a period, electronegativity **increases**. Down a group, it **decreases**. Same reasons as ionization energy.",
      "eg": "Li 1.0 → F 4.0. F 4.0 → I 2.7",
      "try": [["Across a period, electronegativity does what?", "increases", UP],
              ["Down a group, electronegativity does what?", "decreases", DOWN]]},
     {"teach": "The closer to **francium**, the more electrons an element loses and the **more metallic** it is. Metals lose electrons, nonmetals gain them.",
      "eg": "Cs is very metallic. F is the most nonmetallic.",
      "try": [["Do nonmetals tend to gain or lose electrons?", "gain", ["gain electrons", "they gain"]],
              ["Which is more metallic: potassium or bromine?", "potassium", ["k"]]]},
     {"teach": "Do not mix it up with **electron affinity**: the energy released when a lone atom gains an electron. Electronegativity is a scale for atoms in a bond.",
      "eg": "Electron affinity has units (kJ/mol). Electronegativity is a scale.",
      "try": [["Which one is about atoms that are in a bond: electronegativity or electron affinity?", "electronegativity", ["en"]]]}
    ],
    "cards": [
     ["Define electronegativity.", "an atom's ability to attract electrons in a bond", ["ability to attract electrons", "atoms ability to attract electrons and form a bond", "ability to attract electrons in a bond", "how strongly an atom attracts electrons in a bond", "ability of an atom to attract electrons"], "Your notes: an atom's ability to attract electrons and form a bond."],
     ["Which element is the most electronegative?", "fluorine", ["f"], "Small atom, high Zeff, one electron short of an octet."],
     ["What is fluorine's electronegativity value in class?", "4.0", ["4", "4.0 paulings", "4 paulings"], "Class uses 4.0. The textbook's exact value is 3.98."],
     ["What scale is electronegativity measured on?", "Pauling", ["pauling scale", "paulings", "the pauling scale"], "Named after Linus Pauling. It is a scale, not an energy."],
     ["Across a period, electronegativity does what?", "increases", UP, "Zeff goes up and atoms get smaller, so they pull shared electrons harder."],
     ["Down a group, electronegativity does what?", "decreases", DOWN, "More energy levels and shielding weaken the pull."],
     ["Which is more electronegative: oxygen or sulfur?", "oxygen", ["o"], "Oxygen is higher in group 6A, so it is smaller and pulls harder."],
     ["Which is more electronegative: carbon or fluorine?", "fluorine", ["f"], "Same period, fluorine is farther right."],
     ["The closer an element is to francium, the more ___ it is.", "metallic", ["metallic it is", "metal"], "Your notes: closer to Fr means it loses more electrons and becomes more metallic."],
     ["Do metals tend to gain or lose electrons?", "lose", ["lose electrons", "they lose"], "Low electronegativity and low ionization energy mean metals let electrons go."],
     ["Which corner of the table is the most nonmetallic?", "top right", ["upper right", "top right near fluorine", "fluorine", "near fluorine"], "Highest electronegativity is up and to the right, at fluorine."],
     ["Which group is usually left without electronegativity values?", "noble gases", ["8a", "group 18", "noble gas", "group 8a", "18"], "They rarely form bonds, so there is nothing to measure."]
    ],
    "written": [
     {"q": "State and explain the trend in electronegativity across period 2, from lithium to fluorine.",
      "model": "Electronegativity increases from lithium (1.0) to fluorine (4.0). Across the period the number of protons increases while the energy levels stay the same, so Zeff increases and the atoms get smaller. The nucleus pulls shared electrons in a bond more strongly.",
      "marks": ["electronegativity increases across the period", "more protons / higher Zeff with the same energy levels", "smaller atom pulls shared electrons more strongly"]},
     {"q": "Explain the difference between electronegativity and ionization energy.",
      "model": "Ionization energy is the energy needed to remove a valence electron from an atom. Electronegativity is how strongly an atom attracts electrons when it is in a bond. Both increase across a period and decrease down a group.",
      "marks": ["ionization energy: energy to remove a valence electron", "electronegativity: ability to attract electrons in a bond", "both increase across and decrease down (optional bonus)"]}
    ]},

   {"id": "ions",
    "title": "Ions and ion size",
    "notes": [
     {"key": "Negative ions are **bigger** than their atom. Positive ions are **smaller** than their atom."},
     {"img": "img/ions.svg", "alt": "Na atom 186 pm shrinks to Na+ at 102 pm. Cl atom 99 pm grows to Cl- at 181 pm."},
     {"table": {"head": ["", "Cation (+)", "Anion (−)"],
                "rows": [["Made by", "losing electrons", "gaining electrons"],
                         ["Who does it", "metals, groups 1A to 3A", "nonmetals, groups 5A to 7A"],
                         ["Size vs atom", "smaller", "bigger"],
                         ["Why", "often loses a whole energy level, and the protons now outnumber the electrons so they pull harder", "extra electrons repel each other, and the same protons are shared among more electrons"],
                         ["Name", "element name + ion: sodium ion", "ends in ide: chloride, oxide"]]}},
     {"p": "This is the link in your notes: **the loss or gain of electrons directly affects atomic radius.**"},
     {"h": "Comparing ions"},
     {"list": ["O²⁻ is bigger than F⁻: it gained 2 electrons instead of 1, with fewer protons pulling.",
               "Na⁺ is bigger than Mg²⁺: Mg lost more electrons and has more protons pulling on what is left."]},
     {"ex": {"q": "An ion has 12 protons and 10 electrons. What is its charge, and is it bigger or smaller than its atom?",
             "steps": ["12 protons is magnesium.", "12 positive minus 10 negative leaves +2.", "It lost electrons, so it is a cation, and cations are smaller."],
             "a": "Mg²⁺, smaller than the Mg atom"}}
    ],
    "lesson": [
     {"teach": "An **ion** is an atom with a charge because its protons and electrons are not equal.",
      "eg": "9 protons and 10 electrons gives a charge of −1 (F⁻).",
      "try": [["An atom has 11 protons and 10 electrons. What is its charge?", "+1", ["1+", "plus 1", "positive 1", "+"]]]},
     {"teach": "Losing electrons makes a **cation** (+). Gaining electrons makes an **anion** (−).",
      "eg": "Na → Na⁺ is a cation. Cl → Cl⁻ is an anion.",
      "try": [["What is a negative ion called?", "anion", ["an anion", "anions"]],
              ["What is a positive ion called?", "cation", ["a cation", "cations"]]]},
     {"teach": "A **cation is smaller** than its atom. It often loses its whole outer energy level, and the protons now outnumber the electrons.",
      "eg": "Na 186 pm → Na⁺ 102 pm",
      "try": [["Is Na⁺ bigger or smaller than a Na atom?", "smaller", ["it is smaller", "smaller than na"]]]},
     {"teach": "An **anion is bigger** than its atom. The extra electrons repel each other and each one is pulled less.",
      "eg": "Cl 99 pm → Cl⁻ 181 pm",
      "try": [["Is Cl⁻ bigger or smaller than a Cl atom?", "bigger", ["larger", "it is bigger", "bigger than cl"]]]},
     {"teach": "Anion names end in **ide**. Cations keep the element name.",
      "eg": "Oxygen → oxide. Sodium → sodium ion.",
      "try": [["What is the name of the S²⁻ ion?", "sulfide", ["sulphide", "sulfide ion"]]]}
    ],
    "cards": [
     ["Are positive ions bigger or smaller than their atoms?", "smaller", ["they are smaller"], "They lose electrons, often a whole energy level, and the protons pull the rest in tighter."],
     ["Are negative ions bigger or smaller than their atoms?", "bigger", ["larger", "they are bigger"], "Extra electrons repel each other and each one feels less pull."],
     ["What is a positive ion called?", "cation", ["a cation"], "Cations come from losing electrons. Metals form them."],
     ["What is a negative ion called?", "anion", ["an anion"], "Anions come from gaining electrons. Nonmetals form them."],
     ["Which is bigger: Na or Na⁺?", "Na", ["sodium atom", "the atom", "na atom"], "Na⁺ lost its only 3s electron and with it the whole third energy level."],
     ["Which is bigger: Cl or Cl⁻?", "Cl⁻", ["cl-", "chloride", "the ion", "cl−", "chloride ion"], "Cl⁻ has one extra electron with the same 17 protons pulling."],
     ["Which is bigger: O²⁻ or F⁻?", "O²⁻", ["o2-", "oxide", "o2−", "o 2-", "oxide ion"], "O²⁻ gained 2 electrons and has only 8 protons, against F⁻ with 9 protons."],
     ["Which is bigger: Na⁺ or Mg²⁺?", "Na⁺", ["na+", "sodium ion", "na"], "Mg²⁺ has 12 protons pulling on the same 10 electrons that Na⁺'s 11 protons hold."],
     ["What is the charge of an ion with 9 protons and 10 electrons?", "-1", ["1-", "−1", "1−", "minus 1", "negative 1", "-"], "9 positive and 10 negative leaves −1. That is fluoride."],
     ["What is the charge of an ion with 20 protons and 18 electrons?", "+2", ["2+", "plus 2", "positive 2"], "20 − 18 = +2. That is Ca²⁺."],
     ["What ending do anion names get?", "ide", ["-ide"], "Fluorine becomes fluoride, oxygen becomes oxide."],
     ["What is the name of the Cl⁻ ion?", "chloride", ["chloride ion"], "Anions take the ide ending."]
    ],
    "written": [
     {"q": "Explain why a sodium ion (Na⁺) is smaller than a sodium atom.",
      "model": "Sodium loses its one valence electron to form Na⁺. That removes its outer (third) energy level, and now 11 protons pull on only 10 electrons, so the remaining electrons are pulled closer. Na⁺ is smaller.",
      "marks": ["sodium loses its valence electron", "it loses the outer energy level", "protons outnumber electrons, so they pull the rest closer"]},
     {"q": "Explain why a chloride ion (Cl⁻) is larger than a chlorine atom.",
      "model": "Chlorine gains one electron to form Cl⁻. The extra electron adds repulsion between the electrons, and the same 17 protons now pull on 18 electrons, so each is held less tightly. The electron cloud spreads out and the ion is larger.",
      "marks": ["chlorine gains an electron", "more electron repulsion", "same protons pull on more electrons, weaker pull per electron, so it grows"]}
    ]},

   {"id": "groups",
    "title": "Groups and blocks",
    "notes": [
     {"key": "The table has 7 periods (rows) and 18 groups (columns). A group shares the same number of valence electrons, so its elements act alike."},
     {"table": {"head": ["Block", "Where", "Sublevel filling"],
                "rows": [["s", "groups 1 and 2 (plus He)", "s, holds 2"], ["p", "groups 13 to 18", "p, holds 6"], ["d", "groups 3 to 12, transition metals", "d, holds 10, one level behind (3d in period 4)"], ["f", "the two rows below, lanthanides and actinides", "f, holds 14, two levels behind (4f in period 6)"]]}},
     {"p": "Period lengths: 2, 8, 8, 18, 18, 32, 32. Period 4 has 18 because it fills 4s (2) + 3d (10) + 4p (6)."},
     {"table": {"head": ["Family", "Group", "Valence e⁻", "Remember"],
                "rows": [["Alkali metals", "1", "1 (ns¹)", "very reactive, soft, react with water: Li fizzes, K ignites, Rb and Cs explode. H sits above but is not one."],
                         ["Alkaline earth metals", "2", "2 (ns²)", "less reactive than group 1 because 2 electrons must be removed. Compounds make basic solutions."],
                         ["Transition metals", "3 to 12", "varies", "d block, less reactive, vividly colored compounds. Au, Ag, Pt found uncombined."],
                         ["Halogens", "17", "7 (ns² np⁵)", "salt formers, very reactive, ion is −1. F and Cl gas, Br liquid, I solid. Reactivity falls down the group."],
                         ["Noble gases", "18", "8 (He 2)", "full shell, barely react. First compound: xenon, 1962. He and Ne have none."],
                         ["Lanthanides, actinides", "f block", "", "fill 4f and 5f. All actinides are radioactive."]]}}
    ],
    "cards": [
     ["How many elements are in period 4?", "18", ["eighteen"], "4s (2) + 3d (10) + 4p (6) = 18."],
     ["How many elements are in period 2?", "8", ["eight"], "2s (2) + 2p (6) = 8."],
     ["Which groups make up the d block?", "3 to 12", ["3-12", "groups 3 to 12", "3 through 12", "transition metals"], "The transition metals, where a d sublevel is filling."],
     ["Which sublevel fills in the lanthanides?", "4f", ["4 f"], "f is two levels behind the period: period 6 fills 4f."],
     ["How many valence electrons do alkali metals have?", "1", ["one"], "Outer configuration ns¹. They lose it easily."],
     ["Why are alkaline earth metals less reactive than alkali metals?", "they must lose 2 electrons", ["two electrons must be removed", "they have to lose two electrons", "2 electrons", "losing 2 electrons takes more energy", "more energy to remove 2 electrons"], "Removing two electrons takes more energy than removing one."],
     ["What does the word halogen mean?", "salt former", ["salt-former", "salt forming", "salt maker"], "Halogens react with metals to make salts like NaCl."],
     ["Which halogen is a liquid at room temperature?", "bromine", ["br"], "F and Cl are gases, Br is a dark orange liquid, I is a solid."],
     ["Why are noble gases so unreactive?", "full outer shell", ["full valence shell", "they have a full outer shell", "octet", "they have an octet", "full shell", "8 valence electrons"], "Their outer shell is already full (8, or 2 for helium)."],
     ["Why are transition metal compounds colored?", "d orbitals absorb some visible light", ["d electrons absorb light", "they absorb some visible light", "d orbitals absorb light"], "The light that is not absorbed is the color we see."],
     ["Is hydrogen an alkali metal?", "no", ["no it is not", "not an alkali metal"], "It sits above group 1 only because it has 1 electron. It is a nonmetal gas."],
     ["What is special about all actinides?", "they are radioactive", ["radioactive", "all radioactive"], "And only the first four occur naturally."]
    ],
    "written": [
     {"q": "Explain why period 4 has 18 elements but period 3 has only 8.",
      "model": "Period 3 fills only the 3s (2) and 3p (6) sublevels, so it has 8 elements. Period 4 fills 4s (2), then the 3d sublevel (10), then 4p (6), which adds up to 18.",
      "marks": ["period 3: 3s and 3p, 2 + 6 = 8", "period 4 adds the 3d sublevel (10)", "4s + 3d + 4p = 18"]},
     {"q": "Compare alkali metals and halogens: valence electrons, what they do with electrons, and their ion charge.",
      "model": "Alkali metals (group 1) have 1 valence electron, lose it and form +1 ions. Halogens (group 17) have 7 valence electrons, gain 1 and form −1 ions.",
      "marks": ["alkali metals: 1 valence electron, lose it, +1", "halogens: 7 valence electrons, gain 1, −1"]}
    ]},

   {"id": "history",
    "title": "History and types of elements",
    "notes": [
     {"table": {"head": ["Who", "When", "What"],
                "rows": [["Döbereiner", "1829", "triads: groups of three alike elements (Li, Na, K). Not every element fit."],
                         ["Newlands", "1860s", "law of octaves: ordered by mass, every 8th element alike. Failed past calcium."],
                         ["Mendeleev", "1869", "ordered by atomic mass into columns of similar properties, left gaps and predicted the missing elements (gallium, germanium)."],
                         ["Moseley", "1913", "X-rays showed atomic number. Ordered by atomic number instead, which fixed Te (52) before I (53)."]]}},
     {"key": "Periodic law: arranged by increasing atomic number, properties repeat periodically."},
     {"table": {"head": ["", "Metals", "Nonmetals", "Metalloids"],
                "rows": [["Where", "left and middle, about 80%", "upper right", "along the stair step line"],
                         ["Conduct", "well", "poorly", "in between (Si in chips)"],
                         ["Solids are", "malleable, ductile, shiny", "brittle, dull", "shiny but brittle"],
                         ["State", "solid except mercury", "mostly gases, Br liquid, C and S solid", "solid"],
                         ["Examples", "Fe, Cu, Au, Hg", "O, N, S, Br, He", "B, Si, Ge, As, Sb, Te"]]}}
    ],
    "cards": [
     ["Who grouped elements into triads?", "Döbereiner", ["dobereiner", "doebereiner", "dobereiner 1829"], "1829: Li, Na, K had similar properties and Na's mass was about the average."],
     ["What did Mendeleev order the elements by?", "atomic mass", ["mass", "increasing atomic mass", "atomic weight"], "He grouped by properties and left gaps for undiscovered elements."],
     ["Why did Mendeleev leave gaps in his table?", "for undiscovered elements", ["elements not discovered yet", "undiscovered elements", "to predict missing elements", "for missing elements"], "He predicted their properties, and gallium and germanium later fit."],
     ["What did Moseley order the elements by?", "atomic number", ["number of protons", "protons", "increasing atomic number"], "1913, using X-rays. This is the modern order."],
     ["State the periodic law.", "properties repeat when elements are arranged by atomic number", ["properties repeat periodically by atomic number", "arranged by atomic number properties repeat", "when arranged by increasing atomic number properties repeat periodically"], "Chemical and physical properties repeat in a pattern."],
     ["What does malleable mean?", "can be hammered into thin sheets", ["hammered into sheets", "can be hammered flat", "hammered into thin sheets"], "A metal property. Ductile means drawn into wire."],
     ["What does ductile mean?", "can be drawn into wires", ["drawn into wires", "pulled into wires", "made into wire"], "Copper is ductile, which is why it is used for wiring."],
     ["Which metal is liquid at room temperature?", "mercury", ["hg"], "Every other metal is solid at room temperature."],
     ["Where are the metalloids on the table?", "along the stair step line", ["stair step line", "staircase", "on the staircase", "along the zigzag line", "zigzag line"], "Between the metals and nonmetals: B, Si, Ge, As, Sb, Te."],
     ["Why is silicon used in computer chips?", "its conductivity is between a metal and a nonmetal", ["semiconductor", "it is a semiconductor", "medium conductivity", "conducts in between"], "A semiconductor can be controlled to conduct or not."],
     ["Name a nonmetal that is liquid at room temperature.", "bromine", ["br"], "The only liquid nonmetal."],
     ["Why does Te come before I even though Te is heavier?", "Te has a lower atomic number", ["atomic number", "te is 52 and i is 53", "ordered by atomic number", "lower atomic number"], "The table goes by atomic number: Te 52, I 53."]
    ],
    "written": [
     {"q": "Explain what Moseley changed about Mendeleev's table and why it mattered.",
      "model": "Mendeleev ordered elements by atomic mass. Moseley used X-rays to find each element's atomic number and ordered them by atomic number instead. This fixed the places where mass order was wrong, such as tellurium (52) coming before iodine (53).",
      "marks": ["Mendeleev used atomic mass", "Moseley used atomic number (protons)", "it fixed misplaced pairs like Te and I"]},
     {"q": "Compare metals and nonmetals: give two properties of each.",
      "model": "Metals conduct heat and electricity well, are malleable, ductile and shiny. Nonmetals are poor conductors, and as solids they are brittle and dull.",
      "marks": ["two correct metal properties", "two correct nonmetal properties"]}
    ]},

   {"id": "naming",
    "title": "Naming ionic compounds and bonds",
    "notes": [
     {"key": "Ionic name = metal (cation) name first, then the nonmetal root + **ide**. The charges must add up to zero."},
     {"ex": {"q": "Write the formula for the compound of Al³⁺ and O²⁻.",
             "steps": ["Find the smallest total both charges can reach: 6.", "Two Al³⁺ give +6. Three O²⁻ give −6.", "Write the numbers as subscripts."],
             "a": "Al₂O₃, aluminum oxide"}},
     {"table": {"head": ["Formula", "Name", "Why"],
                "rows": [["NaCl", "sodium chloride", "Na⁺ and Cl⁻"], ["MgCl₂", "magnesium chloride", "Mg²⁺ needs two Cl⁻"], ["CaO", "calcium oxide", "Ca²⁺ and O²⁻"],
                         ["FeCl₃", "iron(III) chloride", "three Cl⁻ means Fe is +3"], ["Fe₂O₃", "iron(III) oxide", "three O²⁻ = −6, so each of two Fe is +3"], ["CuO", "copper(II) oxide", "one O²⁻ means Cu is +2"]]}},
     {"p": "**Stock system**: transition metals can have more than one charge, so the charge goes in Roman numerals after the name: iron(II), iron(III)."},
     {"table": {"head": ["Polyatomic ion", "Formula"],
                "rows": [["hydroxide", "OH⁻"], ["nitrate", "NO₃⁻"], ["sulfate", "SO₄²⁻"], ["carbonate", "CO₃²⁻"], ["phosphate", "PO₄³⁻"], ["ammonium", "NH₄⁺"]]}},
     {"table": {"head": ["Bond", "Between", "Electrons"],
                "rows": [["Ionic", "metal and nonmetal", "transferred; opposite ions attract"], ["Covalent", "nonmetals", "shared"], ["Metallic", "metal atoms", "a sea of free electrons around metal cations, which is why metals conduct and bend"]]}}
    ],
    "cards": [
     ["Name MgCl₂.", "magnesium chloride", [], "Metal name, then chlorine becomes chloride."],
     ["Name CaO.", "calcium oxide", [], "Oxygen becomes oxide."],
     ["Name Fe₂O₃.", "iron(III) oxide", ["iron (iii) oxide", "iron iii oxide", "iron 3 oxide", "iron(3) oxide"], "Three O²⁻ make −6, shared by two Fe, so each is +3."],
     ["Name CuO.", "copper(II) oxide", ["copper (ii) oxide", "copper ii oxide", "copper 2 oxide", "copper(2) oxide"], "One O²⁻ is −2, so Cu is +2."],
     ["Write the formula for aluminum oxide.", "Al2O3", ["al₂o₃", "al2o3"], "Al³⁺ and O²⁻ balance at 6: two Al, three O."],
     ["Write the formula for magnesium chloride.", "MgCl2", ["mgcl₂", "mgcl2"], "Mg²⁺ needs two Cl⁻ to balance."],
     ["What is the formula of the sulfate ion?", "SO4 2-", ["so₄²⁻", "so4", "so4 2-", "so42-", "so4-2", "so₄"], "A polyatomic ion with a −2 charge."],
     ["What is the formula of the hydroxide ion?", "OH-", ["oh", "oh⁻", "oh -"], "One oxygen and one hydrogen, charge −1."],
     ["In an ionic bond, what happens to the electrons?", "they are transferred", ["transferred", "transfer", "given from metal to nonmetal", "one atom gives them to another"], "A metal gives electrons to a nonmetal, and the opposite ions attract."],
     ["In a covalent bond, what happens to the electrons?", "they are shared", ["shared", "share", "sharing"], "Usually between two nonmetals."],
     ["What does the Roman numeral in iron(III) tell you?", "the charge of the iron ion", ["charge", "the charge", "its charge is +3", "+3 charge", "the ion's charge"], "The Stock system shows which charge the transition metal has."],
     ["What holds a metallic bond together?", "a sea of electrons around metal cations", ["sea of electrons", "delocalized electrons", "free electrons", "electron sea"], "The free electrons are why metals conduct and can be bent without breaking."]
    ],
    "written": [
     {"q": "Explain the difference between an ionic bond and a covalent bond, with one example of each.",
      "model": "In an ionic bond a metal transfers electrons to a nonmetal, making a cation and an anion that attract, as in NaCl. In a covalent bond two nonmetals share electrons, as in H₂O.",
      "marks": ["ionic: electrons transferred, opposite ions attract", "covalent: electrons shared", "a correct example of each"]},
     {"q": "Write the formula and name for the compound of calcium and nitrogen. Show how you balanced the charges.",
      "model": "Ca²⁺ and N³⁻. The smallest total is 6: three Ca²⁺ give +6 and two N³⁻ give −6. Formula Ca₃N₂, calcium nitride.",
      "marks": ["charges Ca²⁺ and N³⁻", "balanced to Ca₃N₂", "named calcium nitride"]}
    ]}

  ]
 }]
}

# ---- From the class packet (Dec 7): atoms, reading the table, natural vs synthetic ----
COURSE["tests"][0]["topics"].append(
   {"id": "atoms",
    "title": "Atoms and reading the table",
    "notes": [
     {"table": {"head": ["Particle", "Charge", "Mass", "Where"],
                "rows": [["proton", "positive (+)", "1 amu", "nucleus"], ["neutron", "neutral (0)", "1 amu", "nucleus"], ["electron", "negative (−)", "almost 0", "electron cloud around the nucleus"]]}},
     {"key": "Atomic number = protons = electrons (in a neutral atom). Neutrons = rounded atomic mass − atomic number."},
     {"ex": {"q": "How many protons, electrons and neutrons does oxygen have?",
             "steps": ["Atomic number 8, so 8 protons and 8 electrons.", "Atomic mass 15.999 rounds to 16.", "Neutrons = 16 − 8."],
             "a": "8 protons, 8 electrons, 8 neutrons"}},
     {"p": "Each box on the table shows, top to bottom: **atomic number** (6), **symbol** (C), **name** (Carbon), **atomic mass** (12.01). The atomic number is the whole number; the mass has decimals."},
     {"p": "To find an element from a group and period: go down to the period (row), then across to the group (column). Group 4, period 5 is Zr. Old labels: 1A = 1, 2A = 2, 3A = 13, 4A = 14, 5A = 15, 6A = 16, 7A = 17, 8A = 18."},
     {"table": {"head": ["Word", "Meaning"],
                "rows": [["element", "made of only one kind of atom"], ["natural", "occurs somewhere on Earth; most elements are natural"], ["synthetic", "made in laboratories; atomic number 95 and up"], ["radioactive", "gives off particles; atomic number 84 and up, plus Tc (43) and Pm (61), which have no stable form"], ["state", "most elements are solid at room temperature; only mercury and bromine are liquid; a few are gases"]]}}
    ],
    "lesson": [
     {"teach": "An atom has three particles. **Protons** (+) and **neutrons** (0) sit in the nucleus and each weigh about 1 amu. **Electrons** (−) are in the cloud around it and weigh almost nothing.",
      "eg": "A proton and a neutron weigh the same; an electron is about 1/1800 of that.", "try": [["Which particle has no charge?", "neutron", ["neutrons", "the neutron"]]]},
     {"teach": "The **atomic number** is the number of protons. In a neutral atom the electrons equal the protons.",
      "eg": "Iron is 26: 26 protons, 26 electrons.", "try": [["How many electrons does gold (79) have?", "79", ["seventy nine"]]]},
     {"teach": "Round the **atomic mass** to get the mass number. **Neutrons = rounded mass − atomic number.**",
      "eg": "Sodium: 22.99 rounds to 23. 23 − 11 = 12 neutrons.", "try": [["How many neutrons does carbon have (mass 12.011, number 6)?", "6", ["six"]]]},
     {"teach": "To find an element, go to its **period** (row), then its **group** (column).",
      "eg": "Period 3, group 17 is chlorine.", "try": [["Which element is in group 2, period 2?", "beryllium", ["be"]]]},
     {"teach": "**Natural** elements occur on Earth. **Synthetic** ones are made in labs (atomic number 95 and up). **Radioactive** means it gives off particles (84 and up).",
      "eg": "Plutonium (94) was first made in a lab but is now found in small amounts in nature.", "try": [["What does radioactive mean?", "gives off particles", ["it gives off particles", "releases particles", "emits particles", "gives off radiation"]]]}
    ],
    "cards": [
     ["What is the charge of a proton?", "positive", ["+", "+1", "positive charge"], "Protons are + and sit in the nucleus."],
     ["Where are electrons found?", "electron cloud", ["the electron cloud", "around the nucleus", "outside the nucleus", "energy levels"], "Protons and neutrons are in the nucleus; electrons are around it."],
     ["What does the atomic number tell you?", "number of protons", ["protons", "the number of protons", "how many protons"], "It also equals the electrons in a neutral atom."],
     ["How do you find the number of neutrons?", "rounded atomic mass minus atomic number", ["mass minus atomic number", "mass number minus atomic number", "atomic mass − atomic number", "mass - atomic number"], "Oxygen: 16 − 8 = 8 neutrons."],
     ["How many neutrons does iron have (mass 55.845, number 26)?", "30", ["thirty"], "55.845 rounds to 56. 56 − 26 = 30."],
     ["How many protons does copper (29) have?", "29", ["twenty nine"], "Protons = atomic number."],
     ["Which element is in group 4, period 5?", "zirconium", ["zr"], "Down to row 5, across to column 4."],
     ["Which element is in group 15, period 6?", "bismuth", ["bi"], "Row 6, column 15."],
     ["Which group is 7A?", "17", ["group 17", "seventeen", "halogens"], "Add 10 to the A number for groups 3A to 8A."],
     ["What is a synthetic element?", "made in a laboratory", ["made in a lab", "made by humans", "man made", "made by people in labs"], "Atomic number 95 and up are synthetic."],
     ["What does radioactive mean?", "gives off particles", ["it gives off particles", "emits particles", "releases particles", "gives off radiation"], "Atomic number 84 and up are radioactive."],
     ["Which two elements are liquid at room temperature?", "mercury and bromine", ["bromine and mercury", "hg and br", "br and hg"], "Most elements are solids; a few are gases."]
    ],
    "written": [
     {"q": "Find the protons, electrons and neutrons in a neutral sodium atom. Show your work.",
      "model": "Sodium's atomic number is 11, so it has 11 protons and 11 electrons. Its atomic mass 22.99 rounds to 23, so it has 23 − 11 = 12 neutrons.",
      "marks": ["11 protons from the atomic number", "11 electrons because the atom is neutral", "neutrons 23 − 11 = 12"]},
     {"q": "Explain the difference between natural and synthetic elements, and say which type most elements are.",
      "model": "Natural elements occur somewhere on Earth. Synthetic elements are made by humans in laboratories, like those with atomic number 95 or more. Most elements on the table are natural.",
      "marks": ["natural: found on Earth", "synthetic: made in labs", "most elements are natural"]}
    ]})

# ---- More from the class packet (Dec 7): small additions to existing topics ----
_x = {tp["id"]: tp for tp in COURSE["tests"][0]["topics"]}
_x["ions"]["notes"] += [
 {"h": "Ranking ions by size"},
 {"list": ["Same element, more positive charge means smaller: Fe³⁺ is smaller than Fe²⁺.",
           "Same electrons, more protons means smaller: Si⁴⁺ < Mg²⁺ (both have 10 electrons, Si has 14 protons, Mg 12).",
           "Same group, same charge: bigger going down. F⁻ < Cl⁻ < Br⁻, and Na⁺ < K⁺.",
           "Negative ions beat positive ones of the same row: S²⁻ is bigger than Mg²⁺ and Si⁴⁺."]}]
_x["ions"]["cards"] += [
 ["Which is smaller, Fe²⁺ or Fe³⁺?", "Fe³⁺", ["fe3+", "fe 3+", "fe³⁺"], "It lost one more electron, so the same protons pull on fewer electrons."],
 ["Which is smaller, K⁺ or Ca²⁺?", "Ca²⁺", ["ca2+", "ca", "ca 2+"], "Both have 18 electrons, but calcium has 20 protons pulling instead of 19."],
 ["Rank from smallest to largest: Mg²⁺, Si⁴⁺, S²⁻", "Si⁴⁺, Mg²⁺, S²⁻", ["si4+ mg2+ s2-", "si, mg, s", "si4+, mg2+, s2-", "si mg s"], "Si⁴⁺ and Mg²⁺ both have 10 electrons, Si has more protons. S²⁻ gained electrons, so it is biggest."]]
_x["ie"]["notes"] += [
 {"p": "**The ionization equation**: X(g) + energy → X⁺(g) + e⁻. The atom is a gas, energy goes in, and out come a positive ion and an electron."},
 {"p": "**Coulombic attraction** depends on two things: the size of the charges (more protons pull harder) and the distance between them (closer pulls harder). Every trend comes back to these two."},
 {"p": "The 1st ionization energy removes the 1st electron, the 2nd removes the next one, and so on. Each one takes more energy, because the same protons pull on fewer electrons."}]
_x["ie"]["cards"] += [
 ["Write the equation for ionization energy.", "X(g) + energy → X⁺(g) + e⁻", ["x + energy -> x+ + e-", "x(g) + energy -> x+(g) + e-", "atom + energy gives ion + electron"], "A gas atom takes in energy and loses one electron."],
 ["What two things decide the strength of coulombic attraction?", "size of the charges and the distance between them", ["charge and distance", "the charges and the distance", "distance and charge", "amount of charge and distance"], "More charge pulls harder, closer pulls harder."],
 ["Why does each ionization energy take more energy than the one before?", "the same protons pull on fewer electrons", ["fewer electrons for the same protons", "stronger pull on the remaining electrons", "effective nuclear charge increases", "the ion is more positive"], "After each electron leaves, the rest are held more tightly."]]
_x["groups"]["notes"] += [
 {"list": ["The **period number** is the energy level of the valence electrons: sodium (period 3) has its valence electron in level 3.",
           "Valence endings: s¹ alkali metals, s² alkaline earth, s²p⁵ halogens, s²p⁶ noble gases.",
           "**Coinage metals**: copper, silver, gold (group 11).",
           "Heaviest noble gas: radon. Heaviest alkaline earth metal: radium."]}]
_x["groups"]["cards"] += [
 ["What are the coinage metals?", "copper, silver and gold", ["cu ag au", "copper silver gold", "gold silver copper", "cu, ag, au"], "All in group 11."],
 ["What does the period number tell you?", "the energy level of the valence electrons", ["number of energy levels", "the valence energy level", "how many energy levels", "energy levels"], "Period 3 elements have their valence electrons in level 3."],
 ["Which family has valence electrons ending in s²p⁵?", "halogens", ["halogen", "group 17", "7a"], "7 valence electrons: 2 in s and 5 in p."]]
_dump_extra = {"ions": "Rank ions: more positive is smaller (Fe³⁺ < Fe²⁺); same electrons, more protons is smaller (Si⁴⁺ < Mg²⁺)",
               "ie": "Ionization equation: X(g) + energy → X⁺(g) + e⁻; coulombic attraction depends on charge and distance",
               "groups": "Period number = energy level of the valence electrons; coinage metals are Cu, Ag, Au"}

# Priority order for the check: trends first, Dec 10 naming last.
_t = COURSE["tests"][0]
_d = {tp["id"]: tp for tp in _t["topics"]}
_t["topics"] = [_d[i] for i in ["radius", "ie", "en", "react", "ions", "groups", "atoms", "history", "naming"]]
COURSE["intro"] = "Tuesday's quiz, in priority order: the trends, reactivity and ions, groups and blocks, atoms and reading the table, history and types, then naming and bonds."
_t["blurb"] = "Everything that could be on Tuesday's quiz, most likely first."

# ---- Personal: from CosmeticAura's check on Dec 6 (4 of 32). He is new to this unit, so teach first. ----
_tp = {tp["id"]: tp for tp in _t["topics"]}

_tp["radius"]["notes"].insert(0, {"fix": [
 ["The size of a molecule", "Half the distance between the nuclei of two bonded atoms", "Radius is about one atom, not a molecule. You can't see an atom's edge, so you measure nucleus to nucleus and halve it."],
 ["I don't know what Zeff or a kernel electron is", "Kernel electrons are the inner ones (every electron except the valence ones). Zeff = protons − kernel electrons.", "Chlorine: 17 protons − 10 kernel electrons = +7."],
 ["Na or Cl bigger: I don't know", "Sodium", "Same row, so same number of levels. Cl pulls with +7, Na with +1, so Cl is squeezed smaller."]]})
_tp["groups"]["notes"].insert(0, {"fix": [
 ["Period 3 vs 4: the d row is back 1, idk", "Period 3 fills 3s + 3p = 8. Period 4 fills 4s + 3d + 4p = 2 + 10 + 6 = 18.", "You had the right idea: 3d is one level behind, so it first shows up in period 4. Name the sublevels and add them."],
 ["Noble gases unreactive: I don't know", "Their outer shell is already full (an octet, or 2 for helium)", "Nothing to gain or lose, so nothing to react for."]]})
_tp["history"]["notes"].insert(0, {"fix": [
 ["Triads: idk", "Döbereiner, 1829", "Triad = three. He grouped elements in threes, like Li, Na, K."]]})

# Start radius from zero: what valence and kernel electrons are.
_tp["radius"]["lesson"].insert(0, {"teach": "**Valence electrons** are in the outermost energy level. **Kernel electrons** are all the inner ones. Sodium has 11 electrons: 2 and 8 inside, 1 outside.",
 "eg": "Na: 2, 8, 1 → 10 kernel electrons, 1 valence electron",
 "try": [["Chlorine has electrons 2, 8, 7. How many kernel electrons does it have?", "10", ["ten"]],
         ["Chlorine has electrons 2, 8, 7. How many valence electrons does it have?", "7", ["seven"]]]})
_tp["radius"]["lesson"][1]["teach"] = "**Atomic radius** is about one atom, not a molecule: half the distance between the nuclei of two neighbouring atoms that are bonded together."

_tp["groups"]["lesson"] = [
 {"teach": "The table has **7 periods** (rows) and **18 groups** (columns). Elements in a group have the same number of valence electrons, so they act alike.",
  "eg": "Li, Na, K are all in group 1 and all have 1 valence electron.",
  "try": [["How many groups does the periodic table have?", "18", ["eighteen"]]]},
 {"teach": "Each sublevel holds a set number: **s 2, p 6, d 10, f 14**. A period's length is the total of the sublevels it fills.",
  "eg": "Period 2: 2s + 2p = 2 + 6 = 8",
  "try": [["How many electrons does a d sublevel hold?", "10", ["ten"]]]},
 {"teach": "d is **one level behind**: period 4 fills 4s, then 3d, then 4p. That is why period 4 has 2 + 10 + 6 = **18**, but period 3 only 8.",
  "eg": "Period 3: 3s + 3p = 8. Period 4: 4s + 3d + 4p = 18.",
  "try": [["Which d sublevel fills in period 4?", "3d", ["3 d"]]]},
 {"teach": "**Group 1, alkali metals**: 1 valence electron, lose it very easily, react with water (more violently going down). **Group 2, alkaline earth**: 2 valence electrons, a bit less reactive because two must be removed.",
  "eg": "K reacts more violently than Na.",
  "try": [["How many valence electrons do alkaline earth metals have?", "2", ["two"]]]},
 {"teach": "**Group 17, halogens** (salt formers): 7 valence electrons, gain 1, ion is −1. **Group 18, noble gases**: full outer shell, barely react.",
  "eg": "Cl gains 1 → Cl⁻. Ne does nothing.",
  "try": [["Why are noble gases unreactive?", "full outer shell", ["full valence shell", "they have a full outer shell", "octet", "full shell", "they have an octet", "8 valence electrons"]]]},
 {"teach": "**Transition metals** (groups 3 to 12) are the d block: less reactive, with colored compounds. The two rows below are the f block: lanthanides (4f) and actinides (5f, all radioactive).",
  "eg": "Copper sulfate is bright blue.",
  "try": [["Which groups are the transition metals?", "3 to 12", ["3-12", "groups 3 to 12", "3 through 12"]]]}]

_tp["history"]["lesson"] = [
 {"teach": "**Döbereiner** (1829) grouped elements in threes with similar properties: **triads**.",
  "eg": "Li, Na, K. Cl, Br, I.",
  "try": [["What did Döbereiner call his groups of three?", "triads", ["triad"]]]},
 {"teach": "**Mendeleev** (1869) ordered elements by **atomic mass**, put similar ones in columns, and left **gaps** for elements not yet discovered. He predicted their properties.",
  "eg": "His gap below aluminum was later filled by gallium.",
  "try": [["What did Mendeleev order the elements by?", "atomic mass", ["mass", "atomic weight", "increasing atomic mass"]]]},
 {"teach": "**Moseley** (1913) used X-rays to find atomic number and ordered by **atomic number** instead. That fixed pairs like Te (52) before I (53).",
  "eg": "Te is heavier than I but has fewer protons.",
  "try": [["What did Moseley order the elements by?", "atomic number", ["number of protons", "protons", "increasing atomic number"]]]},
 {"teach": "**Periodic law**: when elements are arranged by increasing atomic number, their properties repeat in a pattern.",
  "eg": "Every row starts with a reactive metal and ends with a noble gas.",
  "try": [["The periodic law says properties repeat when elements are arranged by what?", "atomic number", ["increasing atomic number", "protons"]]]},
 {"teach": "**Metals** (left, about 80%): conduct, **malleable** (hammer into sheets), **ductile** (draw into wire), shiny, solid except mercury. **Nonmetals** (upper right): poor conductors, brittle. **Metalloids** sit on the stair step line, in between.",
  "eg": "Silicon is a metalloid, so it is used in chips.",
  "try": [["What does malleable mean?", "can be hammered into thin sheets", ["hammered into sheets", "can be hammered flat", "hammered into thin sheets", "can be hammered"]]]}]

_tp["naming"]["lesson"] = [
 {"teach": "An **ionic bond** forms when a metal **transfers** electrons to a nonmetal. The + and − ions attract. A **covalent bond** is two nonmetals **sharing** electrons.",
  "eg": "NaCl is ionic. H₂O is covalent.",
  "try": [["In a covalent bond, are electrons transferred or shared?", "shared", ["share", "sharing"]]]},
 {"teach": "Naming: metal name first, then the nonmetal with **ide**.",
  "eg": "NaCl → sodium chloride. CaO → calcium oxide.",
  "try": [["Name MgCl₂.", "magnesium chloride", []]]},
 {"teach": "Formulas: the charges must add to zero. Find the smallest total both can reach, and use subscripts.",
  "eg": "Al³⁺ and O²⁻ → total 6 → Al₂O₃",
  "try": [["Write the formula for magnesium chloride (Mg²⁺ and Cl⁻).", "MgCl2", ["mgcl₂"]]]},
 {"teach": "Transition metals can have different charges, so the name shows the charge in Roman numerals (**Stock system**).",
  "eg": "FeCl₃: three Cl⁻ = −3, so Fe is +3 → iron(III) chloride",
  "try": [["Name CuO (O is −2).", "copper(II) oxide", ["copper (ii) oxide", "copper ii oxide", "copper 2 oxide"]]]}]

_t["seed"] = {"date": "2026-12-06", "score": 13,
 "right": ["ions:c8", "groups:c0", "groups:c4", "history:c8"],
 "missed": [i for i in ["radius:c0","radius:c4","radius:c8","radius:w0","ie:c0","ie:c4","ie:c8","ie:w0","en:c0","en:c4","en:c8","en:w0","react:c0","react:c4","react:c8","react:w0","ions:c0","ions:c4","ions:w0","groups:c8","groups:w0","history:c0","history:c4","history:w0","naming:c0","naming:c4","naming:c8","naming:w0"]]}

COURSE["profile"] = "CosmeticAura scored 4 of 32 on the check on Dec 6. He is new to this unit: he did not know what Zeff, kernel electrons or atomic radius are. Teach from zero with tiny steps and everyday examples before asking. He did know period 4 has 18 elements (4s, 3d, 4p) and where the metalloids are."
COURSE["plan"] = [
 {"date": "2026-12-06", "title": "Sunday: learn it, top priority first",
  "text": "Each block is 25 minutes. Do them in order. Stop after block 4 if you run out of time: those are the most likely questions.",
  "blocks": [
   {"title": "1. The big idea, then atomic radius", "text": "Whiteboard lesson, then the radius lesson. It starts from what valence and kernel electrons are.", "go": "monday-board-trends"},
   {"title": "2. Ionization energy and electronegativity", "text": "Two short lessons. Same idea as radius, just backwards.", "go": "monday-lesson-ie"},
   {"title": "3. Reactivity and ions", "text": "Who loses electrons, who gains them, and what that does to size.", "go": "monday-lesson-react"},
   {"title": "4. Practice your misses", "text": "Mixed questions, misses first. A miss comes back until you get it.", "go": "monday-practice"},
   {"title": "5. Groups, blocks and history", "text": "Quick lessons on the lower priority topics.", "go": "monday-lesson-groups"},
   {"title": "6. Retest", "text": "New questions, no notes. Goal: 94 percent.", "go": "monday-retest"}]},
 {"date": "2026-12-07", "title": "Monday morning: misses only",
  "text": "Ten minutes before the quiz. Only what you got wrong last.",
  "blocks": [{"title": "Misses only", "text": "Mixed practice, misses first.", "go": "monday-practice"}]}]

# ---- CosmeticAura's own study loop: Read, Notes, Flashcards, Multiple choice, Brain dump ----
COURSE["loop"] = True
COURSE.pop("plan", None)
# Two day plan (quiz moved to Tue Dec 8): trends and reactivity today, the rest Monday, misses only Tuesday.
COURSE["days"] = [
 {"date": "2026-12-06", "title": "Today, Sunday", "ids": ["radius", "ie", "en", "react"],
  "text": "The four most likely topics. Finish each one through the tutor check. About 40 minutes each."},
 {"date": "2026-12-07", "title": "Today, Monday", "ids": ["ions", "groups", "atoms", "history", "naming"],
  "text": "The other four, then the retest. Short on time? Do history and naming last.", "retest": True},
 {"date": "2026-12-08", "title": "Quiz day", "ids": [],
  "text": "Misses only before class. Nothing new today."}]
COURSE["tip"] = "Take the check first. Then each topic goes: read, take notes, flashcards, a multiple choice quiz, a brain dump."
_dump = {
 "radius": ["Atomic radius is half the distance between the nuclei of two bonded atoms",
            "Kernel electrons are the inner electrons; valence electrons are the outermost",
            "Zeff = protons − kernel electrons (Cl is +7, Na is +1)",
            "Across a period radius decreases: same energy levels, higher Zeff pulls electrons in",
            "Down a group radius increases: more energy levels outweigh the extra protons",
            "Biggest atoms bottom left (near Fr), smallest top right"],
 "ie": ["Ionization energy is the energy needed to remove a valence electron (kJ/mol)",
        "Shielding: inner electrons block the nucleus, so more inner electrons makes the valence electron easier to remove",
        "Across a period ionization energy increases",
        "Down a group ionization energy decreases (farther out, more shielded)",
        "Low ionization energy means a more reactive metal (near Fr)",
        "Big jump once the valence electrons are gone (Li 520 → about 7300)",
        "Exceptions: Al is lower than Mg, O is lower than N"],
 "en": ["Electronegativity is an atom's ability to attract electrons in a bond",
        "Fluorine is highest, 4.0 on the Pauling scale",
        "Across a period electronegativity increases; down a group it decreases",
        "Closer to Fr means more metallic: metals lose electrons, nonmetals gain them",
        "Noble gases usually have no value because they rarely bond",
        "Electron affinity is different: energy released when a lone atom gains an electron"],
 "react": ["Reactive elements bond to reach an octet (8 valence electrons)",
           "Groups 1A to 3A lose electrons and become positive ions",
           "Groups 5A to 7A gain electrons and become negative ions",
           "Noble gases already have an octet, so they barely react",
           "Metals get more reactive toward Fr (down and left)",
           "Nonmetals get more reactive toward F (up and right)"],
 "ions": ["An ion has unequal protons and electrons",
          "Cation = positive, lost electrons; anion = negative, gained electrons",
          "Cations are smaller than their atom (lose an energy level, protons outnumber electrons)",
          "Anions are bigger than their atom (more electron repulsion, weaker pull each)",
          "Anion names end in ide (chloride, oxide)",
          "Charge = protons − electrons (9 p and 10 e gives −1)"],
 "groups": ["7 periods and 18 groups; a group shares valence electrons",
            "s holds 2, p 6, d 10, f 14; period 4 = 4s + 3d + 4p = 18",
            "Alkali metals (group 1): 1 valence electron, very reactive",
            "Alkaline earth (group 2): 2 valence electrons, less reactive than group 1",
            "Halogens (17): 7 valence electrons, gain 1, salt formers",
            "Noble gases (18): full outer shell, unreactive",
            "Transition metals (3 to 12) are the d block, colored compounds"],
 "history": ["Döbereiner made triads (1829)",
             "Mendeleev ordered by atomic mass and left gaps for undiscovered elements",
             "Moseley ordered by atomic number (Te before I)",
             "Periodic law: by atomic number, properties repeat",
             "Metals conduct, are malleable, ductile, shiny; mercury is liquid",
             "Nonmetals are poor conductors and brittle; metalloids sit on the stair step line"],
 "atoms": ["Proton: +, 1 amu, nucleus. Neutron: 0, 1 amu, nucleus. Electron: −, almost 0, electron cloud",
           "Atomic number = protons = electrons in a neutral atom",
           "Neutrons = rounded atomic mass − atomic number (O: 16 − 8 = 8)",
           "A box shows atomic number, symbol, name, atomic mass",
           "Find an element: go down to the period, across to the group; 7A = group 17",
           "Natural = found on Earth; synthetic = made in labs (95 and up); radioactive = gives off particles (84 and up)"],
 "naming": ["Ionic bond: metal transfers electrons to a nonmetal",
            "Covalent bond: nonmetals share electrons",
            "Ionic names: metal first, nonmetal ends in ide (magnesium chloride)",
            "Charges must add to zero (Al³⁺ and O²⁻ give Al₂O₃)",
            "Stock system: Roman numeral shows a transition metal's charge (iron(III))",
            "Metallic bond: sea of electrons around metal cations"]}
for _x in _t["topics"]:
    _x["dump"] = _dump[_x["id"]]
    if _x["id"] in _dump_extra: _x["dump"] = _x["dump"] + [_dump_extra[_x["id"]]]

# quiz questions live in quiz_bank.py so they differ from the flashcards
import os as _os, runpy as _rp
_MC = _rp.run_path(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "quiz_bank.py"))["MC"]
for _t in COURSE["tests"]:
    for _tp in _t["topics"]:
        if _tp["id"] in _MC:
            _tp["mc"] = [[q, a, [], why, wrong] for q, a, wrong, why in _MC[_tp["id"]]]

# Chemistry versions of the tutor prompts (app.html defaults are for Spanish)
COURSE["subject"] = "chemistry"
COURSE["diagrams"] = True  # tutor may add DIAGRAM: {json} lines, drawn by app.html
COURSE["tutorBase"] = "You are a patient chemistry tutor helping a 10th grade student study for a short written chemistry quiz. Write in plain English with short sentences. Do not use markdown, lists or headings. Keep it simple: at most two short sentences, then ONE clear thing for him to do, on its own last line. Use everyday words. Never ask for two things in one message. "
COURSE["judgeBase"] = "Mark the student answer the way a fair chemistry teacher would. Mark it right when it shows the right idea, even in different words. NEVER mark it wrong for spelling, capital letters, punctuation or extra correct words. If the student adds a comment after their answer, take it into account. In the feedback: do not open with Correct or Not correct, no praise words, no exclamation marks. When the answer is right keep the feedback under 15 words. "
COURSE["expl"] = "The student is confused about this question. Explain why the answer is what it is in a different way from the explanation they already saw. Use one everyday comparison or one new example element, in simple words. Then ask one quick similar question for them to try, and do not answer it. At most 90 words. "
COURSE["markrule"] = "10. When his message is an answer, your reply must START with one line that begins with MARK: followed by his answer copied word for word, with [x:word] around each wrong word or phrase (on a second miss use [x:wrong->right]), [+:word] where a key word is missing, and [ok] at the end if the answer earns the point. Never put [x:] on a right answer, and do not mark a missing + sign or unit as wrong. Then a new line with your normal short message.\n11. If his message ends with [My note: ...], that is what he was unsure about. Answer the note in one sentence before your next question."
COURSE["tutorRules"] = "\n\nRules you must follow:\n0. He is a capable 15 year old. Talk like a sharp classmate: direct and plain. No greetings, no exclamation marks, no cheerleading words, and never explain what he has already shown he knows.\n1. One short message at a time, at most 60 words, plain text, no markdown, no lists.\n2. Ask ONE question per message, then wait. Use the kinds of questions on his quiz: short written answers such as explain why radius decreases across a period, compare two elements, use Zeff, predict an ion charge, or name a compound. He has a periodic table on the quiz, so he may look things up on it.\n3. Never give the answer before he tries. If he is wrong, give a hint that points at the idea and let him try again. Only after two wrong tries give the answer, explain it in one sentence, and ask a similar question.\n4. Use only the facts in the class material below. They are correct. Do not add outside facts.\n5. Spend most of the session on his weak spots. Harder after a right answer, easier only after a miss.\n6. Accept any wording that shows the right idea. A correct trend with no reason is half right: ask him for the because.\n7. Praise only what is actually right, and say what was right.\n8. After about 12 questions, or when he says stop, finish with the 3 things he now knows and the 1 or 2 things to review tomorrow.\n"
