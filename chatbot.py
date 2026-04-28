"""
Agentic AI Chatbot Module
This module contains the intelligent chatbot that can answer health-related questions,
recommend insurance, explain risk scores, suggest diet plans, and generate reports
"""

from models import UserData, ChatbotResponse
from risk_engine import analyze_health
from insurance import insurance_category
import re


def detect_question_type(question: str) -> str:
    """
    Detect the type of question based on keywords
    
    Args:
        question (str): User's question
    
    Returns:
        str: Question type (insurance, risk, diet, report, general)
    """
    # Convert question to lowercase for case-insensitive matching
    question_lower = question.lower()
    
    # Check for insurance-related keywords
    insurance_keywords = ["insurance", "policy", "premium", "coverage", "plan", "claim"]
    if any(keyword in question_lower for keyword in insurance_keywords):
        return "insurance"
    
    # Check for risk-related keywords
    risk_keywords = ["risk", "score", "bmi", "health status", "risk factor", "danger"]
    if any(keyword in question_lower for keyword in risk_keywords):
        return "risk"
    
    # Check for diet-related keywords
    diet_keywords = ["diet", "food", "eat", "nutrition", "meal", "calorie", "protein", "carb"]
    if any(keyword in question_lower for keyword in diet_keywords):
        return "diet"
    
    # Check for report-related keywords
    report_keywords = ["report", "news", "industry", "trend", "analysis", "summary"]
    if any(keyword in question_lower for keyword in report_keywords):
        return "report"
    
    # Default to general health questions
    return "general"


def generate_insurance_response(user_data: UserData, question: str) -> str:
    """
    Generate response for insurance-related questions
    
    Args:
        user_data (UserData): Complete user data
        question (str): User's question
    
    Returns:
        str: Chatbot response about insurance
    """
    if not user_data.insurance:
        return "I need to analyze your health profile first to provide insurance recommendations. Please complete the health analysis."
    
    insurance = user_data.insurance
    
    # Extract specific insurance information based on question content
    if "category" in question.lower():
        return f"Based on your health profile, you are classified as **Category {insurance.category}: {insurance.category_name}**. This category considers your risk score of {user_data.analysis.risk_score} and various health factors."
    
    elif "premium" in question.lower() or "cost" in question.lower():
        return f"Your estimated premium range is **{insurance.premium_estimate}**. This is based on your {insurance.category_name} classification."
    
    elif "plan" in question.lower() or "recommend" in question.lower():
        return f"I recommend the **{insurance.recommended_plan}** for you. This plan provides optimal coverage for your risk profile."
    
    elif "risk factor" in question.lower() or "why" in question.lower():
        if insurance.risk_factors:
            risk_list = ", ".join(insurance.risk_factors)
            return f"Your insurance category is influenced by these risk factors: {risk_list}."
        else:
            return "Your profile shows minimal risk factors, which is great for your insurance classification."
    
    else:
        # General insurance response
        return (f"You are in **Category {insurance.category}: {insurance.category_name}**. "
                f"Recommended plan: {insurance.recommended_plan}. "
                f"Premium estimate: {insurance.premium_estimate}. "
                f"Risk factors: {', '.join(insurance.risk_factors) if insurance.risk_factors else 'None identified'}.")


