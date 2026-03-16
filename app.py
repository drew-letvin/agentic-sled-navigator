from src.agents.base import PolicySearchAgent, ComplianceAgent
from src.guardrails.mitigation import EthicalGuardrails

def main():
    print("--- Agentic SLED Navigator 🏛️ ---")
    
    # Initialize agents
    searcher = PolicySearchAgent("Policy Searcher", "Find relevant local government laws")
    validator = ComplianceAgent("Compliance Validator", "Ensure ethical standards are met")
    guardrail = EthicalGuardrails()

    # Workflow execution
    query = "New education grant requirements for 2024"
    raw_data = searcher.search_policy(query)
    validated_data = validator.validate_compliance(raw_data)
    final_output = guardrail.apply_mitigation(raw_data)

    print(f"\nFINAL OUTPUT: {final_output}")

if __name__ == "__main__":
    main()
