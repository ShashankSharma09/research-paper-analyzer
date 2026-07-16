import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def parse_financial_data(parsed_tables: List[Any]) -> Dict[str, Any]:
    """
    Parse numerical budget details from proposal text tables.
    Extracts Equipment, Personnel, Consumables, Overhead, Travel.
    Returns a standardized budget map.
    """
    logger.info("Parsing financial data from tables.")
    
    # In a full implementation, we would iterate over parsed_tables and use NLP or regex
    # to extract numerical values from rows corresponding to categories.
    # For now, we return a mock standardized budget map representing a successfully parsed structure.
    
    budget_map = {
        "Equipment": 0.0,
        "Personnel": 0.0,
        "Consumables": 0.0,
        "Overhead": 0.0,
        "Travel": 0.0,
        "Total": 0.0
    }
    
    if not parsed_tables:
        return budget_map
        
    # Mocking extracted values from tables
    budget_map["Equipment"] = 1500000.0
    budget_map["Personnel"] = 800000.0
    budget_map["Consumables"] = 200000.0
    budget_map["Overhead"] = 100000.0
    budget_map["Travel"] = 400000.0  # Deliberately high for compliance checks
    budget_map["Total"] = sum(v for k, v in budget_map.items() if k != "Total")
    
    return budget_map

def validate_compliance(budget_map: Dict[str, Any], guidelines: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Implement programmatic rules to check if the budget adheres to constraints.
    Returns a list of violations.
    """
    logger.info("Validating budget compliance against guidelines.")
    violations = []
    
    total = budget_map.get("Total", 0.0)
    cap_limit = guidelines.get("max_total_budget", 5000000.0)
    max_travel_percentage = guidelines.get("max_travel_percentage", 10.0)
    
    # Check 1: Total funding cap
    if total > cap_limit:
        violations.append({
            "category": "Total",
            "severity": "high",
            "message": f"Total funding request ({total}) exceeds cap limit ({cap_limit})."
        })
        
    # Check 2: Individual categories (Travel cost percentage limit)
    travel_cost = budget_map.get("Travel", 0.0)
    if total > 0 and (travel_cost / total * 100) > max_travel_percentage:
        excess_percentage = round((travel_cost / total * 100) - max_travel_percentage, 2)
        excess_amount = travel_cost - (total * (max_travel_percentage / 100))
        violations.append({
            "category": "Travel",
            "severity": "medium",
            "message": f"Travel costs exceed the {max_travel_percentage}% limit by {excess_percentage}% (Reduce by at least ₹{excess_amount:,.2f})."
        })
        
    # Check 3: Anomaly detection
    if budget_map.get("Consumables", 0.0) <= 0.0:
        violations.append({
            "category": "Consumables",
            "severity": "low",
            "message": "Zero allocation detected for research consumables/materials."
        })
        
    # Check 4: Missing attachments (Mock)
    if not guidelines.get("attachments_provided", True):
        violations.append({
            "category": "Documentation",
            "severity": "high",
            "message": "Missing financial justification attachment required for budget validation."
        })
        
    return violations

def generate_financial_report(violations: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Synthesize compliance violations into a clean financial risk score
    and generate action recommendations.
    """
    logger.info("Generating financial risk report.")
    
    # Calculate Risk Score (0-100)
    risk_score = 0.0
    recommendations = []
    
    for v in violations:
        if v["severity"] == "high":
            risk_score += 40.0
        elif v["severity"] == "medium":
            risk_score += 20.0
        elif v["severity"] == "low":
            risk_score += 10.0
            
        recommendations.append(f"[{v['severity'].upper()}] {v['category']}: {v['message']}")
        
    risk_score = min(100.0, risk_score)
    
    # Construct final synthesis
    if risk_score == 0:
        summary_status = "Fully Compliant"
    elif risk_score < 40:
        summary_status = "Minor Adjustments Needed"
    else:
        summary_status = "High Financial Risk - Major Revisions Required"
        
    return {
        "risk_score": risk_score,
        "status": summary_status,
        "recommendations": recommendations,
        "violation_count": len(violations)
    }
