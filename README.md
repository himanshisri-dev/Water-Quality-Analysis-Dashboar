# Water Quality Analysis Dashboard

A comprehensive web-based dashboard for analyzing and visualizing water quality data, developed using Python Flask framework.

## Project Overview

This project provides a user-friendly interface to analyze water quality parameters and determine water potability. It includes interactive visualizations, statistical analysis, and the ability to upload custom datasets.

## Features

- **Interactive Dashboard**: Real-time visualization of water quality parameters
- **Data Upload**: Support for CSV and Excel file uploads
- **Statistical Analysis**: Comprehensive statistics including averages, distributions, and correlations
- **Visual Analytics**: Multiple chart types including pie charts, histograms, box plots, and heatmaps
- **Responsive Design**: Mobile-friendly interface with modern UI/UX
- **Data Processing**: Automatic data cleaning and preprocessing

## Technology Stack

- **Backend**: Python 3.x, Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Plotly.js
- **Database**: SQLite (optional)

## Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone/Download the Project

Create a new directory for your project and save the following files:

```
water-quality-dashboard/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── uploads/
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv water_quality_env

# Activate virtual environment
# On Windows:
water_quality_env\Scripts\activate

# On macOS/Linux:
source water_quality_env/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create Required Directories

```bash
mkdir templates uploads
```

### Step 5: Run the Application

```bash
python app.py
```

The application will start running on `http://localhost:5000`

## File Structure

```
water-quality-dashboard/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── templates/
│   └── index.html         # Main dashboard template
├── uploads/               # Directory for uploaded files
└── static/               # Static files (created automatically)
```

## Usage

### 1. Default Dataset
- The application loads with a sample dataset containing 1000 water quality records
- Parameters include pH, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic Carbon, Trihalomethanes, and Turbidity

### 2. Upload Custom Dataset
- Click on the upload section in the dashboard
- Select a CSV or Excel file containing water quality data
- The file should include columns for various water parameters
- The system will automatically process and analyze the uploaded data

### 3. Dashboard Features

#### Statistics Overview
- Total number of samples analyzed
- Count of potable vs non-potable water samples
- Overall potability percentage
- Average values for all parameters

#### Visualizations
- **Pie Chart**: Distribution of potable vs non-potable water
- **Correlation Heatmap**: Relationships between different parameters
- **Histograms**: Distribution of each parameter
- **Box Plots**: Comparison of parameters between potable and non-potable water

#### Sample Data Table
- View the first 10 records of the dataset
- Color-coded potability indicators

## Data Format

Your CSV/Excel file should contain the following columns (case-sensitive):

- `pH`: pH level of water
- `Hardness`: Water hardness
- `Solids`: Total dissolved solids
- `Chloramines`: Chloramines concentration
- `Sulfate`: Sulfate concentration
- `Conductivity`: Electrical conductivity
- `Organic_carbon`: Organic carbon content
- `Trihalomethanes`: Trihalomethanes concentration
- `Turbidity`: Water turbidity
- `Potability`: Target variable (1 for potable,