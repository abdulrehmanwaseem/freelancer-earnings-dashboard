"""
Freelancer Earnings Dashboard
A production-grade Streamlit application for analyzing freelancer earnings data.
"""

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
from typing import Optional, Tuple


# Configure page
st.set_page_config(
    page_title="Freelancer Earnings Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Set style for better plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)


@st.cache_data
def load_data(file_path: str) -> Optional[pd.DataFrame]:
    """
    Load and cache the freelancer earnings data.

    Args:
        file_path: Path to the CSV file

    Returns:
        DataFrame if successful, None if failed
    """
    try:
        if not os.path.exists(file_path):
            st.error(f"Data file not found: {file_path}")
            return None

        df = pd.read_csv(file_path)

        # Basic data validation
        required_columns = ['Job_Category', 'Earnings_USD', 'Experience_Level',
                          'Platform', 'Client_Region']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            st.error(f"Missing required columns: {missing_columns}")
            return None

        # Data cleaning
        df = df.dropna(subset=['Earnings_USD'])  # Remove rows with missing earnings
        df['Earnings_USD'] = pd.to_numeric(df['Earnings_USD'], errors='coerce')

        return df

    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None


def create_sidebar_filters(df: pd.DataFrame) -> Tuple[list, list, list, list]:
    """
    Create sidebar filters for the dashboard.

    Returns:
        Tuple of selected filters: (categories, experience_levels, platforms, regions)
    """
    st.sidebar.header("🔍 Filters")

    # Job Category filter
    categories = sorted(df['Job_Category'].unique())
    selected_categories = st.sidebar.multiselect(
        "Job Categories",
        categories,
        default=categories,
        help="Select job categories to include in analysis"
    )

    # Experience Level filter
    experience_levels = sorted(df['Experience_Level'].unique())
    selected_experience = st.sidebar.multiselect(
        "Experience Levels",
        experience_levels,
        default=experience_levels,
        help="Select experience levels to include"
    )

    # Platform filter
    platforms = sorted(df['Platform'].unique())
    selected_platforms = st.sidebar.multiselect(
        "Platforms",
        platforms,
        default=platforms,
        help="Select platforms to include"
    )

    # Client Region filter
    regions = sorted(df['Client_Region'].unique())
    selected_regions = st.sidebar.multiselect(
        "Client Regions",
        regions,
        default=regions,
        help="Select client regions to include"
    )

    return selected_categories, selected_experience, selected_platforms, selected_regions


def filter_data(df: pd.DataFrame, categories: list, experience: list,
                platforms: list, regions: list) -> pd.DataFrame:
    """
    Apply filters to the dataframe.

    Returns:
        Filtered DataFrame
    """
    filtered_df = df[
        (df['Job_Category'].isin(categories)) &
        (df['Experience_Level'].isin(experience)) &
        (df['Platform'].isin(platforms)) &
        (df['Client_Region'].isin(regions))
    ]
    return filtered_df


def display_summary_stats(df: pd.DataFrame):
    """Display summary statistics in a nice format."""
    st.subheader("📊 Summary Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Records", len(df))
    with col2:
        st.metric("Average Earnings", f"${df['Earnings_USD'].mean():.2f}")
    with col3:
        st.metric("Median Earnings", f"${df['Earnings_USD'].median():.2f}")
    with col4:
        st.metric("Max Earnings", f"${df['Earnings_USD'].max():.2f}")

    # Detailed statistics
    with st.expander("View Detailed Statistics"):
        st.dataframe(df.describe())


def create_plot(plot_type: str, x: str, y: str, data: pd.DataFrame,
                title: str, rotation: int = 0):
    """
    Create and display a plot using seaborn.

    Args:
        plot_type: Type of plot ('box', 'bar', 'count')
        x: X-axis column
        y: Y-axis column (optional for count plots)
        data: DataFrame
        title: Plot title
        rotation: X-tick rotation angle
    """
    fig, ax = plt.subplots(figsize=(12, 8))

    if plot_type == 'box':
        sns.boxplot(x=x, y=y, data=data, ax=ax, hue=x, palette="Set3", legend=False)
    elif plot_type == 'bar':
        sns.barplot(x=x, y=y, data=data, ax=ax, hue=x, palette="Set3", legend=False)
    elif plot_type == 'count':
        sns.countplot(x=x, data=data, ax=ax, hue=x, palette="Set3", legend=False)

    ax.set_title(title, fontsize=16, fontweight='bold')
    ax.set_xlabel(x.replace('_', ' ').title(), fontsize=12)
    ax.set_ylabel(y.replace('_', ' ').title() if y else 'Count', fontsize=12)

    if rotation:
        plt.xticks(rotation=rotation)

    plt.tight_layout()
    st.pyplot(fig)


def main():
    """Main application function."""
    # Title and description
    st.title("💼 Freelancer Earnings Dashboard")
    st.markdown("""
    Analyze freelancer earnings data across different categories, platforms, and regions.
    Use the filters in the sidebar to customize your view.
    """)

    # Load data
    data_file = "freelancer_earnings_bd.csv"
    df = load_data(data_file)

    if df is None or df.empty:
        st.error("No data available. Please check the data file.")
        return

    # Create filters
    selected_categories, selected_experience, selected_platforms, selected_regions = create_sidebar_filters(df)

    # Apply filters
    filtered_df = filter_data(df, selected_categories, selected_experience,
                            selected_platforms, selected_regions)

    if filtered_df.empty:
        st.warning("No data matches the selected filters. Please adjust your filters.")
        return

    # Display data info
    st.info(f"Showing {len(filtered_df)} records out of {len(df)} total records.")

    # Summary statistics
    display_summary_stats(filtered_df)

    # Data preview
    st.subheader("📋 Data Preview")
    with st.expander("View Raw Data"):
        st.dataframe(filtered_df.head(100))

    # Visualizations
    st.subheader("📈 Visualizations")

    # Create tabs for different analyses
    tab1, tab2, tab3, tab4 = st.tabs([
        "Earnings by Category",
        "Earnings by Experience",
        "Earnings by Platform",
        "Regional Analysis"
    ])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            create_plot('box', 'Job_Category', 'Earnings_USD', filtered_df,
                       'Earnings Distribution by Job Category', rotation=45)
        with col2:
            create_plot('count', 'Job_Category', None, filtered_df,
                       'Job Category Distribution')

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            create_plot('box', 'Experience_Level', 'Earnings_USD', filtered_df,
                       'Earnings Distribution by Experience Level')
        with col2:
            create_plot('count', 'Experience_Level', None, filtered_df,
                       'Experience Level Distribution')

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            create_plot('box', 'Platform', 'Earnings_USD', filtered_df,
                       'Earnings Distribution by Platform')
        with col2:
            create_plot('count', 'Platform', None, filtered_df,
                       'Platform Distribution')

    with tab4:
        col1, col2 = st.columns(2)
        with col1:
            create_plot('bar', 'Client_Region', 'Earnings_USD', filtered_df,
                       'Average Earnings by Client Region', rotation=45)
        with col2:
            create_plot('count', 'Client_Region', None, filtered_df,
                       'Client Region Distribution')

    # Footer
    st.markdown("---")
    st.markdown("Built with ❤️ using Streamlit")


if __name__ == "__main__":
    main()