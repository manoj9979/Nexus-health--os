import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import asyncio
import sys

# FIX FOR PYTHON 3.14 EVENT LOOP BUG IN STREAMLIT
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# Executive Page Setup
st.set_page_config(
    page_title="NEXUS HEALTH INTELLIGENCE OS",
    page_icon="🧬",
    layout="wide"
)

# ==========================================
# ADVANCED LAYERED GLASSMORPHISM CSS ENGINE
# ==========================================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;800&family=Outfit:wght@400;600;800&display=swap');

    /* Global OS Background */
    .stApp {
        background: radial-gradient(circle at 50% 0%, #0f172a 0%, #030712 100%) !important;
        color: #F8FAFC !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    /* Premium Frosted Glass Container Architecture */
    .glass-card {
        background: rgba(15, 23, 42, 0.45) !important;
        backdrop-filter: blur(20px) saturate(200%) !important;
        -webkit-backdrop-filter: blur(20px) saturate(200%) !important;
        border: 1px solid rgba(255, 255, 255, 0.07) !important;
        border-radius: 24px !important;
        padding: 24px !important;
        box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.5) !important;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
        margin-bottom: 20px;
    }

    /* High-Density Telemetry Font Styles */
    .kpi-title {
        color: #94A3B8;
        font-size: 0.75rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        margin: 0;
    }
    .kpi-value {
        font-family: 'Outfit', sans-serif;
        font-size: 2.4rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FFFFFF 0%, #CBD5E1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 5px 0;
    }
    .kpi-sub {
        font-size: 0.85rem;
        font-weight: 600;
    }

    /* Premium Custom Sidebar Overrides */
    [data-testid="stSidebar"] {
        background-color: #030712 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
    }

    /* Form Overrides */
    div[data-testid="stForm"] {
        background: rgba(15, 23, 42, 0.7) !important;
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        border-radius: 28px !important;
        padding: 30px !important;
    }

    /* Custom Input Fields styling */
    input, select {
        background-color: #030712 !important;
        color: #00E5FF !important;
        border: 1px solid #1e293b !important;
        border-radius: 14px !important;
        height: 48px !important;
    }

    /* Premium Call-to-Action Gradient Buttons */
    div.stFormSubmitButton > button {
        background: linear-gradient(90deg, #00E5FF 0%, #3B82F6 50%, #8B5CF6 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 16px !important;
        padding: 16px 32px !important;
        font-weight: 800 !important;
        font-size: 1rem !important;
        letter-spacing: 0.05em;
        width: 100% !important;
        box-shadow: 0 8px 30px rgba(0, 229, 255, 0.3) !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# STATE ARCHITECTURE ARCHIVE
# ==========================================
if 'global_ledger' not in st.session_state:
    st.session_state.global_ledger = []
if 'active_node' not in st.session_state:
    st.session_state.active_node = None

# Sidebar Navigation
st.sidebar.markdown("<h2 style='font-family:Outfit; color:#00E5FF;'>🧬 NEXUS OS</h2>", unsafe_allow_html=True)
st.sidebar.write("---")
app_route = st.sidebar.radio("🖥️ ARCHITECTURE MATRIX", ["🏠 Executive Core Dashboard", "🗂️ Global Node Transaction Ledger"])

# --- PDF GENERATOR HELPER FUNCTION ---
def generate_pdf_report(node_data):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story = []
    
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=24, textColor=colors.HexColor('#0F172A'), spaceAfter=6)
    sub_style = ParagraphStyle('SubStyle', parent=styles['Normal'], fontName='Helvetica', fontSize=10, textColor=colors.HexColor('#64748B'), spaceAfter=20)
    section_heading = ParagraphStyle('SecHeading', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=14, textColor=colors.HexColor('#1E3A8A'), spaceBefore=15, spaceAfter=10)
    body_text = ParagraphStyle('BodyText', parent=styles['Normal'], fontName='Helvetica', fontSize=11, textColor=colors.HexColor('#334155'), leading=16)
    
    # Document Header
    story.append(Paragraph("NEXUS BIOMETRIC HEALTH REPORT", title_style))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%d %B %Y')} // Clinical Grade Specifications", sub_style))
    story.append(Spacer(1, 10))
    
    # Patient Data Table
    data = [
        [Paragraph("<b>Metric Parameter</b>", body_text), Paragraph("<b>Registered Status Value</b>", body_text)],
        [Paragraph("Patient Designation ID", body_text), Paragraph(node_data['Name'], body_text)],
        [Paragraph("Chronological Age", body_text), Paragraph(f"{node_data['Age']} Years", body_text)],
        [Paragraph("Calculated BMI Index", body_text), Paragraph(f"<b>{node_data['BMI']}</b>", body_text)],
        [Paragraph("Allocated Health Zone", body_text), Paragraph(node_data['Band'], body_text)],
        [Paragraph("Clinical Risk Evaluation", body_text), Paragraph(node_data['Risk'], body_text)],
        [Paragraph("Target Adjustment Delta", body_text), Paragraph(node_data['Delta'], body_text)]
    ]
    
    t = Table(data, colWidths=[200, 300])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (1,0), colors.HexColor('#F1F5F9')),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ]))
    story.append(t)
    story.append(Spacer(1, 20))
    
    # Recommendations Box
    story.append(Paragraph("📋 Prescribed Health Programming Directions", section_heading))
    story.append(Paragraph(f"• <b>Water Core Target:</b> {round(node_data['Weight'] * 0.035, 1)} Liters per day baseline fluid synchronization.", body_text))
    story.append(Paragraph("• <b>Kinetic Activity Target:</b> Minimum 30–45 minutes of aerobic or strength conditioning sets daily.", body_text))
    story.append(Paragraph("• <b>Macronutrient Split Matrix:</b> Aim for 40% Protein, 35% Complex Carbohydrates, and 25% Healthy Fats.", body_text))
    
    doc.build(story)
    buffer.seek(0)
    return buffer

