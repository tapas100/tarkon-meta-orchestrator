# tarkon-meta-orchestrator

The **Meta Orchestrator** is the highest-level control plane of the Tarkon platform. It coordinates all sub-orchestrators, makes platform-wide strategic decisions, and enables the system to operate as a fully autonomous cognitive academic operating system.

---

## Responsibilities

- Coordinate `tarkon-ai-orchestrator`, `tarkon-cognitive-engine`, and `tarkon-workflow-engine`
- Make platform-wide routing and load decisions
- Initiate autonomous recovery via `tarkon-autonomous-recovery`
- Consume architecture insights from `tarkon-architecture-intelligence`
- Apply governance policies from `tarkon-governance-engine`
- Manage platform-wide AI strategy (which models to use, when, and how)
- Provide a unified control plane API for platform administrators
- Self-improve routing and strategy decisions using outcome data

---

## Tech Stack

| Layer         | Technology                           |
|---------------|--------------------------------------|
| Language      | Python 3.12                          |
| Framework     | FastAPI                              |
| Orchestration | LangGraph (meta-workflow)            |
| State Store   | Redis (global platform state)        |
| Events        | Kafka                                |
| LLM           | LiteLLM (strategic decision-making)  |
| Testing       | pytest + pytest-asyncio              |

---

## Project Structure

```
src/
  __init__.py
  api.py
  config.py
  orchestration/
    __init__.py
    platform_coordinator.py
    routing_manager.py
    load_balancer.py
    strategy_engine.py
  intelligence/
    __init__.py
    decision_engine.py
    outcome_learner.py
    governance_enforcer.py
  consumers/
    __init__.py
    event_consumer.py
    architecture_consumer.py
  workflows/
    __init__.py
    meta_workflow.py      # LangGraph meta-level workflow
  models/
    __init__.py
    platform_state.py
    strategic_decision.py
    routing_decision.py
  utils/
    __init__.py
tests/
  test_coordinator.py
  test_strategy_engine.py
docs/
Dockerfile
```

---

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api:app --reload --port 9000
```

---

## Port Convention

The Meta Orchestrator runs on port **9000** as the top-level control plane. All other orchestration services route through or report to it.

---

## License

MIT
