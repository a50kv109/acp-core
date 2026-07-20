# ACP-Core

**Deterministic Engineering Reflex Runtime**

Version: 1.0 (Frozen Core)

ACP-Core is a deterministic engineering reflex module for local state diagnostics. It evaluates normalized physical signals and emits a bounded engineering report for an external supervisor. 

**ACP is not an AI system.** It does not perform planning, design, optimization, or strategic decision-making. It does not learn. 

ACP exists to ensure that "Agentic Intelligence" never violates "Engineering Physics." It is the deterministic bridge between autonomous intent and physical reality.

## What is ACP?

Engineering systems operated by AI agents often lack a low-level, deterministic "safety reflex." High-level models are excellent at planning but can be non-deterministic, prone to hallucinations, or slow when immediate physical integrity checks are required.

ACP solves the problem of local engineering integrity. It acts as the machine's "nervous system reflex"—a layer that says "Stop" or "Throttle" based on physical limits, regardless of what a high-level goal might be.

## Core Characteristics

*   **Deterministic Behavior**: Why does deterministic behavior matter? In critical engineering systems, safety reflexes must guarantee identical outputs for identical inputs, without latency or probabilistic variance.
*   **Reusable Toolkit**: Why is ACP reusable? It operates on a standardized `EngineeringState` (effort, velocity, wear, stability), allowing it to be embedded across disparate domains (drones, PLCs, industrial automation, AI agents).
*   **Embeddable**: How can it be embedded? ACP runs locally as a lightweight SDK. An external software supervisor imports the reflex engine, feeds it normalized sensor data, and acts upon the returned deterministic report.

## Architecture

ACP uses a straight-through processing architecture. The core evaluates signals and delegates action responsibility upward:

```text
Physical Reality
      |
      v
Feature Extraction
      |
      v
    EPMS
      |
      v
     ACP
      |
      v
Engineering Report
      |
      v
  Supervisor
      |
      v
    Action
```

## Quick Start

1. **Prepare** normalized input signals: effort, velocity, wear, stability.
2. **Call** the reflex engine from `src/core/reflex.py`.
3. **Forward** the engineering report to an external supervisor.

Minimal run pattern:

```python
from src.core.reflex import ReflexEngine, EngineeringState

engine = ReflexEngine()
state = EngineeringState(effort=0.8, velocity=1.1, wear=0.4, stability=0.9)
report = engine.evaluate(state)
print(report)
```

## Integration Example

Use ACP as a safety filter in a larger system. Here is a minimal Python example where an external Supervisor calls ACP:

```python
from src.core.reflex import ReflexEngine, EngineeringState

def supervisor_routine():
    print("Supervisor: Initializing ACP Reflex Engine...")
    engine = ReflexEngine()
    
    # 1. Extract features from runtime telemetry and map to EngineeringState
    state = EngineeringState(effort=0.8, velocity=1.1, wear=0.4, stability=0.9)
    
    # 2. Evaluate ACP report
    report = engine.evaluate(state)
    print(f"Report Output: {report}")
    
    # 3. Let supervisor execute MAINTAIN, THROTTLE, DEGRADE_TRUST, or EMERGENCY_STOP
    if report['decision'] == 'THROTTLE':
        print("Action: Throttling motor speeds by 20% to regain margins.")
    elif report['decision'] == 'EMERGENCY_STOP':
        print("Action: Initiating immediate physical halt.")
    else:
        print("Action: Maintaining current trajectory.")

if __name__ == "__main__":
    supervisor_routine()
```

## Repository Structure

- `src/core`: frozen reflex implementation.
- `src/diagnostics`: domain diagnostics layer scaffold.
- `src/mapping`: mapping scaffold for external integration.
- `docs/specification`: scope, requirements, terminology, canon.
- `docs/architecture`: architecture and design decisions.
- `docs/philosophy`: project philosophy and principles.
- `docs/history`: project archaeology and reconstruction.
- `docs/integration`: integration practices by domain.
- `docs/validation`: field validation protocol.
- `examples`: usage templates.
- `tests`: validation and regression suites.

## Documentation Index

### Specification
- [ACP Specification](docs/specification/ACP_SPECIFICATION.md)
- [ACP Scope](docs/specification/ACP_SCOPE.md)
- [ACP Requirements](docs/specification/ACP_REQUIREMENTS.md)
- [ACP Terminology](docs/specification/ACP_TERMINOLOGY.md)
- [ACP Glossary](docs/specification/ACP_GLOSSARY.md)
- [ACP Canon](docs/specification/ACP_CANON.md)

### Architecture
- [Architecture](docs/architecture/ARCHITECTURE.md)
- [Design Decisions](docs/architecture/DESIGN_DECISIONS.md)

### Philosophy
- [ACP Philosophy](docs/philosophy/ACP_PHILOSOPHY.md)

### History
- [Project Archaeology](docs/history/ACP_PROJECT_ARCHAEOLOGY.md)

### Integration and Validation
- [Integration Guide](docs/integration/INTEGRATION_GUIDE.md)
- [Field Validation Protocol](docs/validation/FIELD_VALIDATION_PROTOCOL.md)