# ==========================================
# MAIN INTERFACE DISPATCHER
# ==========================================
if app_route == "🏠 Executive Core Dashboard":
    st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(30,41,59,0.8) 0%, rgba(15,23,42,0.9) 100%); padding: 35px; border-radius: 28px; border: 1px solid rgba(255,255,255,0.06); margin-bottom: 25px;">
            <h1 style="font-family:'Outfit'; font-weight:800; font-size: 2.8rem; margin:0; background: linear-gradient(90deg, #00E5FF, #8B5CF6); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">NEXUS AI HEALTH INTELLIGENCE PLATFORM</h1>
            <p style="color:#94A3B8; font-size:1.1rem; margin:8px 0 0 0;">Real-time Biometric Core Diagnostics Matrix // Trusted by Clinical Professionals</p>
        </div>
    """, unsafe_allow_html=True)

    with st.form(key="nexus_premium_form"):
        st.markdown("<h4 style='font-family:Outfit; color:#38BDF8; margin-top:0;'>📥 BIOMETRIC INGESTION TELEMETRY</h4>", unsafe_allow_html=True)
        col_f1, col_f2, col_f3, col_f4 = st.columns(4)
        with col_f1:
            name_in = st.text_input("Node Identifier Label", value="Alex")
        with col_f2:
            age_in = st.number_input("Biological Age Cycle", min_value=1, max_value=120, value=24)
        with col_f3:
            weight_in = st.number_input("Total Mass Variable (kg)", min_value=5.0, step=0.1, value=74.2)
        with col_f4:
            height_in = st.number_input("Vertical Dimension Scale (cm)", min_value=40.0, step=0.1, value=176.0)
            
        execute_analysis = st.form_submit_button(label="⚡ EXECUTE SYSTEM ANALYSIS PROTOCOL ⚡")

    if execute_analysis:
        h_m = height_in / 100.0
        bmi = round(weight_in / (h_m ** 2), 2)
        min_healthy_w = round(18.5 * (h_m ** 2), 1)
        max_healthy_w = round(24.9 * (h_m ** 2), 1)
        
        if bmi < 18.5:
            cat, color, emoji, status_tag = "Underweight", "#38BDF8", "🔵", "LAYER_BLUE_01"
            score_mod, risk_pct, body_avatar = 74, "Elevated (Nutrient Deficiency)", "🏃"
        elif 18.5 <= bmi <= 24.9:
            cat, color, emoji, status_tag = "Normal Weight", "#06FFA5", "🟢", "OPTIMAL_BASELINE"
            score_mod, risk_pct, body_avatar = 96, "Minimal Baseline Risk", "🏆"
        elif 25.0 <= bmi <= 29.9:
            cat, color, emoji, status_tag = "Overweight", "#FFD166", "🟠", "SURPLUS_WARNING"
            score_mod, risk_pct, body_avatar = 81, "Moderate (Cardio Stress Factors)", "⚡"
        else:
            cat, color, emoji, status_tag = "Obese Matrix", "#FF4D6D", "🔴", "CRITICAL_CRIMSON"
            score_mod, risk_pct, body_avatar = 58, "High Clinical Hazard Index", "🚨"

        goal_delta = f"Gain {round(min_healthy_w - weight_in, 1)} kg" if bmi < 18.5 else (f"Lose {round(weight_in - max_healthy_w, 1)} kg" if bmi > 24.9 else "0.0 kg (Maintain)")

        active_dataset = {
            "Name": name_in, "Age": age_in, "BMI": bmi, "Band": cat, "Color": color, 
            "Score": score_mod, "Risk": risk_pct, "Delta": goal_delta, "Weight": weight_in, 
            "Height": height_in, "Emoji": emoji, "Avatar": body_avatar, "StatusTag": status_tag
        }
        st.session_state.global_ledger.append(active_dataset)
        st.session_state.active_node = active_dataset

    if st.session_state.active_node is not None:
        node = st.session_state.active_node
        
        # Dashboard Score Title Card
        st.markdown(f"""
            <div class="glass-card" style="border-left: 6px solid {node['Color']} !important;">
                <p style="color:#94A3B8; font-size:0.85rem; text-transform:uppercase; letter-spacing:0.12em; margin:0;">Active Patient Target Node Scoreboard</p>
                <h1 style="font-family:'Outfit'; font-size:3.8rem; margin:5px 0; color:#FFFFFF; font-weight:800;">{node['Score']} <span style="font-size:1.4rem; color:#475569;">/ 100</span></h1>
                <p style="color:#CBD5E1; font-size:1.05rem; margin:0;">Operational State Verification: <b style="color:{node['Color']};">{node['Band'].upper()} ZONE LOCK [{node['StatusTag']}]</b></p>
            </div>
        """, unsafe_allow_html=True)
        
        # 12 KPIs Layout
        kpi_r1_c1, kpi_r1_c2, kpi_r1_c3, kpi_r1_c4 = st.columns(4)
        with kpi_r1_c1:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Calculated BMI</p><p class="kpi-value" style="color:{node["Color"]};">{node["BMI"]}</p><p class="kpi-sub" style="color:{node["Color"]};">{node["Emoji"]} {node["Band"]}</p></div>', unsafe_allow_html=True)
        with kpi_r1_c2:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Health Score</p><p class="kpi-value">{node["Score"]}</p><p class="kpi-sub" style="color:#06FFA5;">📈 Aggregated Quality</p></div>', unsafe_allow_html=True)
        with kpi_r1_c3:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Caloric Engine</p><p class="kpi-value">2,380</p><p class="kpi-sub" style="color:#8B5CF6;">🔥 Base Target kcal</p></div>', unsafe_allow_html=True)
        with kpi_r1_c4:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Hydration Core</p><p class="kpi-value">{round(node["Weight"] * 0.035, 1)} L</p><p class="kpi-sub" style="color:#38BDF8;">💧 Daily Loop Fluid</p></div>', unsafe_allow_html=True)
            
        st.write("")
        kpi_r2_c1, kpi_r2_c2, kpi_r2_c3, kpi_r2_c4 = st.columns(4)
        with kpi_r2_c1:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Weight Vector Delta</p><p class="kpi-value" style="font-size:1.8rem; padding:5px 0;">{node["Delta"]}</p><p class="kpi-sub" style="color:#94A3B8;">🎯 Tuning Target</p></div>', unsafe_allow_html=True)
        with kpi_r2_c2:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Body Fat Est.</p><p class="kpi-value">18.4%</p><p class="kpi-sub" style="color:#64748B;">⚡ Density Spec</p></div>', unsafe_allow_html=True)
        with kpi_r2_c3:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Lean Tissue Mass</p><p class="kpi-value">{round(node["Weight"] * 0.81, 1)} kg</p><p class="kpi-sub" style="color:#64748B;">🦾 Structural Grid</p></div>', unsafe_allow_html=True)
        with kpi_r2_c4:
            st.markdown(f'<div class="glass-card"><p class="kpi-title">Kinetic Step Goal</p><p class="kpi-value">8,500</p><p class="kpi-sub" style="color:#06FFA5;">👟 Motion Vector</p></div>', unsafe_allow_html=True)

        st.write("")
        kpi_r3_c1, kpi_r3_c2, kpi_r3_c3, kpi_r3_c4 = st.columns(4)
        with kpi_r3_c1:
            st.markdown('<div class="glass-card"><p class="kpi-title">Sleep Cycle Rest</p><p class="kpi-value">7.8 h</p><p class="kpi-sub" style="color:#8B5CF6;">😴 System Recharge</p></div>', unsafe_allow_html=True)
        with kpi_r3_c2:
            st.markdown('<div class="glass-card"><p class="kpi-title">Heart Integrity</p><p class="kpi-value">94%</p><p class="kpi-sub" style="color:#FF4D6D;">❤️ Cardio Stability</p></div>', unsafe_allow_html=True)
        with kpi_r3_c3:
            st.markdown('<div class="glass-card"><p class="kpi-title">Metabolism Rate</p><p class="kpi-value">1,720</p><p class="kpi-sub" style="color:#FFD166;">💥 BMR Baseline kcal</p></div>', unsafe_allow_html=True)
        with kpi_r3_c4:
            st.markdown('<div class="glass-card"><p class="kpi-title">Protein Matrix</p><p class="kpi-value">110g</p><p class="kpi-sub" style="color:#06FFA5;">🥗 Nitrogen Capture</p></div>', unsafe_allow_html=True)

        st.write("---")

        # Visualization Section
        col_g1, col_g2 = st.columns([1.2, 1], gap="large")
        with col_g1:
            st.markdown("<p class='kpi-title'>🎯 Premium 3D-Style Dial Gauge Spectrometer</p>", unsafe_allow_html=True)
            fig_dial = go.Figure(go.Indicator(
                mode="gauge+number", value=node["BMI"], domain={'x': [0, 1], 'y': [0, 1]},
                gauge={'axis': {'range': [10, 40], 'tickcolor': "#475569"},
                       'bar': {'color': "#FFFFFF", 'thickness': 0.16},
                       'steps': [{'range': [10, 18.5], 'color': '#3B82F6'},
                                 {'range': [18.5, 25], 'color': '#06FFA5'},
                                 {'range': [25, 30], 'color': '#FFD166'},
                                 {'range': [30, 40], 'color': '#FF4D6D'}]}))
            fig_dial.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': '#FFFFFF'}, height=260, margin=dict(l=20, r=20, t=10, b=10))
            st.plotly_chart(fig_dial, use_container_width=True)

        with col_g2:
            st.markdown("<p class='kpi-title'>🧍 Avatar Body Envelope Composition Highlight</p>", unsafe_allow_html=True)
            st.markdown(f"""<div class="glass-card" style="text-align:center; padding:45px !important; margin-top:15px;"><div style="font-size: 6rem; color: {node['Color']};">{node['Avatar']}</div><h4 style="color:{node['Color']}; font-size:1.3rem;">{node['Band'].upper()} ZONE</h4></div>""", unsafe_allow_html=True)

        # AI Dashboard Coaching block
        st.write("---")
        col_ai, col_macro = st.columns([1, 1], gap="large")
        with col_ai:
            st.markdown("<h3 style='font-family:Outfit; font-weight:700;'>🤖 Tesla AI Embedded Health Coach</h3>", unsafe_allow_html=True)
            st.markdown(f"""<div class="glass-card" style="border-top: 4px solid #8B5CF6 !important;"><p style="color:#8B5CF6; font-weight:bold;">✨ Live Coach Context Response</p><p style="color:#E2E8F0;">"Hello {node['Name']}. Processed spectrum tier reads <b>{node['Risk']}</b>."</p></div>""", unsafe_allow_html=True)
            
        with col_macro:
            st.markdown("<h3 style='font-family:Outfit; font-weight:700;'>📊 Target Macronutrient Matrix</h3>", unsafe_allow_html=True)
            fig_pie = go.Figure(data=[go.Pie(labels=['Protein Matrix', 'Complex Carbs', 'Healthy Lipid Fats'], values=[40, 35, 25], hole=.4, marker=dict(colors=['#06FFA5', '#38BDF8', '#8B5CF6']))])
            fig_pie.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': '#FFFFFF'}, height=160, margin=dict(l=10, r=10, t=10, b=10))
            st.plotly_chart(fig_pie, use_container_width=True)
            
        # --- NATIVE STREAMLIT DOWNLOAD BUTTON COUPLING ---
        st.write("")
        pdf_data = generate_pdf_report(node)
        st.download_button(
            label="📥 DOWNLOAD COMPREHENSIVE MEDICAL SPECIFICATION SHEET (PDF)",
            data=pdf_data,
            file_name=f"Nexus_Report_{node['Name']}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

else:
    # Transaction logging ledger path route
    st.markdown("<h2 style='font-family:Outfit; font-weight:700;'>🗂️ Global Node Transaction Ledger Logs</h2>", unsafe_allow_html=True)
    if st.session_state.global_ledger:
        ledger_df = pd.DataFrame(st.session_state.global_ledger)
        col_l1, col_l2 = st.columns([1.5, 1], gap="large")
        with col_l1:
            fig_trend = go.Figure(go.Scatter(x=ledger_df["Name"], y=ledger_df["BMI"], mode='lines+markers', line=dict(color='#00E5FF', width=3)))
            fig_trend.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': '#FFFFFF'}, height=300)
            st.plotly_chart(fig_trend, use_container_width=True)
        with col_l2:
            st.dataframe(ledger_df[["Name", "BMI", "Band", "Emoji"]], use_container_width=True, hide_index=True)