def generate_risk_response(user_data: UserData, question: str) -> str:
    """
    Generate response for risk-related questions
    
    Args:
        user_data (UserData): Complete user data
        question (str): User's question
    
    Returns:
        str: Chatbot response about risk
    """
    if not user_data.analysis:
        return "I need to analyze your health profile first to provide risk assessment. Please complete the health analysis."
    
    analysis = user_data.analysis
    
    # Extract specific risk information based on question content
    if "bmi" in question.lower():
        return (f"Your BMI is **{analysis.bmi_value}**, which is classified as **{analysis.bmi_category}**. "
                f"BMI is calculated using your height and weight: {user_data.profile.height}cm and {user_data.profile.weight}kg.")
    
    elif "score" in question.lower():
        return (f"Your overall health risk score is **{analysis.risk_score}** out of 100. "
                f"This indicates a **{analysis.health_status}** profile. "
                f"Lower scores are better - under 20 is excellent, 20-40 is good, 40-60 needs attention, above 60 requires immediate action.")
    
    elif "sleep" in question.lower():
        return (f"Your sleep analysis shows **{analysis.sleep_status}** status. "
                f"You sleep {user_data.sleep.sleep_hours} hours per night. "
                f"Good sleep (7-9 hours) is crucial for health and recovery.")
    
    elif "improve" in question.lower() or "reduce" in question.lower():
        if analysis.risk_score > 40:
            return (f"To reduce your risk score from {analysis.risk_score}, focus on: "
                    f"1) Improving sleep to 7-9 hours, "
                    f"2) Increasing physical activity, "
                    f"3) Maintaining a healthy weight, "
                    f"4) Avoiding smoking and excessive alcohol.")
        else:
            return f"Your risk score of {analysis.risk_score} is good! Maintain your current healthy habits."
    
    else:
        # General risk response
        return (f"Your health profile shows **{analysis.health_status}** with a risk score of **{analysis.risk_score}/100**. "
                f"BMI: {analysis.bmi_value} ({analysis.bmi_category}), "
                f"Sleep: {analysis.sleep_status}. "
                f"{'Consult a healthcare provider for personalized advice.' if analysis.risk_score > 60 else 'Keep up the good work!'}")


def generate_diet_response(user_data: UserData, question: str) -> str:
    """
    Generate response for diet-related questions
    
    Args:
        user_data (UserData): Complete user data
        question (str): User's question
    
    Returns:
        str: Chatbot response about diet
    """
    if not user_data.diet:
        return "I need to generate your diet plan first. Please complete the health analysis to get personalized diet recommendations."
    
    diet = user_data.diet
    
    # Extract specific diet information based on question content
    if "calorie" in question.lower():
        return (f"Your daily recommended calorie intake is **{diet.total_calories} calories**. "
                f"This is tailored to your profile: {user_data.profile.age} years, {user_data.profile.height}cm, {user_data.profile.weight}kg.")
    
    elif "protein" in question.lower():
        return (f"Your daily protein intake should be **{diet.total_protein}g**. "
                f"Protein is essential for muscle maintenance and repair, especially important given your activity level.")
    
    elif "breakfast" in question.lower():
        breakfast = diet.breakfast
        return (f"For breakfast, I recommend: **{breakfast.name}** "
                f"({breakfast.calories} calories, {breakfast.protein}g protein, "
                f"{breakfast.carbohydrates}g carbs, {breakfast.fat}g fat).")
    
    elif "lunch" in question.lower():
        lunch = diet.lunch
        return (f"For lunch, I recommend: **{lunch.name}** "
                f"({lunch.calories} calories, {lunch.protein}g protein, "
                f"{lunch.carbohydrates}g carbs, {lunch.fat}g fat).")
    
    elif "dinner" in question.lower():
        dinner = diet.dinner
        return (f"For dinner, I recommend: **{dinner.name}** "
                f"({dinner.calories} calories, {dinner.protein}g protein, "
                f"{dinner.carbohydrates}g carbs, {dinner.fat}g fat).")
    
    elif "snack" in question.lower():
        snacks = diet.snacks
        return (f"For snacks, I recommend: **{snacks.name}** "
                f"({snacks.calories} calories, {snacks.protein}g protein, "
                f"{snacks.carbohydrates}g carbs, {snacks.fat}g fat).")
    
    else:
        # General diet response
        return (f"Your personalized Indian diet plan includes **{diet.total_calories} calories** daily: "
                f"Protein: {diet.total_protein}g, Carbs: {diet.total_carbohydrates}g, Fat: {diet.total_fat}g. "
                f"This plan is designed for your {analysis.bmi_category if user_data.analysis else 'current'} BMI and health goals.")


