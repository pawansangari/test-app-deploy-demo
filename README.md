# Medicaid Data Quality Atlas - Streamlit App

A comprehensive Streamlit application for monitoring and analyzing Medicaid data quality across states, inspired by the [Medicaid DQ Atlas](https://www.medicaid.gov/dq-atlas/welcome).

## Features

### 📊 Overview Dashboard
- Real-time data quality metrics
- Key performance indicators (KPIs)
- Interactive gauge charts for four data quality dimensions:
  - **Completeness**: Extent of populated data elements
  - **Accuracy**: Correctness of data values
  - **Timeliness**: Data availability and currency
  - **Consistency**: Uniformity across data elements

### 🗺️ State Comparison
- Interactive geographic visualization
- Side-by-side state comparisons
- Bar charts for metric analysis
- Multi-state selection capability

### 📈 Trend Analysis
- Time-series visualizations
- Quarterly performance tracking
- Multi-metric comparison charts
- Historical data trends

### 📋 Detailed Metrics
- Advanced filtering options
- Sortable data tables
- Statistical summaries
- CSV export functionality

### ℹ️ About Section
- Comprehensive documentation
- Scoring methodology
- Usage guidelines
- Quick reference statistics

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or navigate to the project directory:**
```bash
cd test-app-deploy-demo
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Running the Application

### Local Development

Run the Streamlit app locally:

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

### Configuration

The app includes:
- Wide layout mode for better visualization
- Responsive design for various screen sizes
- Custom CSS styling for professional appearance
- Cached data generation for improved performance

## Usage Guide

### Navigation

1. **Sidebar Filters**
   - Select one or multiple states
   - Choose reporting quarter
   - Access additional information

2. **Main Tabs**
   - **Overview**: High-level metrics and summary
   - **State Comparison**: Geographic and comparative analysis
   - **Trends**: Historical performance tracking
   - **Detailed Metrics**: Comprehensive data tables
   - **About DQ Atlas**: Documentation and resources

### Data Export

- Navigate to the "Detailed Metrics" tab
- Apply desired filters
- Click "Download Data as CSV" button
- Data exports include all visible columns

## Data Quality Scoring

### Score Ranges

- **90-100**: Excellent data quality
- **80-89**: Good data quality
- **60-79**: Needs improvement
- **Below 60**: Requires immediate attention

### Dimensions Measured

1. **Completeness Score**: Required fields populated
2. **Accuracy Score**: Data correctness validation
3. **Timeliness Score**: Data currency assessment
4. **Consistency Score**: Cross-field validation

## Technology Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas
- **Visualization**: Plotly
- **Data Generation**: NumPy (for demo data)

## Sample Data

The application uses generated sample data for demonstration purposes. The data includes:

- 15 US states
- 4 quarters of data (2024)
- Multiple quality metrics per state/quarter
- Enrollee counts and claims volumes
- Data quality issue counts

## Customization

### Adding Real Data

Replace the `generate_sample_data()` function in `app.py` with your data source:

```python
@st.cache_data
def load_real_data():
    # Load from database, API, or file
    df = pd.read_csv('your_data.csv')
    return df
```

### Styling

Modify the CSS in the `st.markdown()` section at the top of `app.py` to customize:
- Colors
- Fonts
- Layout spacing
- Component styling

### Adding New Metrics

Extend the data structure and add new visualizations in the respective tab sections.

## Deployment

### Streamlit Cloud

1. Push code to GitHub repository
2. Connect repository to [Streamlit Cloud](https://streamlit.io/cloud)
3. Deploy with one click

### Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t medicaid-dq-atlas .
docker run -p 8501:8501 medicaid-dq-atlas
```

## Performance Optimization

- Data caching with `@st.cache_data`
- Efficient Plotly rendering
- Optimized dataframe operations
- Lazy loading of visualizations

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. **Module not found**
   ```bash
   pip install -r requirements.txt --upgrade
   ```

3. **Data not loading**
   - Clear cache: Press 'C' in the running app
   - Or add `st.cache_data.clear()` in code

## Contributing

To enhance this application:

1. Add real data connections
2. Implement user authentication
3. Add more visualization types
4. Include predictive analytics
5. Enhance mobile responsiveness

## Reference

This application is inspired by the official [Medicaid Data Quality Atlas](https://www.medicaid.gov/dq-atlas/welcome).

## License

This is a demonstration project. Please ensure compliance with relevant data privacy and security regulations when using with real Medicaid data.

## Support

For questions or issues:
- Review the documentation in the "About DQ Atlas" tab
- Check Streamlit documentation: https://docs.streamlit.io
- Consult Plotly documentation: https://plotly.com/python/

---

**Last Updated**: October 2024

