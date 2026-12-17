# Tim’s Learning Lab

A public notebook for substantial questions, small experiments, and follow-up observations. Start at the [site index](https://timgrote.github.io/tims-learning-lab/). The first lab, [Signal and noise](docs/labs/signal-and-noise/index.html), asks what changes when you measure a trader over a second rather than a year, and whether you actually know the trader has an edge.

## Skills

| Skill | When to use it |
| --- | --- |
| [Learning Lab Publisher](skills/learning-lab-publisher/SKILL.md) | Turn a worked question into a shareable lab, or append a dated Field note to an existing one. Includes verification and publication rules. |

The skill lives with the project so a new model can pick it up without access to a private vault or chat history. See [AGENTS.md](AGENTS.md) for repo conventions. Personal review skills can surface lab candidates, but aren’t required to author a lab and don’t publish on their own.

## Work on the site

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open <http://127.0.0.1:8765/>. The smoke test starts its own loopback server:

```sh
uv run --with playwright playwright install chromium
uv run --with playwright python tests/smoke.py
```

GitHub Pages serves `main:/docs`. Visitors can play with chart controls, but there are no write endpoints, server-side inputs, or live notebook kernels. A new lab is one folder under `docs/labs/` and one entry in `docs/index.html`; a quick follow-up belongs in the existing lab’s Field notes. Everything in this repository, including its Git history, is public.
