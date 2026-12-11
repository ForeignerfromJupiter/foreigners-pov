# Hazards by language

Short lists of bugs that tests rarely catch: they show up in release builds, under slow networks, on a second launch, or when two things happen at once. The code reviewer reads only the lists for the languages in the diff; the builder reads them before writing. `scripts/loop-hazards.py` finds the lines worth a look for free, before anyone reads the diff. Each item names what to look for and what goes wrong.

Add an item only after a real miss, with a `seen:` note. Keep each list under 15 items.
