# Freelancer Earnings Dashboard

A production-grade Streamlit application for analyzing freelancer earnings data across different categories, platforms, and regions.

## Features

- 📊 Interactive dashboard with real-time filtering
- 🔍 Multi-select filters for job categories, experience levels, platforms, and regions
- 📈 Comprehensive visualizations including box plots, bar charts, and count plots
- 📋 Data preview with expandable raw data view
- 📱 Responsive design with sidebar navigation
- ⚡ Cached data loading for optimal performance
- 🛡️ Error handling and data validation

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place your data file `freelancer_earnings_bd.csv` in the project root
2. Run the application:
   ```bash
   streamlit run index.py
   ```
3. Open your browser to `http://localhost:8503`

## Data Requirements

The application expects a CSV file with the following columns:

- `Job_Category`: Category of freelance work
- `Earnings_USD`: Earnings in USD
- `Experience_Level`: Freelancer's experience level
- `Platform`: Platform where work was found
- `Client_Region`: Geographic region of the client

## Dependencies

- streamlit
- pandas
- seaborn
- matplotlib

## Development

This application follows industry best practices:

- Modular code structure with functions
- Type hints for better code maintainability
- Comprehensive error handling
- Caching for performance optimization
- Responsive UI design

## License

MIT License
