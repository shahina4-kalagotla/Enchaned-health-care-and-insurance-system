"""
API Integration Module
This module contains functions for mock API calls to fetch insurance plans and handle exceptions
"""

import requests
import json
import random
from models import APIResponse
from typing import Dict, Any, Optional


def get_mock_insurance_plans() -> Dict[str, Any]:
    """
    Generate mock insurance plans data
    
    Returns:
        Dict[str, Any]: Mock insurance plans data
    """
    mock_plans = {
        "status": "success",
        "data": {
            "plans": [
                {
                    "id": "basic_health_001",
                    "name": "Basic Health Insurance",
                    "category": 1,
                    "coverage": "Essential medical coverage",
                    "premium_range": "$2,000 - $3,000 annually",
                    "deductible": "$500",
                    "max_coverage": "$100,000",
                    "features": [
                        "Hospitalization coverage",
                        "Emergency room visits",
                        "Basic diagnostic tests",
                        "Prescription drugs (50% coverage)"
                    ]
                },
                {
                    "id": "standard_health_002",
                    "name": "Standard Health Insurance with Single Parent Coverage",
                    "category": 2,
                    "coverage": "Comprehensive medical coverage",
                    "premium_range": "$3,000 - $4,500 annually",
                    "deductible": "$300",
                    "max_coverage": "$250,000",
                    "features": [
                        "All basic coverage plus:",
                        "Specialist consultations",
                        "Advanced diagnostic tests",
                        "Prescription drugs (80% coverage)",
                        "Mental health services"
                    ]
                },
                {
                    "id": "comprehensive_health_003",
                    "name": "Enhanced Health Insurance with Dual Parent Coverage",
                    "category": 3,
                    "coverage": "Full medical coverage with family benefits",
                    "premium_range": "$4,500 - $6,000 annually",
                    "deductible": "$200",
                    "max_coverage": "$500,000",
                    "features": [
                        "All standard coverage plus:",
                        "Family coverage options",
                        "Dental and vision care",
                        "Prescription drugs (100% coverage)",
                        "Alternative medicine",
                        "International coverage"
                    ]
                },
                {
                    "id": "moderate_risk_004",
                    "name": "Moderate Healthy Insurance Plan",
                    "category": 4,
                    "coverage": "Enhanced coverage for moderate risk profiles",
                    "premium_range": "$5,000 - $7,000 annually",
                    "deductible": "$400",
                    "max_coverage": "$300,000",
                    "features": [
                        "All basic coverage plus:",
                        "Preventive care coverage",
                        "Chronic disease management",
                        "Wellness programs",
                        "Health coaching"
                    ]
                },
                {
                    "id": "enhanced_health_005",
                    "name": "Enhanced Moderate Health Insurance with Minor Conditions",
                    "category": 5,
                    "coverage": "Enhanced coverage with minor condition support",
                    "premium_range": "$7,000 - $9,000 annually",
                    "deductible": "$350",
                    "max_coverage": "$400,000",
                    "features": [
                        "All moderate risk coverage plus:",
                        "Minor condition treatments",
                        "Rehabilitation services",
                        "Home healthcare",
                        "Medical equipment coverage"
                    ]
                },
                {
                    "id": "disease_coverage_006",
                    "name": "Comprehensive Health Insurance with Diseases Coverage",
                    "category": 6,
                    "coverage": "Specialized coverage for specific diseases",
                    "premium_range": "$9,000 - $12,000 annually",
                    "deductible": "$250",
                    "max_coverage": "$600,000",
                    "features": [
                        "All enhanced coverage plus:",
                        "Specialized disease treatment",
                        "Clinical trial coverage",
                        "Second opinion services",
                        "Travel for treatment"
                    ]
                },
                {
                    "id": "high_coverage_007",
                    "name": "High Coverage Health Insurance Plan",
                    "category": 7,
                    "coverage": "Maximum coverage for high-risk individuals",
                    "premium_range": "$12,000 - $15,000 annually",
                    "deductible": "$150",
                    "max_coverage": "$1,000,000",
                    "features": [
                        "All disease coverage plus:",
                        "No waiting periods",
                        "Worldwide coverage",
                        "Private room coverage",
                        "Concierge medical services"
                    ]
                },
                {
                    "id": "premium_health_008",
                    "name": "Premium Health Insurance with Risk Protection",
                    "category": 8,
                    "coverage": "Premium coverage with risk protection",
                    "premium_range": "$15,000 - $20,000 annually",
                    "deductible": "$100",
                    "max_coverage": "$2,000,000",
                    "features": [
                        "All high coverage plus:",
                        "Executive health programs",
                        "Genetic testing coverage",
                        "Experimental treatments",
                        "Personal health advisor"
                    ]
                },
                {
                    "id": "ultra_comprehensive_009",
                    "name": "Ultra-Comprehensive Health Insurance with Genetic Risk Coverage",
                    "category": 9,
                    "coverage": "Ultra-comprehensive coverage with genetic protection",
                    "premium_range": "$20,000 - $25,000 annually",
                    "deductible": "$50",
                    "max_coverage": "$5,000,000",
                    "features": [
                        "All premium coverage plus:",
                        "Genetic disorder coverage",
                        "Family planning services",
                        "Long-term care options",
                        "Global medical evacuation"
                    ]
                },
                {
                    "id": "maximum_coverage_010",
                    "name": "Maximum Coverage Health Insurance for Severe and Inherited Diseases",
                    "category": 10,
                    "coverage": "Maximum possible coverage for all risks",
                    "premium_range": "$25,000+ annually",
                    "deductible": "$0",
                    "max_coverage": "Unlimited",
                    "features": [
                        "All ultra-comprehensive coverage plus:",
                        "No exclusions",
                        "Pre-existing conditions covered",
                        "Cosmetic procedures covered",
                        "VIP medical services",
                        "Personal medical team"
                    ]
                }
            ],
            "metadata": {
                "total_plans": 10,
                "last_updated": "2024-01-15",
                "api_version": "v1.0"
            }
        }
    }
    
    return mock_plans


