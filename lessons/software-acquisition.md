# Choose tools before downloading

Use when: fetching tools, dependencies, plugins, models, assets or images, including hidden transfers on first use, builds and cache refreshes.

1. Check for a compatible local tool or built-in feature. Compare the simplest viable alternatives on quality, maintenance, license, privacy and total cost. Reuse compatible options. Check exact asset, version and cache offline first. Prefer a trusted local path or documented offline mode. If fallback may download outside scope, hold that step.
2. Before downloading, briefly name the item, purpose, source and why it is needed. Group routine restores. Include material size, cost, persistence, permissions and data transfers. Say what you verified and what remains unknown. Never guarantee safety.
3. Check exact package identity, publisher and version against trusted sources. Prefer locked versions and verify available signatures or trusted hashes before execution. Inspect relevant advisories, indirect changes and install scripts. Stop on integrity failures. Never bypass OS protections or pipe remote scripts into a shell.
4. Stay within approval. Require explicit authorization for system changes, elevated access, persistent services, external data sharing or significant spend or storage. Ask once for uncovered effects. Prefer isolated, reversible installs.
5. Verify the tool works. Mention lasting changes and how to undo them. Clean up only authorized, task-owned leftovers.

**Example.** “The editor lacks the requested encoder. I can use a project-local FFmpeg build from the approved registry. I verified the package identity and will check its signature before running it. Your footage stays local.”

**Check.** Try a valid, missing and invalid cache in an isolated fixture. With downloads prohibited only the valid asset should load. Check for attempted transfers even on failure. [Whisper's model loader](https://github.com/openai/whisper/blob/main/whisper/__init__.py) illustrates why the installed package alone is insufficient.

[Dependency review](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review) · [Provenance limits](https://docs.npmjs.com/generating-provenance-statements/)
