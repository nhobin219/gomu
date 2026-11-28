# ゴム gomu

**Elastic compute for coding agents.** From a Claude Code, Codex or DeepSeek
session, `gomu <agent> "<task>"` will run that agent as a Kubernetes Job, with
only that agent's secrets, and bring back its debrief: its final report, the
pull requests it opened, and where its transcript and artifacts are. Dispatch
several at once and they run in parallel on the cluster instead of your
machine.

*Gomu* (ゴム) is Japanese for rubber: compute that stretches when a session
needs more agents and snaps back to nothing when they finish.

## Status

**In development.** This first release (0.0.1) holds the name on PyPI while
the project is built; it does not dispatch anything yet. `gomu` and
`gomu --version` say so.

```bash
uv tool install gomu
gomu --version
```

## License

[Apache 2.0](LICENSE).
