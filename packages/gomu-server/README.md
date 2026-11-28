# ゴム gomu-server

**The service behind [gomu](https://pypi.org/project/gomu/)**, which runs
coding agents (Claude Code, Codex, DeepSeek) as Kubernetes Jobs. The server
holds a tenant's cluster and storage rights, creates each agent's Job and
keeps the records, so gomu clients and agents never touch the cluster or the
cloud directly.

## Status

**In development.** This first release (0.0.1) holds the name on PyPI while
the project is built; it serves nothing yet. `gomu-server` and
`gomu-server --version` say so. It is released together with `gomu`, at the
same version.

## License

[Apache 2.0](LICENSE).
