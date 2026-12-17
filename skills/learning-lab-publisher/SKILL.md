---
name: learning-lab-publisher
description: Use when Tim publishes or annotates a learning lab.
version: 1.0.0
author: Tim Grote and Kim
---

# Learning Lab Publisher

## When to Use

Use for “make this a shareable lab,” “publish this lab,” or “add a Field note to [topic].” Those requests authorize the named public change. “Draft” or “preview” stops before the public commit. A book discussion, daily review, or lab candidate is not permission to publish. Don’t turn every takeaway into a lab: use a lab when research, a worked example, or an experiment helps someone understand a substantial question. A follow-up can be three sentences.

## Author

1. Read the repo’s `AGENTS.md`, `README.md`, and index. Reuse the topic’s existing `docs/labs/<slug>/` if there is one. Use the owner’s words as a starting point, not an excuse to dump a transcript. Keep assumptions separate from observations and cite original sources where possible.
2. For a new lab, add a short lesson and index entry. Include the question, the experiment or worked example, what it does not establish, and sources. Use an interactive chart or a notebook only when it earns its keep. Define abbreviations near the controls and make definitions reachable without hover. Use the shared tokens in `docs/assets/site.css` for palette and typography, including inside chart iframes. Keep the chart stylesheet link relative so the direct chart URL works too. Avoid hard-coding a second theme inside a widget.
3. For a Field note, append a dated `article.field-note` under the existing Field notes heading. Use an ISO date on `<time datetime="YYYY-MM-DD">`; use the author’s local date unless the user specifies otherwise. Preserve existing text, topic URL and earlier notes. A small correction can amend a lesson, but should not rewrite historical observations silently.
4. Never add private notes, work data, tokens, bulk notebook folders, or raw chats. Review the code, metadata and outputs of notebook downloads. Strip outputs and execution counts unless the specific output is necessary and reviewed. Run notebook code privately, not on Pages. The entire Git history and repository are public, not just `docs/`.

## Check and publish

1. Inspect the staged diff and file list for unintended changes. Serve locally and run the README smoke test. For new interactive lessons, verify baseline and boundary values independently, keyboard access, narrow layout, reset and no extra network traffic on input changes. Add a test if the existing smoke test does not cover the new seam.
2. For an authorized public change, publish through Git to the configured GitHub Pages branch. Keep write credentials out of browser code and use repo-scoped permissions where available. Public chart inputs are client-side only; never add an endpoint to Thorin.
3. Verify the deployed revision, then open `https://timgrote.github.io/tims-learning-lab/` and the exact changed page without GitHub auth. Follow the index and asset links and check the new text. Report deployment failures or pending state as such. Reverting a commit does not make a secret private again.
4. If useful and authorized, put the verified public URL in the relevant private book or research note and an existing relevant daily entry. Do not create a journal entry solely for the backlink. Keep publishable learning notes canonical on the site.
