# Open Workflow Skills

Twelve portable skills for building, checking and handing off work with an AI assistant. Start with a single `SKILL.md` and use the examples in its folder. The two optional validators use Python's standard library and work offline.

| For this job | Start here |
| --- | --- |
| Define what would count as success and when to stop revising | [Functionalism](skills/functionalism/SKILL.md) |
| Explore a research idea | [Scientific Voice](skills/scientific-voice/SKILL.md) and [Hypothesis Workshop](skills/hypothesis-workshop/SKILL.md) |
| Pre-register a test or audit an empirical claim | [Preregistration Review](skills/preregistration-review/SKILL.md) or [Scientific Audit](skills/scientific-audit/SKILL.md) |
| Match writing to evidence or hand a check to another reader | [Claims and Writing](skills/claims-and-writing/SKILL.md) or [Reproducible Handoff](skills/reproducible-handoff/SKILL.md) |
| Coordinate a bounded task and independent review | [Harmonizer](skills/harmonizer/SKILL.md) |
| Turn a request into a deliverable and check completion | [Owl Factory](skills/owl-factory/SKILL.md) |
| Record what someone has actually confirmed about a topic | [Knowledge Mapper](skills/knowledge-mapper/SKILL.md) |
| Choose questions that matter to a decision | [Responsible Co-Cognition](skills/responsible-co-cognition/SKILL.md) and its optional [Codify Your Cognition](skills/codify-your-cognition/SKILL.md) companion |

## Use a skill

Clone or download the repository. In a host that supports skill directories, add the chosen folder under `skills/` to that host's skill location with its `references/` and `scripts/` intact. The scientific skills refer to each other by sibling directory name. To use the scientific suite, keep its six directories side by side. In a plain chat, supply the selected `SKILL.md` and only the references needed for the task.

For a first handoff, agree a revision and a criterion with the reviewer. The reviewer records what they checked. Run the review checker on the two JSON files. A passing record is ready for human review; the checker only knows what the records say.

```sh
python -B skills/harmonizer/scripts/check_review.py contract.json review.json
```

Knowledge Mapper uses separate files for a draft and the person's confirmations. If an entry is unconfirmed, the checker leaves it out of the accepted map. A generic template is included. Store completed maps and real examples in a private location selected by the person.

```sh
python -B skills/knowledge-mapper/scripts/check_map.py draft.json confirmations.json
```

To try both tools using synthetic records, run `python -B -m unittest discover -s tests -v` with Python 3.10 or later. The tests also verify the skill file digests and local documentation links.

## Editions and license

The standalone editions of Functionalism, Mira Bouncer's six scientific skills, Harmonizer, Owl Factory, Knowledge Mapper, and Responsible Co-Cognition are included. Knowledge Mapper also ships with Responsible Co-Cognition; the identical files appear here once. Codify Your Cognition comes from the public cockpit and its onboarding link points to the matching public revision. The cockpit maintains editions of the workflows integrated with the larger runtime. [Harmonizer Protocol and Human AI Cockpit](https://github.com/kupitzc/harmonizer-protocol)

[SOURCES.json](SOURCES.json) records the original package, revision, path, source SHA-256 and published SHA-256 for each skill file. Hash the raw bytes using the supplied LF line endings. Copyright 2026 Colin N. Kupitz. The owner releases these instructions, blank templates, scripts and synthetic checks under the [Apache License 2.0](LICENSE).
