import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Medicaid Data Quality Atlas",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-container {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    h1 {
        color: #003366;
        padding-bottom: 20px;
    }
    h2 {
        color: #0066cc;
        padding-top: 20px;
    }
    h3 {
        color: #004080;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #f0f2f6;
        border-radius: 5px 5px 0 0;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0066cc;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Generate sample data for demonstration
@st.cache_data
def generate_sample_data():
    states = ['California', 'Texas', 'Florida', 'New York', 'Pennsylvania', 
              'Illinois', 'Ohio', 'Georgia', 'North Carolina', 'Michigan',
              'New Jersey', 'Virginia', 'Washington', 'Arizona', 'Massachusetts']
    
    data = []
    for state in states:
        for quarter in ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024']:
            data.append({
                'State': state,
                'Quarter': quarter,
                'Completeness_Score': np.random.uniform(75, 98),
                'Accuracy_Score': np.random.uniform(70, 95),
                'Timeliness_Score': np.random.uniform(80, 99),
                'Consistency_Score': np.random.uniform(75, 97),
                'Overall_DQ_Score': np.random.uniform(75, 96),
                'Enrollees': np.random.randint(100000, 5000000),
                'Claims_Submitted': np.random.randint(500000, 10000000),
                'Data_Issues_Identified': np.random.randint(50, 500)
            })
    
    return pd.DataFrame(data)

def create_gauge_chart(value, title):
    """Create a gauge chart for metrics"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title, 'font': {'size': 18}},
        delta = {'reference': 85, 'increasing': {'color': "green"}},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "darkblue"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 60], 'color': '#ffcccc'},
                {'range': [60, 80], 'color': '#ffffcc'},
                {'range': [80, 100], 'color': '#ccffcc'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(
        height=250,
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor='white',
        font={'color': "darkblue", 'family': "Arial"}
    )
    
    return fig

def main():
    # Header
    st.title("🏥 Medicaid Data Quality Atlas")
    st.markdown("### Welcome to the Medicaid DQ Atlas - Your comprehensive resource for Medicaid data quality insights")
    
    # Load data
    df = generate_sample_data()
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    st.sidebar.markdown("---")
    
    selected_states = st.sidebar.multiselect(
        "Select State(s)",
        options=sorted(df['State'].unique()),
        default=['California', 'Texas', 'New York']
    )
    
    selected_quarter = st.sidebar.selectbox(
        "Select Quarter",
        options=df['Quarter'].unique(),
        index=len(df['Quarter'].unique())-1
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info(
        "The Medicaid Data Quality Atlas provides comprehensive insights into "
        "the quality of Medicaid data across states, helping stakeholders identify "
        "areas for improvement and track progress over time."
    )
    
    # Filter data
    if selected_states:
        filtered_df = df[(df['State'].isin(selected_states)) & (df['Quarter'] == selected_quarter)]
    else:
        filtered_df = df[df['Quarter'] == selected_quarter]
    
    # Main content tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Overview", 
        "🗺️ State Comparison", 
        "📈 Trends", 
        "📋 Detailed Metrics",
        "ℹ️ About DQ Atlas"
    ])
    
    with tab1:
        st.header("Data Quality Overview")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            avg_overall = filtered_df['Overall_DQ_Score'].mean()
            st.metric(
                label="Overall DQ Score",
                value=f"{avg_overall:.1f}%",
                delta=f"{avg_overall - 85:.1f}% vs target"
            )
        
        with col2:
            total_enrollees = filtered_df['Enrollees'].sum()
            st.metric(
                label="Total Enrollees",
                value=f"{total_enrollees/1000000:.1f}M"
            )
        
        with col3:
            total_claims = filtered_df['Claims_Submitted'].sum()
            st.metric(
                label="Claims Submitted",
                value=f"{total_claims/1000000:.1f}M"
            )
        
        with col4:
            total_issues = filtered_df['Data_Issues_Identified'].sum()
            st.metric(
                label="Data Issues Identified",
                value=f"{total_issues:,}"
            )
        
        st.markdown("---")
        
        # Data quality dimensions
        st.subheader("Data Quality Dimensions")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            fig1 = create_gauge_chart(
                filtered_df['Completeness_Score'].mean(),
                "Completeness"
            )
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            fig2 = create_gauge_chart(
                filtered_df['Accuracy_Score'].mean(),
                "Accuracy"
            )
            st.plotly_chart(fig2, use_container_width=True)
        
        with col3:
            fig3 = create_gauge_chart(
                filtered_df['Timeliness_Score'].mean(),
                "Timeliness"
            )
            st.plotly_chart(fig3, use_container_width=True)
        
        with col4:
            fig4 = create_gauge_chart(
                filtered_df['Consistency_Score'].mean(),
                "Consistency"
            )
            st.plotly_chart(fig4, use_container_width=True)
        
        st.markdown("---")
        
        # State performance table
        st.subheader("State Performance Summary")
        
        summary_df = filtered_df[[
            'State', 'Overall_DQ_Score', 'Completeness_Score', 
            'Accuracy_Score', 'Timeliness_Score', 'Consistency_Score'
        ]].round(2)
        
        st.dataframe(
            summary_df.style.background_gradient(cmap='RdYlGn', subset=[
                'Overall_DQ_Score', 'Completeness_Score', 'Accuracy_Score',
                'Timeliness_Score', 'Consistency_Score'
            ]),
            use_container_width=True,
            height=400
        )
    
    with tab2:
        st.header("State-by-State Comparison")
        
        # Map visualization
        st.subheader("Data Quality Scores by State")
        
        fig_map = px.scatter_geo(
            filtered_df,
            locations='State',
            locationmode='USA-states',
            size='Overall_DQ_Score',
            color='Overall_DQ_Score',
            hover_name='State',
            hover_data={
                'Overall_DQ_Score': ':.2f',
                'Completeness_Score': ':.2f',
                'Accuracy_Score': ':.2f'
            },
            color_continuous_scale='RdYlGn',
            scope='usa',
            title=f'Overall Data Quality Scores - {selected_quarter}'
        )
        
        fig_map.update_layout(
            height=500,
            geo=dict(
                scope='usa',
                projection_type='albers usa',
                showlakes=True,
                lakecolor='rgb(255, 255, 255)'
            )
        )
        
        st.plotly_chart(fig_map, use_container_width=True)
        
        # Bar chart comparison
        st.subheader("Metric Comparison Across States")
        
        metric_to_compare = st.selectbox(
            "Select Metric",
            options=[
                'Overall_DQ_Score', 'Completeness_Score', 'Accuracy_Score',
                'Timeliness_Score', 'Consistency_Score'
            ],
            format_func=lambda x: x.replace('_', ' ')
        )
        
        fig_bar = px.bar(
            filtered_df.sort_values(metric_to_compare, ascending=False),
            x='State',
            y=metric_to_compare,
            color=metric_to_compare,
            color_continuous_scale='RdYlGn',
            title=f'{metric_to_compare.replace("_", " ")} by State'
        )
        
        fig_bar.update_layout(
            height=500,
            xaxis_title="State",
            yaxis_title="Score",
            showlegend=False
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with tab3:
        st.header("Data Quality Trends")
        
        # Trend analysis
        if selected_states:
            trend_df = df[df['State'].isin(selected_states)]
        else:
            trend_df = df.groupby('Quarter').agg({
                'Overall_DQ_Score': 'mean',
                'Completeness_Score': 'mean',
                'Accuracy_Score': 'mean',
                'Timeliness_Score': 'mean',
                'Consistency_Score': 'mean'
            }).reset_index()
            trend_df['State'] = 'National Average'
        
        st.subheader("Overall Data Quality Score Over Time")
        
        fig_trend = px.line(
            trend_df,
            x='Quarter',
            y='Overall_DQ_Score',
            color='State',
            markers=True,
            title='Overall DQ Score Trend'
        )
        
        fig_trend.update_layout(
            height=400,
            xaxis_title="Quarter",
            yaxis_title="Overall DQ Score",
            hovermode='x unified'
        )
        
        st.plotly_chart(fig_trend, use_container_width=True)
        
        # Multi-metric trends
        st.subheader("All Metrics Comparison")
        
        col1, col2 = st.columns(2)
        
        with col1:
            metrics_to_plot = ['Completeness_Score', 'Accuracy_Score']
            fig_multi1 = go.Figure()
            
            for metric in metrics_to_plot:
                avg_by_quarter = df.groupby('Quarter')[metric].mean()
                fig_multi1.add_trace(go.Scatter(
                    x=avg_by_quarter.index,
                    y=avg_by_quarter.values,
                    name=metric.replace('_', ' '),
                    mode='lines+markers'
                ))
            
            fig_multi1.update_layout(
                title="Completeness & Accuracy Trends",
                height=400,
                xaxis_title="Quarter",
                yaxis_title="Score",
                hovermode='x unified'
            )
            
            st.plotly_chart(fig_multi1, use_container_width=True)
        
        with col2:
            metrics_to_plot = ['Timeliness_Score', 'Consistency_Score']
            fig_multi2 = go.Figure()
            
            for metric in metrics_to_plot:
                avg_by_quarter = df.groupby('Quarter')[metric].mean()
                fig_multi2.add_trace(go.Scatter(
                    x=avg_by_quarter.index,
                    y=avg_by_quarter.values,
                    name=metric.replace('_', ' '),
                    mode='lines+markers'
                ))
            
            fig_multi2.update_layout(
                title="Timeliness & Consistency Trends",
                height=400,
                xaxis_title="Quarter",
                yaxis_title="Score",
                hovermode='x unified'
            )
            
            st.plotly_chart(fig_multi2, use_container_width=True)
    
    with tab4:
        st.header("Detailed Metrics & Data")
        
        st.subheader("Filter and Export Data")
        
        # Advanced filters
        col1, col2 = st.columns(2)
        
        with col1:
            min_score = st.slider(
                "Minimum Overall DQ Score",
                min_value=0.0,
                max_value=100.0,
                value=70.0,
                step=5.0
            )
        
        with col2:
            sort_by = st.selectbox(
                "Sort By",
                options=[
                    'Overall_DQ_Score', 'Completeness_Score', 'Accuracy_Score',
                    'Timeliness_Score', 'Consistency_Score', 'Data_Issues_Identified'
                ],
                format_func=lambda x: x.replace('_', ' ')
            )
        
        # Apply filters
        detailed_df = df[df['Overall_DQ_Score'] >= min_score].sort_values(
            sort_by, 
            ascending=False
        )
        
        # Display detailed table
        st.dataframe(
            detailed_df.style.background_gradient(
                cmap='RdYlGn',
                subset=[
                    'Overall_DQ_Score', 'Completeness_Score', 'Accuracy_Score',
                    'Timeliness_Score', 'Consistency_Score'
                ]
            ),
            use_container_width=True,
            height=500
        )
        
        # Download option
        csv = detailed_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Data as CSV",
            data=csv,
            file_name=f'medicaid_dq_data_{selected_quarter}.csv',
            mime='text/csv',
        )
        
        # Statistics
        st.subheader("Statistical Summary")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Score Statistics**")
            st.dataframe(
                detailed_df[[
                    'Overall_DQ_Score', 'Completeness_Score', 
                    'Accuracy_Score', 'Timeliness_Score', 'Consistency_Score'
                ]].describe().round(2),
                use_container_width=True
            )
        
        with col2:
            st.write("**Volume Statistics**")
            st.dataframe(
                detailed_df[[
                    'Enrollees', 'Claims_Submitted', 'Data_Issues_Identified'
                ]].describe().round(0),
                use_container_width=True
            )
    
    with tab5:
        st.header("About the Medicaid Data Quality Atlas")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            ### Purpose
            
            The Medicaid Data Quality (DQ) Atlas is a comprehensive platform designed to:
            
            - **Monitor** data quality across state Medicaid programs
            - **Identify** trends and patterns in data quality metrics
            - **Compare** performance across states and time periods
            - **Support** data-driven decision making
            - **Promote** continuous improvement in data quality
            
            ### Data Quality Dimensions
            
            The DQ Atlas measures four key dimensions:
            
            #### 1. 📝 Completeness
            Measures the extent to which required data elements are present and populated.
            
            #### 2. 🎯 Accuracy
            Assesses the correctness and precision of data values.
            
            #### 3. ⏱️ Timeliness
            Evaluates whether data is available when needed and updated appropriately.
            
            #### 4. 🔄 Consistency
            Checks for uniformity and coherence across related data elements.
            
            ### How to Use This Tool
            
            1. **Select States**: Use the sidebar to filter by specific states
            2. **Choose Time Period**: Select a quarter to analyze
            3. **Explore Tabs**: Navigate through different views for comprehensive insights
            4. **Export Data**: Download filtered data for further analysis
            
            ### Scoring System
            
            - **90-100**: Excellent data quality
            - **80-89**: Good data quality
            - **60-79**: Needs improvement
            - **Below 60**: Requires immediate attention
            """)
        
        with col2:
            st.markdown("### Quick Stats")
            
            st.info(f"""
            **Total States Tracked**  
            {len(df['State'].unique())}
            
            **Reporting Periods**  
            {len(df['Quarter'].unique())}
            
            **Total Data Points**  
            {len(df):,}
            """)
            
            st.success("""
            **National Average DQ Score**  
            {:.1f}%
            """.format(df['Overall_DQ_Score'].mean()))
            
            st.markdown("### Resources")
            st.markdown("""
            - [Medicaid.gov](https://www.medicaid.gov/)
            - Data Quality Guidelines
            - Technical Documentation
            - Training Materials
            - Contact Support
            """)
            
            st.markdown("### Last Updated")
            st.write(datetime.now().strftime("%B %d, %Y"))
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; padding: 20px;'>
            <p><strong>Medicaid Data Quality Atlas</strong> | A tool for monitoring and improving Medicaid data quality</p>
            <p>For questions or support, please contact your state Medicaid office</p>
            <p style='font-size: 0.8em;'>© 2024 - Reference: <a href='https://www.medicaid.gov/dq-atlas/welcome' target='_blank'>medicaid.gov/dq-atlas</a></p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()

