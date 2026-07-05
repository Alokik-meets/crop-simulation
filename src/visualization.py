"""
Visualization module – creates interactive graphs using Plotly.
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

def plot_comparison(results):
    names = [r[0] for r in results]
    yields = [r[1] for r in results]
    waters = [r[2] for r in results]
    efficiencies = [r[3] for r in results]
    
    fig = make_subplots(rows=1, cols=3, subplot_titles=("Yield (kg/ha)", "Water (mm)", "Efficiency (kg/mm)"))
    
    fig.add_trace(go.Bar(x=names, y=yields, marker_color=['#f59e0b', '#3b82f6', '#22c55e']), row=1, col=1)
    fig.add_trace(go.Bar(x=names, y=waters, marker_color=['#f59e0b', '#3b82f6', '#22c55e']), row=1, col=2)
    fig.add_trace(go.Bar(x=names, y=efficiencies, marker_color=['#f59e0b', '#3b82f6', '#22c55e']), row=1, col=3)
    
    fig.update_layout(height=500, showlegend=False)
    return fig

def plot_growth(history, strategy_name):
    days = list(range(1, len(history) + 1))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=days, y=history, mode='lines', line=dict(color='#22c55e', width=3)))
    fig.update_layout(title=f'Growth - {strategy_name}', xaxis_title='Day', yaxis_title='Biomass (g/m²)')
    return fig

def plot_efficiency_scatter(results):
    names = [r[0] for r in results]
    yields = [r[1] for r in results]
    waters = [r[2] for r in results]
    
    fig = go.Figure()
    colors = ['#f59e0b', '#3b82f6', '#22c55e']
    for i, name in enumerate(names):
        fig.add_trace(go.Scatter(x=[waters[i]], y=[yields[i]], mode='markers', name=name, marker=dict(size=30, color=colors[i])))
    
    fig.update_layout(title='Yield vs Water', xaxis_title='Water (mm)', yaxis_title='Yield (kg/ha)')
    return fig

def save_figures(results, history_dict):
    os.makedirs('figures', exist_ok=True)
    
    fig1 = plot_comparison(results)
    fig1.write_html('figures/comparison.html')
    
    for name, history in history_dict.items():
        fig2 = plot_growth(history, name)
        safe_name = name.lower().replace(" ", "_")
        fig2.write_html(f'figures/growth_{safe_name}.html')
    
    fig3 = plot_efficiency_scatter(results)
    fig3.write_html('figures/efficiency_scatter.html')
    
    print("✅ All figures saved to 'figures/' folder")
    
    