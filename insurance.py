"""
Insurance Classification Module
This module contains functions for classifying users into 10 insurance categories
based on their health risk profile and family history
"""

from models import HealthAnalysis, FamilyHistory, HealthStatus, InsuranceClassification


def get_insurance_category_name(category: int) -> str:
    """
    Get the human-readable name for an insurance category
    
    Args:
        category (int): Insurance category number (1-10)
    
    Returns:
        str: Human-readable category name
    """
    category_names = {
        1: "Healthy (no family history)",
        2: "Healthy + one parent issue",
        3: "Healthy + both parents issue",
        4: "Moderate healthy",
        5: "Moderate + minor issues",
        6: "Moderate + diseases",
        7: "Unhealthy",
        8: "Unhealthy + possible risks",
        9: "Unhealthy + genetic risk",
        10: "High risk (severe + inherited diseases)"
    }
    
    return category_names.get(category, "Unknown Category")


def calculate_family_history_score(family: FamilyHistory) -> int:
    """
    Calculate family history risk score for insurance classification
    
    Args:
        family (FamilyHistory): User's family medical history
    
    Returns:
        int: Family history score (0-3)
    """
    score = 0
    
    # Count number of affected family members
    if family.mother_disease:
        score += 1  # Mother has disease
    if family.father_disease:
        score += 1  # Father has disease
    if family.sibling_disease:
        score += 1  # Sibling has disease
    
    return score


def determine_base_category(risk_score: int, health_status: str) -> int:
    """
    Determine base insurance category based on risk score and health status
    
    Args:
        risk_score (int): Overall health risk score (0-100)
        health_status (str): Overall health status
    
    Returns:
        int: Base insurance category (1, 4, 7, or 10)
    """
    if health_status == "No Health Issue":
        return 1  # Healthy base category
    elif health_status == "Low Risk":
        return 4  # Moderate base category
    elif health_status == "Moderate Risk":
        return 7  # Unhealthy base category
    else:  # health_status == "High Risk"
        return 10  # High Risk base category


def adjust_for_family_history(base_category: int, family_score: int) -> int:
    """
    Adjust insurance category based on family history
    
    Args:
        base_category (int): Base insurance category
        family_score (int): Family history score (0-3)
    
    Returns:
        int: Adjusted insurance category
    """
    if base_category == 1:  # Healthy base
        if family_score == 1:
            return 2  # Healthy + one parent issue
        elif family_score >= 2:
            return 3  # Healthy + both parents issue
        else:
            return 1  # Still Healthy
    
    elif base_category == 4:  # Moderate base
        if family_score >= 1:
            return 5  # Moderate + minor issues
        else:
            return 4  # Still Moderate
    
    elif base_category == 7:  # Unhealthy base
        if family_score >= 1:
            return 9  # Unhealthy + genetic risk
        else:
            return 7  # Still Unhealthy
    
    elif base_category == 10:  # High Risk base
        return 10  # High Risk stays High Risk
    
    return base_category


def adjust_for_existing_conditions(category: int, health_status: HealthStatus) -> int:
    """
    Adjust insurance category based on existing health conditions
    
    Args:
        category (int): Current insurance category
        health_status (HealthStatus): User's existing health conditions
    
    Returns:
        int: Final adjusted insurance category
    """
    condition = health_status.existing_conditions.lower()
    
    # Check for existing conditions
    if condition in ["diabetes", "bp", "blood pressure"]:
        # Major diseases bump to higher categories
        if category == 5:
            return 6  # Moderate + disease
        elif category == 7:
            return 8  # Unhealthy + risk
        elif category == 9:
            return 10  # Upgrade to High Risk
    
    elif condition == "other":
        # Other conditions have smaller impact
        if category == 4:
            return 5  # Moderate + minor issues
        elif category == 7:
            return 8  # Unhealthy + risk
    
    return category


