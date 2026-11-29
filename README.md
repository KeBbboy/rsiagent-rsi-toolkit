# RSIAgent Toolkit

This PenguinHarness plugin adapts the Curriculum, Actor and Verifier roles from
[RSIAgent](https://arxiv.org/abs/2609.15364). The Skill plans a broad exploration
wave, directs focused practice, and freezes evidence-backed memory for held-out
tasks. The deterministic Quick Start uses the Python protocol core and scripted
roles. It exercises exploration, practice and read-only memory reuse without a
model or external services.

Install the release tarball using PenguinHarness 0.2.20 or a compatible version,
then open the RSIAgent Toolkit card and select Quick Start. Running the bundled
demo requires Python 3.10+ and permission to start it. During a benchmark run,
the Skill uses the tools and environment the benchmark and operator configure.
The plugin registers no MCP server. Any filesystem and process isolation needed
for a real run must be provided by the host and verified separately.

To build the tarball, use Node.js 24, run `npm ci`, and then `npm pack`. The
pack step generates `ifaces.json` from `src/index.ts`.

For benchmark runs, record the model version, task split, budgets, and baseline
and evolved scores. The evaluation must use held-out tasks without updating
the frozen memory. The Skill adapts the exploration procedure to the benchmark's
environment rules and does not reproduce the paper's VM runtime.