def generate_report_response(user_data: UserData, question: str) -> str:
    """
    Generate response for report-related questions
    
    Args:
        user_data (UserData): Complete user data
        question (str): User's question
    
    Returns:
        str: Chatbot response about reports
    """
    # For now, return a placeholder since we'll implement the report module separately
    return "I can generate AI industry reports for you. The report feature analyzes current health and insurance industry trends, providing valuable insights for your health planning. Would you like me to generate a detailed industry report?"


def generate_general_response(user_data: UserData, question: str) -> str:
    """
    Generate response for general health questions
    
    Args:
        user_data (UserData): Complete user data
        question (str): User's question
    
    Returns:
        str: Chatbot response for general questions
    """
    # Check for common health questions
    question_lower = question.lower()
    
    if "how are you" in question_lower or "how am i" in question_lower:
        if user_data.analysis:
            return (f"Based on your health analysis, you have a **{user_data.analysis.health_status}** profile "
                    f"with a risk score of **{user_data.analysis.risk_score}/100**. "
                    f"{'Overall, you\'re doing well!' if user_data.analysis.risk_score < 40 else 'There\'s room for improvement in your health habits.'}")
        else:
            return "I need to analyze your health profile first. Please complete the health assessment in the sidebar."
    
    elif "advice" in question_lower or "tip" in question_lower:
        return ("Here are some general health tips: "
                "1) Get 7-9 hours of quality sleep, "
                "2) Exercise regularly (30 minutes daily), "
                "3) Eat a balanced diet with plenty of fruits and vegetables, "
                "4) Stay hydrated, "
                "5) Avoid smoking and limit alcohol consumption.")
    
    elif "hello" in question_lower or "hi" in question_lower:
        return f"Hello {user_data.profile.name}! I'm your health assistant. I can help you with insurance recommendations, risk analysis, diet plans, and health advice. What would you like to know?"
    
    else:
        return ("I can help you with questions about your health risk, insurance recommendations, diet plans, and general health advice. "
                "Try asking about your risk score, BMI, insurance category, or diet recommendations. "
                "For specific questions, include keywords like 'insurance', 'risk', 'diet', or 'report'.")


def calculate_confidence(question_type: str, user_data: UserData) -> float:
    """
    Calculate confidence score for the response
    
    Args:
        question_type (str): Type of question detected
        user_data (UserData): User data availability
    
    Returns:
        float: Confidence score (0.0-1.0)
    """
    # Base confidence by question type
    base_confidence = {
        "insurance": 0.9,
        "risk": 0.95,
        "diet": 0.85,
        "report": 0.7,
        "general": 0.8
    }
    
    confidence = base_confidence.get(question_type, 0.5)
    
    # Reduce confidence if required data is missing
    if question_type == "insurance" and not user_data.insurance:
        confidence *= 0.3
    elif question_type == "risk" and not user_data.analysis:
        confidence *= 0.3
    elif question_type == "diet" and not user_data.diet:
        confidence *= 0.3
    
    return confidence


def chatbot(user_data: UserData, question: str) -> ChatbotResponse:
    """
    Main chatbot function that processes user questions and generates intelligent responses
    
    Args:
        user_data (UserData): Complete user data
        question (str): User's question
    
    Returns:
        ChatbotResponse: Chatbot's response with metadata
    """
    # Detect the type of question
    question_type = detect_question_type(question)
    
    # Generate response based on question type
    if question_type == "insurance":
        answer = generate_insurance_response(user_data, question)
        tools_used = ["insurance_classifier"]
    elif question_type == "risk":
        answer = generate_risk_response(user_data, question)
        tools_used = ["risk_engine"]
    elif question_type == "diet":
        answer = generate_diet_response(user_data, question)
        tools_used = ["diet_planner"]
    elif question_type == "report":
        answer = generate_report_response(user_data, question)
        tools_used = ["report_generator"]
    else:  # general
        answer = generate_general_response(user_data, question)
        tools_used = ["general_knowledge"]
    
    # Calculate confidence score
    confidence = calculate_confidence(question_type, user_data)
    
    # Return chatbot response
    return ChatbotResponse(
        question=question,
        answer=answer,
        confidence=confidence,
        tools_used=tools_used
    )
