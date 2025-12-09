from flask import Flask, render_template, request
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go

app = Flask(__name__)
model = joblib.load("water_potability_model.pkl")
sample_df = pd.read_csv("sample_water_data.csv").dropna()
sample_df.columns = [col.lower() for col in sample_df.columns]

FEATURES = ['ph', 'hardness', 'solids', 'chloramines', 'sulfate',
            'conductivity', 'organic_carbon', 'trihalomethanes', 'turbidity']

# Default values likely to yield a "Potable" result
DEFAULT_INPUT = {
    'ph': 9.09,
    'hardness': 181.10,
    'solids': 17978.99,
    'chloramines': 6.55,
    'sulfate': 310.14,
    'conductivity': 398.41,
    'organic_carbon': 11.56,
    'trihalomethanes': 32.00,
    'turbidity': 4.56
}

def get_statistics(df):
    stats = {
        "total_samples": len(df),
        "potable_samples": int((df["potability"] == 1).sum()),
        "non_potable_samples": int((df["potability"] == 0).sum()),
    }
    stats["potable_percentage"] = round(100 * stats["potable_samples"] / stats["total_samples"], 2)
    for col in df.columns:
        if col != "potability":
            stats[f"{col}_mean"] = round(df[col].mean(), 2)
    return stats

def generate_plots(df):
    pie = px.pie(df, names="potability", title="Potability", color="potability",
                 color_discrete_map={0: "crimson", 1: "seagreen"}).to_json()

    corr = df.corr(numeric_only=True)
    heatmap = go.Figure(data=go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns,
        colorscale="RdBu", zmin=-1, zmax=1
    )).to_json()

    histograms = go.Figure()
    for col in df.columns:
        if col != 'potability':
            histograms.add_trace(go.Histogram(x=df[col], name=col, opacity=0.6))
    histograms.update_layout(barmode='overlay', title='Parameter Distributions')
    histograms = histograms.to_json()

    boxplots = go.Figure()
    for col in df.columns:
        if col != 'potability':
            boxplots.add_trace(go.Box(y=df[col], name=col))
    boxplots.update_layout(title='Parameter Box Plots')
    boxplots = boxplots.to_json()

    return {
        "potability_pie": pie,
        "correlation_heatmap": heatmap,
        "parameter_histograms": histograms,
        "parameter_boxplots": boxplots
    }

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    user_input = DEFAULT_INPUT.copy()
    stats = get_statistics(sample_df)
    plots = generate_plots(sample_df)
    sample_data = sample_df.head(10).to_dict(orient='records')
    columns = sample_df.columns.tolist()

    if request.method == "POST":
        try:
            values = []
            for f in FEATURES:
                val = request.form.get(f)
                if val is None or val.strip() == "":
                    raise ValueError(f"Missing value for {f}")
                values.append(float(val))
                user_input[f] = val
            df_input = pd.DataFrame([values], columns=FEATURES)
            result = model.predict(df_input)[0]
            prediction = "Potable" if result == 1 else "Non-Potable"
        except Exception as e:
            prediction = f"Error: {str(e)}"
    print("predition: ",prediction)
    return render_template("index.html",
                           prediction=prediction,
                           user_input=user_input,
                           stats=stats,
                           plots=plots,
                           sample_data=sample_data,
                           columns=columns)

if __name__ == "__main__":
    app.run(debug=True)
