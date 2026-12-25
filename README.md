# Hi, I'm Prafull Kherde 👋

**Solution Architect · Frontend Platforms & Design Systems · AI-Enabled Full-Stack Engineering**

I turn everyday engineering pain into **repeatable platforms, documented systems, and automated delivery pipelines**.

My core is the **UI platform layer**: frontend architecture, design systems, component governance, accessibility, and developer experience. I also build AI-enabled systems across Python, Java, APIs, automation, deployment, and verification. With AI accelerating implementation across every stack, I focus on the harder and more durable work: **understanding the problem, choosing the right boundary, verifying the result, and making the solution repeatable**.

> **AI can generate code. I build the systems, guardrails, tests, and explanations that make generated solutions trustworthy.**

📍 Pune, India · [Portfolio](https://prafullkherde.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/prafull-kherde)

## What I build

### AI-enabled systems and automation

#### Reusable coding LLM deployment and verification

I built a reusable deployment and verification harness for running an open-weight coding LLM locally or on rented Vast GPUs, with REST access, Aider integration, deterministic tests, and automatic cleanup.

**Deployed model:** [Devstral Small 2 24B](https://ollama.com/library/devstral-small-2:24b), served through Ollama and used through the reusable model registry. The working path includes local macOS execution, ephemeral Vast GPU deployment over SSH, health and smoke checks, verified coding tasks, artifact collection, and guaranteed instance teardown.

**Working:**

- 67 local automated tests passed during implementation validation, covering model configuration, REST smoke handling, Aider execution, task validation, retries, file-scope enforcement, Vast lifecycle handling, failure cleanup, and portability; see the [implementation PR](https://github.com/prafullkherde/any-model-deploy-run/pull/12).
- [Live Vast deployment passed](https://github.com/prafullkherde/any-model-deploy-run/actions/runs/50640127527): the model deployed, the REST/smoke checks passed, and the GPU was cleaned up automatically.
- [Verified coding task passed](https://github.com/prafullkherde/any-model-deploy-run/actions/runs/50640127527): Devstral Small 2 fixed the disposable toy repository in one attempt, with deterministic test verification.
- [Implementation and deployment plan](https://github.com/prafullkherde/any-model-deploy-run/pull/12) documents the reusable architecture, acceptance gates, limitations, and deployment approach.

**What this LLM can help with:**

- explain code, APIs, errors, and unfamiliar repositories;
- generate or improve tests and small implementation changes;
- debug failing tests and propose focused fixes;
- refactor code within an explicitly controlled file scope;
- draft documentation, examples, scripts, and technical explanations;
- answer ordinary instruction and chat prompts through the REST endpoint.

The project demonstrates the engineering around model selection, deployment, integration, verification, and safe cleanup.

Proof: [any-model-deploy-run](https://github.com/prafullkherde/any-model-deploy-run)

- Workflows that fetch, analyze, classify, test, publish, and persist state
- Agent workflows with explicit roles, evaluation, regression tests, and failure visibility
- Disposable infrastructure for model deployment, experiments, telemetry, and cleanup
- GitHub Actions that turn manual engineering work into observable, repeatable pipelines

Proof: [AI automation workbench](https://github.com/prafullkherde/ai-news-feed-git-hub-action), [GPU deployment runner](https://github.com/prafullkherde/gpu-deploy-run), [repository trend tracker](https://github.com/prafullkherde/git-popular-repo-tracker)

### UI platforms and design systems

- Reusable UI platforms, component boundaries, API contracts, and design-system governance
- Architecture-first requirements: scope, BDD behaviors, failure modes, and verification matrices
- Angular, TypeScript, React, accessibility, and frontend developer experience

Proof: [login component blueprint](https://github.com/prafullkherde/login-comp), [Angular examples](https://github.com/prafullkherde/angular-example), [code examples](https://github.com/prafullkherde/code-examples)

### Architecture case studies

The [`architecture-portfolio`](https://github.com/prafullkherde/architecture-portfolio) repository is the
sanitized public evidence layer for architecture decisions, system boundaries, trade-offs, delivery
workflows, and verification. Private customer and infrastructure repositories are intentionally not
required to understand the capability claims made here.

### Verification and operational clarity

- Testable workflows with deterministic regression checks and explicit limitations
- Audit trails for state, artifacts, costs, logs, and run health
- Documentation that separates verified behavior, assumptions, experiments, and open questions

## Selected public work

| Project | What it demonstrates |
| --- | --- |
| [**ai-news-feed-git-hub-action**](https://github.com/prafullkherde/ai-news-feed-git-hub-action) | A multi-workflow automation workbench for AI/news, agent analysis, publishing, dashboards, and model experiments |
| [**gpu-deploy-run**](https://github.com/prafullkherde/gpu-deploy-run) | Disposable GPU lifecycle automation with preflight checks, render suites, telemetry, cost history, and cleanup |
| [**git-popular-repo-tracker**](https://github.com/prafullkherde/git-popular-repo-tracker) | Repository discovery, lifecycle classification, trend snapshots, tests, and a static dashboard |
| [**login-comp**](https://github.com/prafullkherde/login-comp) | A reusable UI component designed from vision and BDD through contracts and verification |
| [**code-examples**](https://github.com/prafullkherde/code-examples) | Small, documented, tested lessons for UI, Java, Python, AI application patterns, and developer concepts |

## What I am exploring now

- How AI changes software design, verification, and developer workflows
- Practical agent systems with evaluation instead of demo-only behavior
- Turning recurring engineering pain into small, observable automations
- Explaining difficult technical concepts so teams can use them confidently

## Teaching and knowledge sharing

I am building a public learning trail through:

- Short technical explainers and architecture notes
- Runnable examples with tests and source context
- Video lessons for system thinking, AI workflows, UI architecture, and verification

The goal is not to teach one framework. It is to help engineers **understand systems, question generated code, and prove that a solution works**.

## How I work

I prefer reusable platforms over repeated local solutions, explicit architecture decisions over tribal knowledge, and measurable guardrails over late-stage surprises.

I document limitations as carefully as successes: a model POC is not production serving, a live-provider test is not a deterministic unit test, and an LLM-generated answer is not automatically a verified result.

## Background

I have **16+ years in software engineering**, including **8+ years owning a centralized UI platform and design system** for a global Credit Risk organization.

My public repositories are an evidence trail for the way I work: understand the problem, design the boundary, automate the repeatable parts, verify the outcome, and teach what was learned.

## GitHub Contributions

The cards below provide a quick view of contribution activity, including commits, pull requests, reviews, and other public GitHub signals. The links remain the source of truth if a third-party card is temporarily unavailable.

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=prafullkherde&show_icons=true&include_all_commits=true&show=reviews,prs_merged,prs_merged_percentage&theme=default" alt="GitHub contribution statistics" height="180"/>
  <img src="https://github-readme-streak-stats.demolab.com/?user=prafullkherde&theme=default" alt="GitHub contribution streak" height="180"/>
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=prafullkherde&layout=compact&theme=default&langs_count=8" alt="Top programming languages" />
</p>

**Explore the underlying activity:** [pull requests](https://github.com/pulls?q=is%3Apr+author%3Aprafullkherde), [repositories](https://github.com/prafullkherde?tab=repositories), and [contribution graph](https://github.com/prafullkherde).

## Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prafull-kherde)