def fetch_insurance_plans(category: Optional[int] = None) -> APIResponse:
    """
    Fetch insurance plans from mock API
    
    Args:
        category (Optional[int]): Filter by insurance category (1-10)
    
    Returns:
        APIResponse: API response with insurance plans or error
    """
    try:
        # In a real application, this would make an actual API call
        # For now, we'll use mock data
        mock_data = get_mock_insurance_plans()
        
        # Filter by category if specified
        if category is not None:
            all_plans = mock_data["data"]["plans"]
            filtered_plans = [plan for plan in all_plans if plan["category"] == category]
            mock_data["data"]["plans"] = filtered_plans
            mock_data["data"]["filtered_count"] = len(filtered_plans)
        
        # Simulate API delay
        import time
        time.sleep(0.5)  # Simulate network latency
        
        return APIResponse(
            success=True,
            data=mock_data,
            error_message=None,
            status_code=200
        )
        
    except Exception as e:
        # Handle any exceptions that occur during the API call
        return APIResponse(
            success=False,
            data=None,
            error_message=f"API Error: {str(e)}",
            status_code=500
        )


def fetch_plan_details(plan_id: str) -> APIResponse:
    """
    Fetch detailed information for a specific insurance plan
    
    Args:
        plan_id (str): Unique identifier for the insurance plan
    
    Returns:
        APIResponse: API response with plan details or error
    """
    try:
        # Get all plans
        mock_data = get_mock_insurance_plans()
        all_plans = mock_data["data"]["plans"]
        
        # Find the specific plan
        plan_details = None
        for plan in all_plans:
            if plan["id"] == plan_id:
                plan_details = plan
                break
        
        if plan_details is None:
            return APIResponse(
                success=False,
                data=None,
                error_message=f"Plan with ID '{plan_id}' not found",
                status_code=404
            )
        
        # Simulate API delay
        import time
        time.sleep(0.3)
        
        return APIResponse(
            success=True,
            data={"plan": plan_details},
            error_message=None,
            status_code=200
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            data=None,
            error_message=f"API Error: {str(e)}",
            status_code=500
        )


