"""
Minimal run pattern showing an external Supervisor calling ACP.
"""
from src.core.reflex import ReflexEngine, EngineeringState

def supervisor_routine():
    print("Supervisor: Initializing ACP Reflex Engine...")
    engine = ReflexEngine()
    
    # 1. Prepare normalized input signals: effort, velocity, wear, stability.
    state = EngineeringState(effort=0.8, velocity=1.1, wear=0.4, stability=0.9)
    
    # 2. Call the reflex engine
    print(f"Supervisor: Evaluating state -> {state}")
    report = engine.evaluate(state)
    
    # 3. Forward the engineering report to an external supervisor logic
    print("Supervisor: Received Engineering Report:")
    print(report)
    
    # 4. Supervisor makes the decision
    if report['decision'] == 'THROTTLE':
        print("Supervisor Action: Throttling system to regain safety margins.")
    else:
        print(f"Supervisor Action: Proceeding with decision {report['decision']}")

if __name__ == "__main__":
    supervisor_routine()
