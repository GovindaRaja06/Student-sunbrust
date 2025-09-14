import pandas as pd
import plotly.express as px

# Load the dataset
df = pd.read_csv("data.csv")

# Build Sunburst Chart (Year → Department → Grade)
fig = px.sunburst(
    df,
    path=['Name','Year', 'Department', 'Grade'],
    # path=['Year', 'Department', 'Grade'],  # hierarchy order
    title="Students Performance Sunburst: Year → Dept → Grade"
)

# Show chart in browser
fig.show()

# Save as HTML (so you can open without Python later)
fig.write_html("student_sunburst.html")
