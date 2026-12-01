# Awesome Agentic Intelligence

Capability references, runnable acceptance fixtures and original recipes for acquiring evidence, evaluating the output and executing the smallest useful workflow.

## Choose by outcome

| Outcome | Start with | Evaluate when coverage is missing |
|---|---|---|
| Discover a skill or an MCP server | [Agent Skills directory](https://skills.sh/) and [MCP Registry](https://registry.modelcontextprotocol.io/) | Inspect the pinned source, package license, scopes and startup hooks. |
| Acquire public web evidence | A native API or a documented feed | Compare managed acquisition and focused extraction on the same URLs and required fields. |
| Verify commercial claims | A dated first-party pricing page or public filing | Use search for candidate evidence and verify disagreements on primary sources. |
| Detect competitive changes | Release feeds or API snapshots | Define material fields and normalize timestamps before comparing. |
| Find a creative outlier | Equal-age views from a channel cohort | Test acquisition coverage and carry unknown paid status or impressions forward. |
| Break down a video | Authorized clip, timed transcript and inspected frames | Scope observations to the modalities you actually inspected. |
| Execute a recurring integration | Existing n8n or an application-owned durable workflow | Inject a bounded transient error and replay one duplicate before scheduling. |

[Curated sources with pinned license evidence](catalog.json) link to upstream projects. A repository license covers its own material according to its terms. Check each linked template, dependency, Actor and source dataset before reuse.

## Run the benchmark controls

```bash
python docs/awesome-agentic-intelligence/benchmark.py
```

Six synthetic fixtures cover creative intelligence, commercial research, competitive intelligence, web acquisition, video analysis and workflow execution. The command evaluates known-good and known-bad controls. Use the same scorer on an independently produced output normalized to the fixture keys:

```bash
python docs/awesome-agentic-intelligence/benchmark.py --case web-main-content --output result.json
```

Report mandatory acceptance, matched/expected fields, coverage, wall latency, attempts, provider charge, cost per accepted output, maintenance and data-rights disposition. Record the source revision, exact query and output scope. Evaluate technical acceptance separately from the rights check. For live comparisons, use the same endpoint, retry policy and normalized contract, record multiple attempts, and separate published estimates from actual charges.

## Recipes and evidence

### Read repository identity

Evidence status: tested with one live request per route.

Use the [GitHub repository endpoint](https://api.github.com/repos/apify/mcpc). Preserve full repository name, default branch and visibility. Compare a native connector to a managed wrapper using exactly those fields. Choose the native route when those fields satisfy the job. See the [smoke receipt](benchmark-receipts.json) for the observed sample.

### Assess main-content extraction

Evidence status: tested with two live documents and synthetic scoring controls.

Use the shared HTML fixture offline to check the required heading, canonical URL, body and absence of boilerplate. An authorized live sample can add separate document and wrapper status checks. Choose an owned static fixture for repeated testing. A title in metadata and a title in the body are different output contracts. Preserve each in its own field and measure both.

### Stage a workflow

Evidence status: reviewed. Synthetic scoring controls passed. Runtime execution is pending.

Pass the same synthetic idempotency key through a local or isolated workflow twice. Induce one transient failure in the test adapter, permit one retry, and check one persisted output plus zero external sends. Review credential requirements and keep workflow templates disabled until their behavior is verified.

## Contributing

Open an issue or pull request with an outcome, upstream revision, exact license link, expected data, current alternatives and an independently reproducible result. For source defects, supply a minimal fixture upstream. Record sponsored placement and affiliate relationships separately from evidence. This edition uses direct upstream links.
