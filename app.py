import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import gradio as gr

# Load dataset
data = pd.read_csv("traffic_data.csv")

# Peak hour detection
def peak_hour_detection():
    peak_row = data.loc[data['traffic_volume'].idxmax()]
    return (
        f"Peak Traffic Hour: {int(peak_row['hour'])}:00\n"
        f"Traffic Volume: {int(peak_row['traffic_volume'])}"
    )

# Line plot
def line_plot():
    plt.figure(figsize=(8, 4))
    hourly_avg = data.groupby('hour')['traffic_volume'].mean()
    plt.plot(hourly_avg.index, hourly_avg.values, marker='o')
    plt.xlabel("Hour of Day")
    plt.ylabel("Average Traffic Volume")
    plt.title("Traffic Volume Trend by Hour")
    plt.grid(True)
    return plt

# Heatmap
def heatmap_plot():
    plt.figure(figsize=(9, 4))
    pivot_table = data.pivot_table(
        values='traffic_volume',
        index='date',
        columns='hour',
        aggfunc='mean'
    )
    sns.heatmap(pivot_table, cmap="YlOrRd", annot=True)
    plt.title("Traffic Volume Heatmap")
    return plt

# Gradio UI
with gr.Blocks() as app:
    gr.Markdown("## 🚦 City Traffic Volume Analysis")
    gr.Markdown("Minor-1 EDA Project | Peak Hour Detection")

    peak_btn = gr.Button("Detect Peak Hour")
    line_btn = gr.Button("Show Line Plot")
    heatmap_btn = gr.Button("Show Heatmap")

    output_text = gr.Textbox(label="Result")
    output_plot = gr.Plot()

    peak_btn.click(peak_hour_detection, outputs=output_text)
    line_btn.click(line_plot, outputs=output_plot)
    heatmap_btn.click(heatmap_plot, outputs=output_plot)

app.launch()
