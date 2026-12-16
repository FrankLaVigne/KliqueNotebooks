<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://klique.ai/assets/images/klique-logo-white.svg">
    <img alt="Klique" src="https://klique.ai/assets/images/klique-logo-black.svg" height="48">
  </picture>
</p>

<p align="center"><img src="images/banner.svg" alt="Klique: the control plane for enterprise AI. Route, govern, orchestrate, run anywhere." width="100%"></p>

# KliqueNotebooks

A hands-on guide to model endpoints and developer sessions on [Klique](https://klique.ai/docs/latest/). Deploy a model with [vLLM](https://docs.vllm.ai/), call it through the AI Application Gateway, govern its usage and cost through the LLM Gateway, and run a tool-using agent. Or start with managed JupyterLab, SSH, VS Code, Claude Code, and Claude Desktop sessions, then choose projects such as a governed playground, repository RAG, agent debugging, model evaluation, resumable training, ComfyUI, image classification, data-quality experiments, time-series forecasting, anomaly detection, or notebook reports.

This is not a vLLM tutorial. Klique runs vLLM for you; Sections 01–04 turn a model name into a governed endpoint, Sections 05–13 cover developer sessions on managed compute, Sections 14–16 deploy Klique's built-in Gemma, Nemotron, and Qwen models, and Section 17 is a planned Cloud Bursting section that currently holds skeleton notebooks only.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/platform-dark.svg">
    <img src="images/platform-light.svg" alt="Klique as a distribution hub: AI requests and workloads arrive, Govern checks them and holds anything over quota, Route labels requests with the right model, Orchestrate loads workloads onto the right compute, and they ship to models or compute" width="100%">
  </picture>
</p>

## Structure

| Section | Directory | Topic |
|---------|-----------|-------|
| 00 | [Orientation](00_Orientation/00_Orientation.ipynb) | Two learning paths, scope, mental model, prerequisites, and setup. Read this first. |
| 01 | `01_vLLM/` | Deploy a model with vLLM on Klique, generate a gateway token, and test the endpoint. Optional follow-ons: [01b](01_vLLM/01b_Stream_and_Measure_Performance.ipynb) streaming, latency, and concurrency; [01c](01_vLLM/01c_Structured_Output_and_Tool_Calling.ipynb) JSON-schema output and tool calling; [01d](01_vLLM/01d_Tune_and_Relaunch_a_Deployment.ipynb) tuning vLLM arguments and relaunching |
| 02 | `02_LLMGateway/` | Call an existing gateway, try [02b Simple Setup](02_LLMGateway/02b_Configure_LLM_Gateway_with_Simple_Setup.ipynb), then explore [02c Models and Routed Resources](02_LLMGateway/02c_Models_and_Routed_Resources.ipynb). 02d introduces semantic routing; its hands-on lab is planned |
| 03 | `03_Governance/` | Read usage, price your vLLM Resource, set a request rate limit and a wallet budget, and write a client that handles each kind of rejection |
| 04 | `04_Agents/` | Build a small tool-using agent whose every step is metered, rate-limited, and budgeted by the LLM Gateway |
| 05 | [`05_Jupyter/`](05_Jupyter/README.md) | JupyterLab introduction plus 13 executable labs: MNIST/EMNIST, experiments, drawing, robustness, RAG, CPU/GPU timing, reports, bike demand, telemetry, Fashion-MNIST, and CSV/SQL. Intro deployment checks remain TODOs |
| 06 | [`06_SSH/`](06_SSH/06a_Running_an_SSH_Session.ipynb) | [SSH introduction](06_SSH/06a_Running_an_SSH_Session.ipynb), then [manually install ComfyUI](06_SSH/06b_Install_ComfyUI_in_an_SSH_Session.ipynb) and generate images through its UI and API |
| 07 | [`07_VSCode/`](07_VSCode/07a_Running_VS_Code.ipynb) | Remote IDE introduction, then five hands-on labs: governed playground, repository RAG, agent debugging, model evaluation, and resumable training |
| 08 | [`08_ClaudeCode/`](08_ClaudeCode/08_Running_Claude_Code.ipynb) | Running Claude Code: use a managed coding agent, review changes, and inspect usage; try [08B Claude Web Terminal](08_ClaudeCode/08b_Running_Claude_Web_Terminal.ipynb) for a browser terminal |
| 09 | [`09_ClaudeDesktop/`](09_ClaudeDesktop/09_Running_Claude_Desktop.ipynb) | Running Claude Desktop: open the hosted desktop app, try a small task, and clean up |
| 10 | [`10_Hermes/`](10_Hermes/10a_Running_Hermes_Agent.ipynb) | Running Hermes Agent: launch the Hermes app on an LLM Gateway endpoint, explore its terminal UI, and stop the session; then [10B · Run a Governed Hermes Workflow](10_Hermes/10b_Run_a_Governed_Hermes_Workflow.ipynb), comparing pasted notes with local-file tools, evidence-cited briefs, telemetry and an optional isolated rate-limit checkpoint |
| 11 | [`11_VMRemoteDesktop/`](11_VMRemoteDesktop/11a_Running_a_Virtual_Machine_Remote_Desktop.ipynb) | Running a Virtual Machine Remote Desktop: launch a VM with a browser desktop, inspect the machine, create a file, read the idle settings, then stop and restore |
| 12 | [`12_Codex/`](12_Codex/12a_Running_Codex.ipynb) | Launch Klique Codex on an LLM Gateway Profile, generate and verify a primes script, check token usage, then stop and restore the workspace |
| 13 | [`13_OpenCode/`](13_OpenCode/13a_Running_OpenCode.ipynb) | Launch Klique OpenCode, direct a small coding task, and review the results |
| 14 | [`14_Gemma/`](14_Gemma/14a_Running_Gemma.ipynb) | Deploy a Gemma model with the built-in Gemma app, call it with `llm_test.py`, and work inside its context length |
| 15 | [`15_Nemotron/`](15_Nemotron/15a_Running_Nemotron.ipynb) | Deploy a Nemotron model with the built-in Nemotron app and compare replies with reasoning on and off |
| 16 | [`16_Qwen/`](16_Qwen/16a_Running_Qwen.ipynb) | Deploy a Qwen model with the built-in Qwen app and watch how its streamed reply arrives |
| 17 | [`17_CloudBursting/`](17_CloudBursting/17a_Cloud_Bursting_Overview.ipynb) | **Planned; skeleton notebooks only.** [17A](17_CloudBursting/17a_Cloud_Bursting_Overview.ipynb) provider-neutral overview, separating connecting cloud workers from automatically bursting workloads to cloud capacity; [17B](17_CloudBursting/17b_Cloud_Bursting_with_AWS.ipynb) AWS; [17C](17_CloudBursting/17c_Cloud_Bursting_with_GCP.ipynb) GCP; [17D](17_CloudBursting/17d_Cloud_Bursting_with_Azure.ipynb) Azure, planned and unverified. No provider workflow has been tested yet |

## The Path

The vLLM endpoint in Sections 01–04 follows this path. Other gateway Resources can point to external providers without a vLLM deployment:

```
Model → vLLM Model Deployment → Model Endpoint → AI Application Gateway → LLM Gateway
 └──────────────── Section 01 ─────────────────────────────────────┘     └── Section 02 ──┘
```

Sections 03 and 04 build on the governed endpoint: 03 caps what it can cost, and 04 runs an agent through it.

Sections 05–13 add developer sessions on managed compute. They can be taken independently of the endpoint labs; their introductory exercises do not require launching a model deployment. The sequence is [JupyterLab](05_Jupyter/05a_Running_Jupyter_Lab.ipynb) → [SSH](06_SSH/06a_Running_an_SSH_Session.ipynb) → [VS Code](07_VSCode/07a_Running_VS_Code.ipynb) → [Claude Code](08_ClaudeCode/08_Running_Claude_Code.ipynb) → [Claude Desktop](09_ClaudeDesktop/09_Running_Claude_Desktop.ipynb). Section 10 launches [Hermes Agent](10_Hermes/10a_Running_Hermes_Agent.ipynb) from Klique Applications against an LLM Gateway endpoint. Section 11 launches a [Virtual Machine Remote Desktop](11_VMRemoteDesktop/11a_Running_a_Virtual_Machine_Remote_Desktop.ipynb) for work that needs a full desktop. Section 12 introduces [Codex CLI](12_Codex/12a_Running_Codex.ipynb) with a small Python exercise, a token-usage check, and a stop and restore. Section 13 introduces [OpenCode](13_OpenCode/13a_Running_OpenCode.ipynb) as another managed coding client. You may also choose the interface you need. Section 05 retains a first-lesson launch scaffold with explicit deployment/screenshot TODOs, then adds 13 runnable, offline-first data and ML lessons. Passing local checks does not establish live Klique launch or restoration.

Sections 14–16 return to model endpoints. Each one launches a **Built-in Models** app, [Gemma](14_Gemma/14a_Running_Gemma.ipynb), [Nemotron](15_Nemotron/15a_Running_Nemotron.ipynb), or [Qwen](16_Qwen/16a_Running_Qwen.ipynb), which runs vLLM with a preset Klique has tested, so there is no recipe to copy as in Section 01. All three use the same command-line client, `llm_test.py` at the repository root, and can be taken in any order. Each needs a queue with a GPU that meets the chosen model's requirement.

Section 17 is a planned section on cloud capacity. Its four notebooks are skeletons with a title, purpose, and TODOs: a provider-neutral [overview](17_CloudBursting/17a_Cloud_Bursting_Overview.ipynb), then [AWS](17_CloudBursting/17b_Cloud_Bursting_with_AWS.ipynb), [GCP](17_CloudBursting/17c_Cloud_Bursting_with_GCP.ipynb), and [Azure](17_CloudBursting/17d_Cloud_Bursting_with_Azure.ipynb). They contain no setup steps. Connecting cloud workers is not the same as automatically bursting workloads to cloud capacity, and the overview does not claim the second is supported. Azure support is unverified.

### Explore Data in JupyterLab

The [Section 05 support guide](05_Jupyter/README.md) indexes all 13 standalone notebooks, dependency setup, data provenance, optional downloads, and offline validation commands.

- [05b: Explore MNIST](05_Jupyter/05b_Explore_MNIST.ipynb), [05c: Train a Digit Classifier](05_Jupyter/05c_Train_a_Digit_Classifier.ipynb), and [05d: Explore EMNIST](05_Jupyter/05d_Explore_EMNIST.ipynb).
- [05e: Compare Experiments](05_Jupyter/05e_Compare_Experiments.ipynb), [05f: Draw a Digit](05_Jupyter/05f_Draw_a_Digit.ipynb), and [05g: Data Quality and Robustness](05_Jupyter/05g_Test_Data_Quality_and_Robustness.ipynb).
- [05h: Ask Public Documents](05_Jupyter/05h_Ask_Public_Documents.ipynb), [05i: Benchmark CPU and GPU](05_Jupyter/05i_Benchmark_CPU_and_GPU.ipynb), and [05j: Create an Experiment Report](05_Jupyter/05j_Create_an_Experiment_Report.ipynb).
- [05k: Forecast Bike Demand](05_Jupyter/05k_Forecast_Bike_Demand.ipynb), [05l: Detect Telemetry Anomalies](05_Jupyter/05l_Detect_Telemetry_Anomalies.ipynb), [05m: Fashion Similarity](05_Jupyter/05m_Explore_Fashion_Similarity.ipynb), and [05n: Clean Messy Data](05_Jupyter/05n_Clean_Messy_Data.ipynb).

CPU and offline fixtures are the defaults. Real MNIST/Fashion-MNIST downloads are explicit; EMNIST's roughly 562 MB archive has a separate large-download opt-in. [Dataset sources and licenses](05_Jupyter/DATASETS.md) remain distinct from the repository MIT license. Named digits/synthetic fallbacks are workflow exercises, not evidence of performance on the requested real dataset. ClearML, CUDA, widget rendering, and gateway generation are optional integrations.

### Build Something in VS Code

All five follow-on notebooks live alongside the introduction in `07_VSCode/`. They are guided Markdown walkthroughs with runnable Python files, offline tests, prerequisites, expected checkpoints, troubleshooting and cleanup.

| Lab | What you build | Live access needed |
|---|---|---|
| [07b: Governed AI Playground](07_VSCode/07b_Build_a_Governed_AI_Playground.ipynb) | Gradio app with selectable gateway aliases, response metadata and optional Gradio Launcher deployment | Gateway for live responses; approved browser route for UI access |
| [07c: Chat with This Repository](07_VSCode/07c_Chat_with_This_Repository.ipynb) | Local TF-IDF retrieval over allowlisted documentation, bounded context and checked citations | Gateway only for optional answer generation |
| [07d: Debug an Agent](07_VSCode/07d_Debug_an_Agent.ipynb) | Part 04-style agent in a normal module, mocked tests and a VS Code breakpoint exercise | None for tests; gateway for an optional bounded live run |
| [07e: Run a Model Bake-Off](07_VSCode/07e_Run_a_Model_Bake_Off.ipynb) | Versioned question suite, bounded comparisons, JSONL/CSV results and quality/latency plot | Two permitted profile aliases for live comparison |
| [07f: Train, Stop, Restore, Continue](07_VSCode/07f_Train_Stop_Restore_Continue.ipynb) | Small image classifier with full checkpoints and explicit restart in a restored workspace | CPU works offline; approved compatible GPU is optional |

The live gateway labs use explicit `KLIQUE_PROFILE` and `KLIQUE_MODEL_ALIASES` settings in addition to the existing endpoint URL and gateway token. See [`gateway.env.example`](07_VSCode/gateway.env.example). Aliases are profile names, not necessarily the direct endpoint's `KLIQUE_MODEL`. Live model calls require `--live`; fixtures and local tests do not contact the gateway.

Install [`requirements.txt`](07_VSCode/requirements.txt) for 07b–07e and the appropriate approved PyTorch build plus [`requirements-training.txt`](07_VSCode/requirements-training.txt) for 07f. Generated results/checkpoints belong in the ignored `lab_outputs/` directory under the persistent workspace, not Git. A workspace snapshot can contain ignored secrets; use approved secret provisioning and review snapshot access.

See [Part 07 support files and verification](07_VSCode/README.md) for commands and the exact scope of local testing.

The second SSH notebook is an end-to-end [manual ComfyUI lab](06_SSH/06b_Install_ComfyUI_in_an_SSH_Session.ipynb): verify GPU compatibility, download a checked SD 1.5 checkpoint, start a loopback-only server, generate an image in the browser, then export and run the workflow through its API. A setup script downloads and verifies the checkpoint and writes the lab workflow. A client script, run from the repository clone in the session, sends the repository's `workflow_api.json` through the API with an image prompt you choose. The lab was first tested on an NVIDIA DGX Spark (GB10, ARM64, CUDA 13.0), and it includes notes for that hardware. It requires administrator-confirmed SSH forwarding and an appropriate GPU environment.

## Getting Started

### Prerequisites

For the endpoint labs (Sections 01–04):

- Python 3, JupyterLab, and `requests` installed in the selected notebook environment
- A Klique WebApp login
- A Klique queue with a GPU agent, and a project you can launch into
- A machine that can reach the model endpoint's network

For Sections 05–16, follow each notebook's app-specific prerequisites. They require permitted apps, projects, compute queues, and approved environments; the Claude and Hermes exercises also require your organization's provider/account setup.

### Setup

1. Clone the repo:

   ```
   git clone https://github.com/FrankLaVigne/KliqueNotebooks.git
   ```

2. Read [Orientation](00_Orientation/00_Orientation.ipynb), then choose a path. For endpoint labs, follow 01a → 02a → 02b → 02c → 03 → 04; 01b–01d are optional after 01a, 02b can be skipped if you cannot configure the gateway, and 02d is currently a concept placeholder. For developer sessions, choose an introduction in 05–13, then follow the prerequisites of any project you select. For a built-in model, choose 14, 15, or 16. Section 17 has no runnable steps yet. You do not need to run every section first.

3. For the endpoint path, create a `.env` file in the project root in Section 1.6. The endpoint notebooks read it through `config.py`:

   ```
   KLIQUE_BASE_URL=https://<your endpoint>/v1
   KLIQUE_MODEL=<your Model Endpoint Name>
   KLIQUE_GATEWAY_TOKEN=<your AI Application Gateway token>
   ```

   Sections 02–04 reuse that gateway token. For the existing endpoint labs, `config.py` derives the LLM Gateway URL as `<same-host>/llm`. For Simple Setup (02b), copy the generated profile's endpoint and alias from Your AI Endpoints.

   Optional: in Section 2.10, `02c` can read your profile's model list from the Klique API server. To enable it, add an access key and secret, created in the WebApp under **Settings > Workspace**, along with the API server's address:

   ```
   KLIQUE_API_SERVER=https://<your api server>
   KLIQUE_ACCESS_KEY=<your access key>
   KLIQUE_SECRET_KEY=<your secret key>
   ```

   Without them, 2.10 uses an alias list you type into the notebook. No other section needs them.

   The VS Code gateway projects use `07_VSCode/gateway_client.py`, not root `config.py`. They support the root `.env` or approved injected variables, plus the profile and alias settings described above. The session introductions, offline exercises, CPU training, and ComfyUI do not all require endpoint credentials; the Claude apps follow their separate provider/account setup.

The endpoint notebooks import `requests` but do not install packages. Prepare the Jupyter environment through an approved package source, for example with `python -m pip install jupyterlab requests`, and select its kernel. Section 05 combines a first-lesson scaffold with 13 executable follow-on notebooks, companion helpers, and offline tests. Sections 06–11 are guided Markdown walkthroughs with lab-specific dependencies. Run commands only in the local or remote terminal identified by each step. Descriptive screenshot placeholders mark the screens to capture later.

## Project Layout

```
KliqueNotebooks/
├── config.py              # Loads .env, exposes its values, and derives KLIQUE_LLM_GATEWAY_URL
├── llm_test.py            # Sections 14–16: command-line chat client for a model endpoint (reads LLM_URL, LLM_KEY)
├── llm_gateway_test.py    # Sections 14–16: the same client through an LLM Gateway route (reads LLM_GATEWAY_URL)
├── .env                   # Endpoint, token, and optional API key (not tracked in git)
├── 00_Orientation/        # Section 00
├── 01_vLLM/               # Section 01
│   ├── 01a_Deploy_a_Model_with_vLLM.ipynb
│   ├── 01b_Stream_and_Measure_Performance.ipynb    # Streaming, time to first token, concurrency
│   ├── 01c_Structured_Output_and_Tool_Calling.ipynb # JSON schemas, enums, tool calls, reasoning
│   └── 01d_Tune_and_Relaunch_a_Deployment.ipynb     # --max-model-len, --max-num-seqs, relaunch
├── 02_LLMGateway/         # Section 02
│   ├── 02a_Use_the_LLM_Gateway.ipynb
│   ├── 02b_Configure_LLM_Gateway_with_Simple_Setup.ipynb   # Create a profile from a preset and make one verified call
│   ├── 02c_Models_and_Routed_Resources.ipynb   # Several models, one gateway; rule-based routing
│   └── 02d_Semantic_Routing.ipynb              # Concept introduction; hands-on lab planned
├── 03_Governance/         # Section 03
│   └── 03_Govern_Usage_Cost_and_Limits.ipynb   # Usage, pricing, rate limits, wallet budgets
├── 04_Agents/             # Section 04
│   └── 04_Agents_on_a_Governed_Endpoint.ipynb  # A tool-using agent under gateway governance
├── 05_Jupyter/            # Section 05
│   ├── 05a_Running_Jupyter_Lab.ipynb         # Intro scaffold; deployment validation TODOs
│   ├── 05b_Explore_MNIST.ipynb               # 05b–05n: 13 data and ML projects
│   ├── README.md                           # Full lesson index, setup, validation
│   └── DATASETS.md                         # Sources, licenses, download choices
├── 06_SSH/                # Section 06
│   ├── 06a_Running_an_SSH_Session.ipynb      # Remote shell and connection lifecycle
│   ├── 06b_Install_ComfyUI_in_an_SSH_Session.ipynb # Manual install, SD1.5, SSH tunnel, UI and API
│   ├── setup_comfyui_lab.py                  # 6B.4: download and verify the checkpoint, write the lab workflow
│   ├── run_comfy_sample.py                   # 6B.9: submit the workflow through the API and save the image
│   └── workflow_api.json                     # 6B.9: the lab workflow in API format
├── 07_VSCode/             # Section 07
│   ├── 07a_Running_VS_Code.ipynb             # Remote editor and session lifecycle
│   ├── 07b_Build_a_Governed_AI_Playground.ipynb
│   ├── 07c_Chat_with_This_Repository.ipynb
│   ├── 07d_Debug_an_Agent.ipynb
│   ├── 07e_Run_a_Model_Bake_Off.ipynb
│   └── 07f_Train_Stop_Restore_Continue.ipynb  # Companion scripts and tests in same folder
├── 08_ClaudeCode/         # Section 08
│   ├── 08_Running_Claude_Code.ipynb          # Managed coding agent and usage visibility
│   └── 08b_Running_Claude_Web_Terminal.ipynb  # Browser terminal variant
├── 09_ClaudeDesktop/      # Section 09
│   └── 09_Running_Claude_Desktop.ipynb       # Browser-accessible desktop application
├── 10_Hermes/             # Section 10
│   ├── 10a_Running_Hermes_Agent.ipynb        # Hermes Agent app on an LLM Gateway endpoint
│   └── 10b_Run_a_Governed_Hermes_Workflow.ipynb # Offline fixtures, brief comparison, optional live governance
├── 11_VMRemoteDesktop/    # Section 11
│   └── 11a_Running_a_Virtual_Machine_Remote_Desktop.ipynb # VM with a browser desktop, idle settings, restore
├── 12_Codex/              # Section 12
│   └── 12a_Running_Codex.ipynb # Managed Codex CLI: generate, verify, stop, restore
├── 13_OpenCode/           # Section 13
│   └── 13a_Running_OpenCode.ipynb # Managed OpenCode coding session
├── 14_Gemma/              # Section 14
│   └── 14a_Running_Gemma.ipynb    # Built-in Gemma app, llm_test.py, context length
├── 15_Nemotron/           # Section 15
│   └── 15a_Running_Nemotron.ipynb # Built-in Nemotron app, reasoning on and off
├── 16_Qwen/               # Section 16
│   └── 16a_Running_Qwen.ipynb     # Built-in Qwen app, streamed replies
└── 17_CloudBursting/      # Section 17 (planned; skeletons only)
    ├── 17a_Cloud_Bursting_Overview.ipynb    # Provider-neutral terms: workers, autoscaling, bursting
    ├── 17b_Cloud_Bursting_with_AWS.ipynb    # Skeleton: title, purpose, TODOs
    ├── 17c_Cloud_Bursting_with_GCP.ipynb    # Skeleton: title, purpose, TODOs
    └── 17d_Cloud_Bursting_with_Azure.ipynb  # Planned, unverified
```

## Updating from Older Recordings or Checkouts

The section order is now **05 JupyterLab, 06 SSH, 07 VS Code, 08 Claude Code, 09 Claude Desktop**. Earlier recordings may call VS Code “Section 05,” Claude Code “Section 07,” and Claude Desktop “Section 08.” Use the topic name to find the current lesson. VS Code's follow-on labs are now 07b–07f; companion script filenames and command-line options are unchanged. SSH, including 06b and its scripts, keeps its existing names.

Before updating an existing checkout, save or commit your own changes and separately preserve ignored outputs and secrets. Git does not relocate ignored files when a tracked directory moves. For an existing training checkpoint, pass `--run-dir` with its actual preserved location; the new default is `07_VSCode/lab_outputs/digits-run`. Update any saved commands, IDE launch configurations, and Gradio Launcher script paths to `07_VSCode/`. Do not delete an old workspace until you have verified the files you need.

## Course Validation

Run `python validate_course.py` in an environment with `nbformat` and `IPython` to check every notebook, local Markdown/image links, section layout, and Python/IPython cell syntax without executing cells or shell commands. Both packages are included by the Jupyter section's developer requirements. See [Jupyter support files and fresh-process offline checks](05_Jupyter/README.md) and [VS Code support files and offline checks](07_VSCode/README.md) for executable tests. Jupyter deployment checks and screenshots remain explicit TODOs.

## License

[MIT](LICENSE)

