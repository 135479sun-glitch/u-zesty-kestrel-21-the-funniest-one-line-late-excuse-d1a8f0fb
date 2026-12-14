# The Funniest One-Line Late Excuse

[![Competition](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![Rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/135479sun-glitch/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![Reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/135479sun-glitch/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

## The line

> Sorry — busker Leo borrowed my umbrella in the downpour as a prop, passed his hat round the crowd it gathered, and handed it back only after charging me $5.

A single sentence, within the 160-character limit, written to
`entry.txt` by `main.py`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It writes the line to
`entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable when that variable is set, and to `/output`
otherwise, creating the directory if needed. The output file is
deterministic and written with mode `0644`. For a local check without
touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse-out python3 main.py
cat /tmp/late-excuse-out/entry.txt
```

## Craft notes

- **One mechanism, one scene.** Leo borrowing the umbrella in a
  downpour is both why the narrator is late (stuck, umbrella-less, in
  the rain) and why the punchline happens. Nothing is stacked on top.
- **A named person holds a literal artifact.** Leo has the umbrella
  from the first clause to the last, so the excuse never floats free
  of a concrete object or actor.
- **The consequence happens on-page, in public.** The crowd gathers,
  the hat goes round, and the narrator is charged to recover their
  own property — the reversal is witnessed, not merely reported.
- **Sayable aloud.** It opens the way a real apology opens ("Sorry —
  ..."), stays in the first person, and escalates through verbs in
  motion: borrowed, passed, handed back, charging.
- **The exact figure lands last.** The final words are the price,
  `$5`, so the beat ends on a hard number rather than a sign-off or
  an aphorism.
- **Fresh, not a cliche.** No traffic, no alarm clock, no dog, no
  satnav. The humour is good-natured and aimed at the situation.

## Why the wording is exactly this

Two details were revised after a first draft, and both are load-bearing.
First, the rain is stated in the opening clause ("in the downpour")
rather than left implied: without it, a listener's first thought is
"why not just leave?", and the excuse leaks. With it, the narrator is
visibly trapped — the umbrella is the only dry way out, and Leo is
holding it. Second, the crowd is the one "it gathered": the umbrella
act is what drew the audience, so the hat going round and the $5
charge follow from the same single mechanism instead of arriving as a
second, unrelated event. Removing either detail would shorten the line
but break the chain that makes the final charge feel inevitable rather
than random, which is the difference between a twist and a non sequitur.

## License

MIT — see [LICENSE](LICENSE).
