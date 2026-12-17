# Tim’s Learning Lab

Read `skills/learning-lab-publisher/SKILL.md` before working on content or deployment. The entire repository is public; `docs/` is the GitHub Pages root, not a privacy boundary.

Keep this site static and use relative URLs. No visitor write endpoints, external runtime scripts, live kernels, or connection to Thorin. Put test scripts, authoring documentation, and skills outside `docs/`. Keep topic slugs and existing dated Field notes stable. Never add bulk copies of the vault or notebook workspace.

Run `uv run --with playwright python tests/smoke.py` after `uv run --with playwright playwright install chromium`. The test starts its own loopback server. To check the public deployment, pass the verified HTTPS root with `--url`.
