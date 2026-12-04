# SparkAgent V3.8

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24810521.svg)](https://doi.org/10.5281/zenodo.24810521)
[![Paper](https://zenodo.org/badge/DOI/10.5281/zenodo.24810529.svg)](https://doi.org/10.5281/zenodo.24810529)


Recognition starts from one operation: two units are the same if and only if
their bytes are identical. On top of it the system records indexes, gaps,
negation with reasons, re-affirmation, similarity groups, variables, problems,
and methods. One value rule binds every action: closing a gap is worth +2,
opening a contradiction is worth −1, and nothing else is worth anything.

Three questions are kept apart:

```text
match            is this the same reading?        bytes
same kind        is this the same kind of thing?  appearance
same individual  is this the same one?            trajectory, sound, touch
```

Two identical spheres are same kind and not the same individual. That is not a
contradiction; a thing that changed appearance and kept its trajectory is.

## What is here

```text
Body/v3b.py      the store: zones, exact matching, gaps, negation,
                 re-affirmation, similarity groups, wholes, variables,
                 problem ledger, direction, relations, subject by reference
Body/field.py    encoder: pixels -> fixed-length units
Body/lexicon.py  the external vocabulary
world_v2.py      a small 3D world: colour, sound, touch, wind, limbs
probe_engine.py  sensors -> channels -> symbols
expr.py          expression layer: names, sentences, checking
social.py        two agents: joint reference by shared action
tests/           113 unit tests
run_*.py         the experiments quoted in RESULTS
demo_v38.py      the demo
```

## Optional tests (social)

```bash
python run_three_agents.py   # three agents, two sources: same kind vs same one
python run_voice.py          # per-agent voices, learning to understand each other
python run_value_base.py     # +2/-1 as the only value: switching actions
python run_both_social.py    # glass that needs two, spheres that vanish, voices
python run_rooms.py          # three rooms, no goal, language through walls
python run_first_voice.py    # a first sound that is a reflex, then a choice
```

None of these need a display; they print numbers.

## Quick start

```bash
pip install -r requirements.txt
python -m unittest discover -s tests
python run_relations.py
python run_multimodal_id.py
python run_knowledge_only.py
```

## Status

Research prototype. All sensors are simulated. No hardware has been attached.

## License

AGPL-3.0-or-later.
