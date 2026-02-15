import streamlit as st
import pandas as pd
import plotly.express as px
from screening_logic import calculate_metrics, apply_filters
from utils import load_data, convert_df_to_csv, format_currency

# Page Config
st.set_page_config(
    page_title="Value Investor Pro | Screening Tool",
    page_icon="📈",
    layout="wide"
)

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# App Title & Header
st.title("📈 Value Investor Pro")
st.markdown("### Fundamental Analysis & Company Screening")

# Sidebar - Configuration
with st.sidebar:
    st.header("📁 Data Source")
    uploaded_file = st.file_uploader("Upload Company Financials", type=["csv", "xlsx"])
    
    st.divider()
    st.header("⚙️ Screening Criteria")
    
    pe_range = st.slider("P/E Ratio Range", 0.0, 100.0, (0.0, 25.0))
    pb_range = st.slider("P/B Ratio Range", 0.0, 20.0, (0.0, 3.0))
    de_range = st.slider("Max Debt-to-Equity", 0.0, 5.0, 1.5)
    roe_min = st.slider("Min ROE %", -50.0, 100.0, 10.0)
    div_yield_min = st.slider("Min Dividend Yield %", 0.0, 20.0, 1.0)

# Main Application Logic
if uploaded_file is not None:
    try:
        # Load and process data
        raw_df = load_data(uploaded_file)
        processed_df = calculate_metrics(raw_df)
        
        # Prepare filters
        filters = {
            'P/E Ratio': pe_range,
            'P/B Ratio': pb_range,
            'Debt to Equity': (0.0, de_range),
            'ROE %': (roe_min, 1000.0),
            'Dividend Yield %': (div_yield_min, 100.0)
        }
        
        # Apply filters
        filtered_df = apply_filters(processed_df, filters)
        
        # Metrics Overview
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Companies", len(processed_df))
        with col2:
            st.metric("Filtered Results", len(filtered_df))
        with col3:
            avg_pe = filtered_df['P/E Ratio'].mean() if not filtered_df.empty else 0
            st.metric("Avg P/E (Filtered)", f"{avg_pe:.2f}")
        with col4:
            avg_roe = filtered_df['ROE %'].mean() if not filtered_df.empty else 0
            st.metric("Avg ROE % (Filtered)", f"{avg_roe:.1f}%")
            
        st.divider()
        
        # Tabs for visualization
        tab1, tab2, tab3 = st.tabs(["📊 Results Table", "📈 P/E vs ROE Analysis", "💰 Dividend Analysis"])
        
        with tab1:
            st.subheader("Screened Companies")
            # Formatting for display
            display_df = filtered_df.copy()
            if 'Market Cap' in display_df.columns:
                display_df['Market Cap'] = display_df['Market Cap'].apply(format_currency)
            
            st.dataframe(display_df, use_container_width=True)
            
            # Download Button
            csv = convert_df_to_csv(filtered_df)
            st.download_button(
                label="📥 Export Screened Results",
                data=csv,
                file_name="screened_companies.csv",
                mime="text/csv",
            )
            
        with tab2:
            st.subheader("P/E Ratio vs Return on Equity")
            if not filtered_df.empty:
                fig = px.scatter(
                    filtered_df, 
                    x="P/E Ratio", 
                    y="ROE %", 
                    size="Market Cap" if "Market Cap" in filtered_df.columns else None,
                    hover_name="Company" if "Company" in filtered_df.columns else None,
                    template="plotly_dark",
                    color_discrete_sequence=['#00d2ff']
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data matches current filters.")
                
        with tab3:
            st.subheader("Dividend Yield Distribution")
            if not filtered_df.empty:
                fig = px.histogram(
                    filtered_df, 
                    x="Dividend Yield %", 
                    nbins=20,
                    template="plotly_dark",
                    color_discrete_sequence=['#3a7bd5']
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data matches current filters.")

    except Exception as e:
        st.error(f"Error processing file: {e}")
        st.exception(e)
else:
    # Landing Page State
    st.info("👋 Welcome! Please upload a financial dataset (CSV or Excel) in the sidebar to begin screening.")
    
    with st.expander("ℹ️ Data Format Guidelines"):
        st.markdown("""
        To use this tool effectively, your file should include columns like:
        - **Company** (Ticker or Name)
        - **Market Cap** (Current market value)
        - **Net Income** (Earnings)
        - **Total Shareholders Equity** (Book value)
        - **Total Liabilities** (Debt)
        - **Dividends Paid**
        """)
        
    # Show a placeholder or sample preview if possible
    st.image("https://images.unsplash.com/photo-1611974717482-58a2527de748?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80", caption="Make informed decisions with data-driven screening.")
