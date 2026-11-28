# ゴム gomu

**Elastic compute for coding agents.** From a Claude Code, Codex or DeepSeek
session, `gomu <agent> "<task>"` will run that agent as a Kubernetes Job, with
only that agent's secrets, and bring back its debrief. *Gomu* (ゴム) is
Japanese for rubber: compute that stretches when a session needs more agents
and snaps back to nothing when they finish.

**In development:** the 0.0.1 releases hold the names on PyPI while the
project is built.

## Packages

| Package | What it is | Install |
| --- | --- | --- |
| [`gomu`](packages/gomu) | The client: the CLI, the pack, and the API it speaks. Light: no Kubernetes or AWS libraries. | `uv tool install gomu` |
| [`gomu-server`](packages/gomu-server) | The server side: the service, its cluster and storage adapters, and the pod entrypoint. It depends on `gomu` at exactly its own version. | `uv tool install gomu-server` |

Both are released together, at the same version, from one tag.

## Releasing

```bash
uv build --all-packages            # dist/ gets both wheels and sdists
uv publish                         # needs UV_PUBLISH_TOKEN; uploads all four files
```

## License

[Apache 2.0](LICENSE).
