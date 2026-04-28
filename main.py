"""
Main Streamlit Application for Health Tracker and Insurance Recommendation System
This is the main UI file that creates the complete Streamlit interface with all tabs
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Import all our custom modules
from models import UserData, UserProfile, Lifestyle, SleepInfo, HealthStatus, FamilyHistory
from risk_engine import analyze_health
from insurance import insurance_category
from chatbot import chatbot
from report import generate_ai_report, get_report_summary
from api import fetch_insurance_plans, calculate_premium_estimate
from utils import (
    create_indian_diet_plan, generate_blood_predictions, create_blood_report_dataframe,
    plot_blood_trends, get_health_advice, validate_user_input, get_bmi_color, get_risk_level_color
)

# Set page configuration
st.set_page_config(
    page_title="Health Tracker & Insurance System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
    .warning-message {
        background-color: #fff3cd;
        color: #856404;
        padding: 1rem;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'user_data' not in st.session_state:
        st.session_state.user_data = None
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

def create_sidebar_inputs():
    """Create all input fields in the sidebar"""
    st.sidebar.markdown("## 📋 User Information")
    
    # Basic Information
    st.sidebar.markdown("### Basic Details")
    name = st.sidebar.text_input("Name", value="Shahina", help="Enter your full name")
    age = st.sidebar.number_input("Age", min_value=1, max_value=120, value=22, help="Your age in years")
    gender = st.sidebar.selectbox("Gender", ["Male", "Female", "Other"], index=1, help="Select your gender")
    height = st.sidebar.number_input("Height (cm)", min_value=50, max_value=250, value=160, help="Height in centimeters")
    weight = st.sidebar.number_input("Weight (kg)", min_value=10, max_value=300, value=65, help="Weight in kilograms")
    income = st.sidebar.number_input("Income (monthly)", min_value=0, value=50000, help="Monthly income in local currency")
    
    # Lifestyle Information
    st.sidebar.markdown("### Lifestyle")
    smoking = st.sidebar.selectbox("Smoking", ["No", "Yes"], index=0, help="Do you smoke?")
    alcohol = st.sidebar.selectbox("Alcohol", ["No", "Yes"], index=1, help="Do you consume alcohol?")
    activity_level = st.sidebar.selectbox("Activity Level", ["Low", "Moderate", "High"], index=1, help="Your physical activity level")
    
    # Sleep Information
    st.sidebar.markdown("### Sleep")
    sleep_hours = st.sidebar.slider("Sleep Hours", min_value=1.0, max_value=12.0, value=6.0, step=0.5, help="Hours of sleep per night")
    sleep_quality = st.sidebar.selectbox("Sleep Quality", ["Poor", "Average", "Good"], index=1, help="How would you rate your sleep quality?")
    
    # Health Information
    st.sidebar.markdown("### Health")
    existing_conditions = st.sidebar.selectbox("Existing Conditions", ["None", "Diabetes", "BP", "Other"], index=0, help="Any existing health conditions")
    
    # Family History
    st.sidebar.markdown("### Family History")
    mother_disease = st.sidebar.checkbox("Mother Disease", value=False, help="Does your mother have any disease?")
    father_disease = st.sidebar.checkbox("Father Disease", value=True, help="Does your father have any disease?")
    sibling_disease = st.sidebar.checkbox("Sibling Disease", value=True, help="Do your siblings have any disease?")
    
    # Analyze button
    analyze_button = st.sidebar.button("🔍 Analyze Health", type="primary", help="Click to analyze your health profile")
    
    return {
        'name': name, 'age': age, 'gender': gender, 'height': height, 'weight': weight, 'income': income,
        'smoking': smoking, 'alcohol': alcohol, 'activity_level': activity_level,
        'sleep_hours': sleep_hours, 'sleep_quality': sleep_quality,
        'existing_conditions': existing_conditions,
        'mother_disease': mother_disease, 'father_disease': father_disease, 'sibling_disease': sibling_disease,
        'analyze_button': analyze_button
    }

def create_user_data(inputs):
    """Create UserData object from inputs"""
    # Create individual objects
    profile = UserProfile(
        name=inputs['name'],
        age=inputs['age'],
        gender=inputs['gender'],
        height=inputs['height'],
        weight=inputs['weight'],
        income=inputs['income']
    )
    
    lifestyle = Lifestyle(
        smoking=inputs['smoking'],
        alcohol=inputs['alcohol'],
        activity_level=inputs['activity_level']
    )
    
    sleep = SleepInfo(
        sleep_hours=inputs['sleep_hours'],
        sleep_quality=inputs['sleep_quality']
    )
    
    health = HealthStatus(
        existing_conditions=inputs['existing_conditions']
    )
    
    family = FamilyHistory(
        mother_disease=inputs['mother_disease'],
        father_disease=inputs['father_disease'],
        sibling_disease=inputs['sibling_disease']
    )
    
    return UserData(profile=profile, lifestyle=lifestyle, sleep=sleep, health=health, family=family)

def display_health_tab():
    """Display Health Analysis tab"""
    st.markdown("## 🏥 Health Analysis")
    
    if not st.session_state.analysis_complete:
        st.warning("Please complete the health analysis from the sidebar first.")
        return
    
    user_data = st.session_state.user_data
    analysis = user_data.analysis
    
    # User Profile Section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 👤 User Profile")
        st.write(f"**Name:** {user_data.profile.name}")
        st.write(f"**Age:** {user_data.profile.age} years")
        st.write(f"**Gender:** {user_data.profile.gender}")
    
    with col2:
        st.markdown("### 📊 BMI Analysis")
        bmi_color = get_bmi_color(analysis.bmi_category)
        st.markdown(f"**BMI Value:** {analysis.bmi_value}")
        st.markdown(f"**BMI Category:** <span style='color:{bmi_color}'>{analysis.bmi_category}</span>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("### 😴 Sleep Analysis")
        st.write(f"**Sleep Hours:** {user_data.sleep.sleep_hours} hours")
        st.write(f"**Sleep Quality:** {user_data.sleep.sleep_quality}")
        st.write(f"**Sleep Status:** {analysis.sleep_status}")
    
    # Health Status Section
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        risk_color = get_risk_level_color(analysis.risk_score)
        st.markdown("### 🎯 Overall Health Status")
        st.markdown(f"**Health Status:** <span style='color:{risk_color}'>{analysis.health_status}</span>", unsafe_allow_html=True)
        st.markdown(f"**Risk Score:** <span style='color:{risk_color}'>{analysis.risk_score}/100</span>", unsafe_allow_html=True)
        
        # Progress bar for risk score
        st.progress(analysis.risk_score / 100)
    
    with col2:
        st.markdown("### 🏃 Lifestyle Factors")
        st.write(f"**Smoking:** {user_data.lifestyle.smoking}")
        st.write(f"**Alcohol:** {user_data.lifestyle.alcohol}")
        st.write(f"**Activity Level:** {user_data.lifestyle.activity_level}")
        st.write(f"**Existing Conditions:** {user_data.health.existing_conditions}")
    
    # Health Advice
    st.markdown("---")
    st.markdown("### 💡 Personalized Health Advice")
    advice = get_health_advice(analysis.risk_score, analysis.bmi_category, analysis.sleep_status)
    for i, tip in enumerate(advice, 1):
        st.write(f"{i}. {tip}")

def display_diet_tab():
    """Display Diet Plan tab"""
    st.markdown("## 🍽️ Indian Diet Plan")
    
    if not st.session_state.analysis_complete:
        st.warning("Please complete the health analysis from the sidebar first.")
        return
    
    user_data = st.session_state.user_data
    
    if not user_data.diet:
        st.info("Generating diet plan...")
        # Generate diet plan
        diet = create_indian_diet_plan(
            user_data.analysis.bmi_category,
            user_data.lifestyle.activity_level,
            user_data.profile.age
        )
        user_data.diet = diet
    
    diet = user_data.diet
    
    # Display meal table
    st.markdown("### 📋 Daily Meal Plan")
    
    # Create meal data
    meal_data = {
        "Meal": ["Breakfast", "Lunch", "Snacks", "Dinner"],
        "Food": [diet.breakfast.name, diet.lunch.name, diet.snacks.name, diet.dinner.name],
        "Calories": [diet.breakfast.calories, diet.lunch.calories, diet.snacks.calories, diet.dinner.calories],
        "Protein (g)": [diet.breakfast.protein, diet.lunch.protein, diet.snacks.protein, diet.dinner.protein],
        "Carbs (g)": [diet.breakfast.carbohydrates, diet.lunch.carbohydrates, diet.snacks.carbohydrates, diet.dinner.carbohydrates],
        "Fat (g)": [diet.breakfast.fat, diet.lunch.fat, diet.snacks.fat, diet.dinner.fat]
    }
    
    df_meals = pd.DataFrame(meal_data)
    st.dataframe(df_meals, use_container_width=True)
    
    # Display nutrition totals
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Calories", f"{diet.total_calories} kcal")
    
    with col2:
        st.metric("Total Protein", f"{diet.total_protein}g")
    
    with col3:
        st.metric("Total Carbs", f"{diet.total_carbohydrates}g")
    
    with col4:
        st.metric("Total Fat", f"{diet.total_fat}g")
    
    # Nutrition breakdown chart
    st.markdown("---")
    st.markdown("### 📊 Nutrition Breakdown")
    
    fig, ax = plt.subplots(figsize=(8, 4))
    nutrients = ['Protein', 'Carbohydrates', 'Fat']
    values = [diet.total_protein, diet.total_carbohydrates, diet.total_fat]
    colors = ['#ff9999', '#66b3ff', '#99ff99']
    
    ax.pie(values, labels=nutrients, colors=colors, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')
    plt.title('Daily Nutrition Distribution')
    st.pyplot(fig)

def display_blood_tab():
    """Display Blood Report tab"""
    st.markdown("## 🩺 Blood Report Prediction")
    
    if not st.session_state.analysis_complete:
        st.warning("Please complete the health analysis from the sidebar first.")
        return
    
    user_data = st.session_state.user_data
    
    if not user_data.blood:
        st.info("Generating blood report predictions...")
        # Generate blood predictions
        blood = generate_blood_predictions(
            user_data.analysis.risk_score,
            user_data.profile.age,
            user_data.health.existing_conditions
        )
        user_data.blood = blood
    
    blood = user_data.blood
    
    # Display data table
    st.markdown("### 📋 6-Month Blood Report Trends")
    df_blood = create_blood_report_dataframe(blood)
    st.dataframe(df_blood, use_container_width=True)
    
    # Display line chart
    st.markdown("---")
    st.markdown("### 📈 Blood Trends Visualization")
    fig = plot_blood_trends(blood)
    st.pyplot(fig)
    
    # Display normal ranges
    st.markdown("---")
    st.markdown("### 🎯 Normal Ranges Reference")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Blood Sugar (Fasting)**")
        st.write("Normal: 70-100 mg/dL")
        st.write("Prediabetic: 100-125 mg/dL")
        st.write("Diabetic: >125 mg/dL")
    
    with col2:
        st.markdown("**Cholesterol**")
        st.write("Normal: <200 mg/dL")
        st.write("Borderline: 200-239 mg/dL")
        st.write("High: ≥240 mg/dL")
    
    with col3:
        st.markdown("**Hemoglobin**")
        st.write("Male: 13.5-17.5 g/dL")
        st.write("Female: 12.0-15.5 g/dL")
        st.write("Children: 11.0-16.0 g/dL")

def display_insurance_tab():
    """Display Insurance tab"""
    st.markdown("## 🛡️ Insurance Recommendation")
    
    if not st.session_state.analysis_complete:
        st.warning("Please complete the health analysis from the sidebar first.")
        return
    
    user_data = st.session_state.user_data
    
    if not user_data.insurance:
        st.info("Analyzing insurance options...")
        # Generate insurance classification
        insurance = insurance_category(user_data.analysis, user_data.family, user_data.health)
        user_data.insurance = insurance
    
    insurance = user_data.insurance
    
    # Display insurance classification
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📋 Insurance Classification")
        st.markdown(f"**Category:** {insurance.category}")
        st.markdown(f"**Category Name:** {insurance.category_name}")
        st.markdown(f"**Recommended Plan:** {insurance.recommended_plan}")
        st.markdown(f"**Premium Estimate:** {insurance.premium_estimate}")
    
    with col2:
        st.markdown("### ⚠️ Risk Factors")
        if insurance.risk_factors:
            for factor in insurance.risk_factors:
                st.write(f"• {factor}")
        else:
            st.write("No significant risk factors identified")
    
    # Fetch API plans
    st.markdown("---")
    st.markdown("### 🌐 Available Insurance Plans")
    
    # Fetch plans for the user's category
    api_response = fetch_insurance_plans(insurance.category)
    
    if api_response.success and api_response.data:
        plans = api_response.data['data']['plans']
        
        # Display plans in a table
        plan_data = []
        for plan in plans:
            plan_data.append({
                "Plan Name": plan['name'],
                "Category": plan['category'],
                "Coverage": plan['coverage'],
                "Premium Range": plan['premium_range'],
                "Max Coverage": plan['max_coverage']
            })
        
        df_plans = pd.DataFrame(plan_data)
        st.dataframe(df_plans, use_container_width=True)
        
        # Detailed plan information
        st.markdown("---")
        st.markdown("### 📄 Plan Details")
        selected_plan = st.selectbox("Select a plan to view details", [plan['name'] for plan in plans])
        
        for plan in plans:
            if plan['name'] == selected_plan:
                st.markdown(f"#### {plan['name']}")
                st.markdown(f"**Coverage:** {plan['coverage']}")
                st.markdown(f"**Deductible:** {plan['deductible']}")
                st.markdown(f"**Maximum Coverage:** {plan['max_coverage']}")
                st.markdown("**Features:**")
                for feature in plan['features']:
                    st.write(f"• {feature}")
                break
    else:
        st.error("Unable to fetch insurance plans at the moment.")

def display_chatbot_tab():
    """Display Chatbot tab"""
    st.markdown("## 🤖 AI Health Assistant")
    
    if not st.session_state.analysis_complete:
        st.warning("Please complete the health analysis from the sidebar first.")
        return
    
    user_data = st.session_state.user_data
    
    # Chat interface
    st.markdown("### 💬 Ask me anything about your health!")
    
    # Display chat history
    if st.session_state.chat_history:
        for i, message in enumerate(st.session_state.chat_history):
            if i % 2 == 0:  # User message
                st.markdown(f"**👤 You:** {message}")
            else:  # Bot message
                st.markdown(f"**🤖 Assistant:** {message}")
    
    # Input field
    user_question = st.text_input("Type your question here:", key="chat_input", help="Ask about your health, insurance, diet, or risk factors")
    
    if st.button("Send", key="send_button") and user_question:
        # Get chatbot response
        response = chatbot(user_data, user_question)
        
        # Add to chat history
        st.session_state.chat_history.append(user_question)
        st.session_state.chat_history.append(response.answer)
        
        # Clear input and rerun
        st.rerun()
    
    # Sample questions
    st.markdown("---")
    st.markdown("### 💡 Sample Questions")
    sample_questions = [
        "What is my risk score?",
        "What insurance category am I in?",
        "What diet plan do you recommend?",
        "How can I improve my health?",
        "What does my BMI mean?"
    ]
    
    col1, col2 = st.columns(2)
    for i, question in enumerate(sample_questions):
        if i % 2 == 0:
            with col1:
                if st.button(question, key=f"sample_{i}"):
                    st.session_state.chat_history.append(question)
                    response = chatbot(user_data, question)
                    st.session_state.chat_history.append(response.answer)
                    st.rerun()
        else:
            with col2:
                if st.button(question, key=f"sample_{i}"):
                    st.session_state.chat_history.append(question)
                    response = chatbot(user_data, question)
                    st.session_state.chat_history.append(response.answer)
                    st.rerun()
    
    # Clear chat button
    if st.button("Clear Chat History", key="clear_chat"):
        st.session_state.chat_history = []
        st.rerun()

def main():
    """Main application function"""
    # Initialize session state
    initialize_session_state()
    
    # Page header
    st.markdown('<h1 class="main-header">🏥 Health Tracker & Insurance Recommendation System</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #666;">Your personalized health analysis and insurance recommendation platform</p>', unsafe_allow_html=True)
    
    # Create sidebar inputs
    inputs = create_sidebar_inputs()
    
    # Handle analyze button click
    if inputs['analyze_button']:
        # Validate inputs
        validation_errors = validate_user_input(
            inputs['name'], inputs['age'], inputs['height'], inputs['weight']
        )
        
        if validation_errors:
            for error in validation_errors:
                st.error(error)
        else:
            # Create user data
            user_data = create_user_data(inputs)
            
            # Perform health analysis
            analysis = analyze_health(
                user_data.profile, user_data.lifestyle, user_data.sleep,
                user_data.health, user_data.family
            )
            user_data.analysis = analysis
            
            # Store in session state
            st.session_state.user_data = user_data
            st.session_state.analysis_complete = True
            
            # Show success message
            st.success("✅ Health analysis completed successfully!")
            st.rerun()
    
    # Create tabs only if analysis is complete
    if st.session_state.analysis_complete:
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["🏥 Health", "🍽️ Diet", "🩺 Blood Report", "🛡️ Insurance", "🤖 Chatbot"])
        
        with tab1:
            display_health_tab()
        
        with tab2:
            display_diet_tab()
        
        with tab3:
            display_blood_tab()
        
        with tab4:
            display_insurance_tab()
        
        with tab5:
            display_chatbot_tab()
    else:
        # Show welcome message
        st.markdown("---")
        st.markdown("### 🌟 Welcome to Your Health Journey!")
        st.markdown("""
        This comprehensive health tracking system provides:
        - **Personalized Health Analysis** based on your lifestyle and medical history
        - **Custom Indian Diet Plans** tailored to your BMI and activity level
        - **6-Month Blood Report Predictions** to track your health trends
        - **Insurance Recommendations** with 10-category classification system
        - **AI Chatbot** to answer all your health-related questions
        
        **Get Started:** Fill in your details in the sidebar and click "Analyze Health" to begin!
        """)
        
        # Sample output preview
        st.markdown("---")
        st.markdown("### 📊 Sample Output (Shahina's Profile)")
        st.markdown("""
        Based on the sample input provided:
        - **BMI:** 25.4 → Overweight
        - **Sleep:** Moderate (6 hours)
        - **Health Status:** Moderate Risk
        - **Insurance Category:** 5 or 6
        - **Diet:** Customized Indian meal plan
        - **Blood Trends:** 6-month predictive analysis
        """)

if __name__ == "__main__":
    main()