def get_risk_factors_for_category(category: int, analysis: HealthAnalysis, 
                                family: FamilyHistory, health_status: HealthStatus) -> list:
    """
    Get list of risk factors for the given insurance category
    
    Args:
        category (int): Insurance category
        analysis (HealthAnalysis): Health analysis results
        family (FamilyHistory): Family medical history
        health_status (HealthStatus): Existing health conditions
    
    Returns:
        list: List of identified risk factors
    """
    risk_factors = []
    
    # BMI-related risks
    if analysis.bmi_category in ["Overweight", "Obese"]:
        risk_factors.append(f"BMI: {analysis.bmi_category}")
    
    # Sleep-related risks
    if analysis.sleep_status in ["Poor", "Oversleep"]:
        risk_factors.append(f"Sleep: {analysis.sleep_status}")
    
    # Family history risks
    family_members = []
    if family.mother_disease:
        family_members.append("Mother")
    if family.father_disease:
        family_members.append("Father")
    if family.sibling_disease:
        family_members.append("Sibling")
    
    if family_members:
        risk_factors.append(f"Family History: {', '.join(family_members)}")
    
    # Existing conditions
    if health_status.existing_conditions != "None":
        risk_factors.append(f"Existing Condition: {health_status.existing_conditions}")
    
    # High risk score
    if analysis.risk_score > 60:
        risk_factors.append("High Overall Risk Score")
    
    return risk_factors


def get_recommended_plan(category: int) -> str:
    """
    Get recommended insurance plan based on category
    
    Args:
        category (int): Insurance category
    
    Returns:
        str: Recommended insurance plan type
    """
    plan_recommendations = {
        1: "Basic Health Insurance Plan (No Family History)",
        2: "Standard Health Insurance with Single Parent Coverage",
        3: "Enhanced Health Insurance with Dual Parent Coverage",
        4: "Moderate Health Insurance Plan",
        5: "Enhanced Moderate Health Insurance with Minor Conditions",
        6: "Comprehensive Health Insurance with Disease Coverage",
        7: "High Coverage Health Insurance Plan",
        8: "Premium Health Insurance with Risk Protection",
        9: "Ultra-Comprehensive Health Insurance with Genetic Risk Coverage",
        10: "Maximum Coverage Health Insurance for Severe and Inherited Diseases"
    }
    
    return plan_recommendations.get(category, "Custom Insurance Plan")


def get_premium_estimate(category: int) -> str:
    """
    Get estimated premium range based on insurance category
    
    Args:
        category (int): Insurance category
    
    Returns:
        str: Estimated premium range
    """
    premium_ranges = {
        1: "$2,000 - $3,000 annually",
        2: "$3,000 - $4,500 annually",
        3: "$4,500 - $6,000 annually",
        4: "$5,000 - $7,000 annually",
        5: "$7,000 - $9,000 annually",
        6: "$9,000 - $12,000 annually",
        7: "$12,000 - $15,000 annually",
        8: "$15,000 - $20,000 annually",
        9: "$20,000 - $25,000 annually",
        10: "$25,000+ annually"
    }
    
    return premium_ranges.get(category, "Contact for Quote")


def insurance_category(analysis: HealthAnalysis, family: FamilyHistory, 
                      health_status: HealthStatus) -> InsuranceClassification:
    """
    Classify user into one of 10 insurance categories based on comprehensive analysis
    
    Args:
        analysis (HealthAnalysis): Complete health analysis results
        family (FamilyHistory): User's family medical history
        health_status (HealthStatus): User's existing health conditions
    
    Returns:
        InsuranceClassification: Complete insurance classification with recommendations
    """
    # Step 1: Calculate family history score
    family_score = calculate_family_history_score(family)
    
    # Step 2: Determine base category from risk score and health status
    base_category = determine_base_category(analysis.risk_score, analysis.health_status)
    
    # Step 3: Adjust for family history
    family_adjusted_category = adjust_for_family_history(base_category, family_score)
    
    # Step 4: Adjust for existing conditions
    final_category = adjust_for_existing_conditions(family_adjusted_category, health_status)
    
    # Step 5: Get category name and risk factors
    category_name = get_insurance_category_name(final_category)
    risk_factors = get_risk_factors_for_category(final_category, analysis, family, health_status)
    
    # Step 6: Get recommendations
    recommended_plan = get_recommended_plan(final_category)
    premium_estimate = get_premium_estimate(final_category)
    
    # Return complete insurance classification
    return InsuranceClassification(
        category=final_category,
        category_name=category_name,
        risk_factors=risk_factors,
        recommended_plan=recommended_plan,
        premium_estimate=premium_estimate
    )