def calculate_premium_estimate(age: int, category: int, smoking: str, 
                            existing_conditions: str) -> APIResponse:
    """
    Calculate premium estimate based on user profile
    
    Args:
        age (int): User's age
        category (int): Insurance category
        smoking (str): Smoking status
        existing_conditions (str): Existing health conditions
    
    Returns:
        APIResponse: API response with premium estimate or error
    """
    try:
        # Base premium ranges by category
        base_premiums = {
            1: (2000, 3000),
            2: (3000, 4500),
            3: (4500, 6000),
            4: (5000, 7000),
            5: (7000, 9000),
            6: (9000, 12000),
            7: (12000, 15000),
            8: (15000, 20000),
            9: (20000, 25000),
            10: (25000, 35000)
        }
        
        base_min, base_max = base_premiums.get(category, (2000, 3000))
        
        # Calculate risk multipliers
        age_multiplier = 1.0
        if age >= 50:
            age_multiplier = 1.5
        elif age >= 40:
            age_multiplier = 1.3
        elif age >= 30:
            age_multiplier = 1.1
        
        smoking_multiplier = 1.5 if smoking.lower() == "yes" else 1.0
        
        condition_multiplier = 1.0
        if existing_conditions.lower() == "diabetes":
            condition_multiplier = 2.0
        elif existing_conditions.lower() in ["bp", "blood pressure"]:
            condition_multiplier = 1.8
        elif existing_conditions.lower() == "other":
            condition_multiplier = 1.3
        
        # Calculate final premium
        total_multiplier = age_multiplier * smoking_multiplier * condition_multiplier
        final_min = int(base_min * total_multiplier)
        final_max = int(base_max * total_multiplier)
        
        premium_data = {
            "estimated_premium": {
                "min": final_min,
                "max": final_max,
                "currency": "USD",
                "period": "annually"
            },
            "calculation_factors": {
                "base_category": category,
                "age_multiplier": age_multiplier,
                "smoking_multiplier": smoking_multiplier,
                "condition_multiplier": condition_multiplier,
                "total_multiplier": total_multiplier
            }
        }
        
        # Simulate API delay
        import time
        time.sleep(0.4)
        
        return APIResponse(
            success=True,
            data=premium_data,
            error_message=None,
            status_code=200
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            data=None,
            error_message=f"Premium calculation error: {str(e)}",
            status_code=500
        )


def submit_insurance_application(user_data: Dict[str, Any]) -> APIResponse:
    """
    Submit insurance application (mock)
    
    Args:
        user_data (Dict[str, Any]): User's application data
    
    Returns:
        APIResponse: API response with application status or error
    """
    try:
        # Generate mock application ID
        application_id = f"APP_{random.randint(100000, 999999)}"
        
        # Simulate processing time
        import time
        time.sleep(1.0)
        
        # Mock response
        application_data = {
            "application_id": application_id,
            "status": "submitted",
            "submission_date": "2024-01-15",
            "estimated_review_time": "3-5 business days",
            "next_steps": [
                "Application under review",
                "Medical verification required",
                "Premium calculation in progress"
            ]
        }
        
        return APIResponse(
            success=True,
            data=application_data,
            error_message=None,
            status_code=201
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            data=None,
            error_message=f"Application submission error: {str(e)}",
            status_code=500
        )


def get_health_tips() -> APIResponse:
    """
    Get health tips from API (mock)
    
    Returns:
        APIResponse: API response with health tips or error
    """
    try:
        health_tips = [
            "Drink at least 8 glasses of water daily to stay hydrated",
            "Exercise for at least 30 minutes, 5 days a week",
            "Get 7-9 hours of quality sleep each night",
            "Eat a balanced diet rich in fruits and vegetables",
            "Limit processed foods and added sugars",
            "Practice stress management through meditation or yoga",
            "Avoid smoking and limit alcohol consumption",
            "Get regular health check-ups and screenings",
            "Maintain a healthy weight for your height",
            "Stay socially connected for mental wellbeing"
        ]
        
        tips_data = {
            "tips": health_tips,
            "category": "general_health",
            "source": "AI Health Tracker"
        }
        
        return APIResponse(
            success=True,
            data=tips_data,
            error_message=None,
            status_code=200
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            data=None,
            error_message=f"Health tips API error: {str(e)}",
            status_code=500
        )


def simulate_api_call(endpoint: str, method: str = "GET", 
                     data: Optional[Dict[str, Any]] = None) -> APIResponse:
    """
    Simulate a generic API call for testing purposes
    
    Args:
        endpoint (str): API endpoint
        method (str): HTTP method (GET, POST, PUT, DELETE)
        data (Optional[Dict[str, Any]]): Request data for POST/PUT
    
    Returns:
        APIResponse: Simulated API response
    """
    try:
        # Simulate different responses based on endpoint
        if "insurance" in endpoint.lower():
            return fetch_insurance_plans()
        elif "premium" in endpoint.lower():
            return calculate_premium_estimate(30, 3, "No", "None")
        elif "tips" in endpoint.lower():
            return get_health_tips()
        else:
            # Generic mock response
            mock_response = {
                "endpoint": endpoint,
                "method": method,
                "data": data,
                "timestamp": "2024-01-15T10:30:00Z",
                "status": "success"
            }
            
            return APIResponse(
                success=True,
                data=mock_response,
                error_message=None,
                status_code=200
            )
            
    except Exception as e:
        return APIResponse(
            success=False,
            data=None,
            error_message=f"API call error: {str(e)}",
            status_code=500
        )
