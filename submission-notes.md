# Daily Reflection Tree — Submission Notes

## What was built
This submission includes:

- `tree/reflection-tree.json`  
  The deterministic reflection tree data in JSON form.

- `docs/daily-reflection-tree.svg`  
  A visual overview of the tree structure.

- `tools/reflection_runner.py`  
  A small CLI runner that walks the tree deterministically from fixed answers.

## Assignment interpretation
The assignment asks for a deterministic reflection agent with no LLM at runtime. I treated this as a rule-based flowchart:

- each question has fixed answer options
- each answer maps to a known next node
- decisions route based on precomputed signals
- the same answer path always produces the same traversal

## Tree design
The tree follows the required axis order:

1. locus
2. orientation
3. radius

Then it adds:
- a revisit/integration step
- a commitment step
- a final summary

## Node counts
Verified in the JSON file:

- 47 total nodes
- 8 question nodes
- 8 decision nodes
- 24 reflection nodes
- 5 bridge nodes
- 1 summary node

This satisfies the minimum requirements stated in the brief.

## Why the runner is deterministic
The CLI runner does not generate text or classify free-form responses. It only:

- loads the JSON tree
- accepts fixed answers
- follows the next-node pointers
- prints the prewritten reflections and summary

That keeps the product deterministic and LLM-free at runtime.

## Design trade-offs
### What I optimized for
- clear branching logic
- explicit axis separation
- enough depth to satisfy the node-count requirement
- simple runner implementation

### What I would improve with more time
- richer visual layout for every branch
- better persistence of traversal state
- exportable transcript/summary output
- a more polished UI instead of a CLI

## How to run
Use the runner with comma-separated answers:

```bash
python tools/reflection_runner.py --answers A,B,A,B,A,B,A,B
```

If answers are omitted, the runner asks interactively.

## Submission takeaway
This is not an AI chatbot. It is a deterministic reflection system built from a structured tree and a simple traversal engine.
