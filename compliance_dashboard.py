import dash
from dash import dcc, html, dash_table
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

# Load data
df = pd.read_csv('compliance_data.csv')
df['Due_Date'] = pd.to_datetime(df['Due_Date'])
df['Last_Audit_Date'] = pd.to_datetime(df['Last_Audit_Date'])

# Calculate days overdue
df['Days_Overdue'] = (datetime.now() - df['Due_Date']).dt.days
df['Is_Overdue'] = df['Days_Overdue'] > 0

# Initialize Dash app
app = dash.Dash(__name__)
app.title = "Security Compliance Dashboard"

# Color scheme
COLORS = {
    'Compliant': '#28a745',
    'Partially Compliant': '#ffc107',
    'Non-Compliant': '#dc3545',
    'High': '#dc3545',
    'Medium': '#ffc107',
    'Low': '#28a745'
}

# Calculate KPIs
total_controls = len(df)
compliant = len(df[df['Status'] == 'Compliant'])
partial = len(df[df['Status'] == 'Partially Compliant'])
non_compliant = len(df[df['Status'] == 'Non-Compliant'])
compliance_rate = (compliant / total_controls) * 100
overdue_count = len(df[(df['Status'] != 'Compliant') & (df['Is_Overdue'] == True)])

# Audit Readiness Score (weighted)
audit_score = (
    (compliant * 100) + 
    (partial * 50) + 
    (non_compliant * 0)
) / (total_controls * 100) * 100

# Layout
app.layout = html.Div([
    # Header
    html.Div([
        html.H1("🔒 Security Compliance Dashboard", 
                style={'textAlign': 'center', 'color': '#2c3e50', 'marginBottom': '10px'}),
        html.P("A1 Competence Delivery Center - Cyber Trust Team", 
               style={'textAlign': 'center', 'color': '#7f8c8d', 'fontSize': '14px'})
    ], style={'backgroundColor': '#ecf0f1', 'padding': '20px', 'marginBottom': '20px'}),
    
    # KPI Cards
    html.Div([
        # Total Controls
        html.Div([
            html.H3(total_controls, style={'color': '#2c3e50', 'margin': '0'}),
            html.P('Total Controls', style={'color': '#7f8c8d', 'margin': '5px 0 0 0'})
        ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '8px', 
                  'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '0 10px'}),
        
        # Compliance Rate
        html.Div([
            html.H3(f"{compliance_rate:.1f}%", style={'color': '#28a745', 'margin': '0'}),
            html.P('Compliance Rate', style={'color': '#7f8c8d', 'margin': '5px 0 0 0'})
        ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '8px', 
                  'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '0 10px'}),
        
        # Audit Score
        html.Div([
            html.H3(f"{audit_score:.0f}/100", style={'color': '#3498db', 'margin': '0'}),
            html.P('Audit Readiness', style={'color': '#7f8c8d', 'margin': '5px 0 0 0'})
        ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '8px', 
                  'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '0 10px'}),
        
        # Overdue Items
        html.Div([
            html.H3(overdue_count, style={'color': '#dc3545', 'margin': '0'}),
            html.P('Overdue Items', style={'color': '#7f8c8d', 'margin': '5px 0 0 0'})
        ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '8px', 
                  'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '0 10px'}),
    ], style={'display': 'flex', 'marginBottom': '30px'}),
    
    # Row 1: Pie Chart + Gauge
    html.Div([
        # Compliance Status Pie Chart
        html.Div([
            dcc.Graph(
                id='status-pie',
                figure=px.pie(
                    df, 
                    names='Status', 
                    title='Compliance Status Distribution',
                    color='Status',
                    color_discrete_map=COLORS,
                    hole=0.4
                ).update_layout(
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    font={'size': 12}
                )
            )
        ], style={'flex': '1', 'backgroundColor': 'white', 'padding': '15px', 
                  'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'margin': '0 10px'}),
        
        # Audit Readiness Gauge
        html.Div([
            dcc.Graph(
                id='readiness-gauge',
                figure=go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=audit_score,
                    title={'text': "Overall Audit Readiness Score"},
                    gauge={
                        'axis': {'range': [None, 100]},
                        'bar': {'color': "#3498db"},
                        'steps': [
                            {'range': [0, 50], 'color': "#ffebee"},
                            {'range': [50, 75], 'color': "#fff9c4"},
                            {'range': [75, 100], 'color': "#e8f5e9"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': 80
                        }
                    }
                )).update_layout(
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    height=300
                )
            )
        ], style={'flex': '1', 'backgroundColor': 'white', 'padding': '15px', 
                  'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'margin': '0 10px'}),
    ], style={'display': 'flex', 'marginBottom': '30px'}),
    
    # Row 2: Framework Breakdown
    html.Div([
        dcc.Graph(
            id='framework-bar',
            figure=px.bar(
                df.groupby(['Framework', 'Status']).size().reset_index(name='Count'),
                x='Framework',
                y='Count',
                color='Status',
                title='Compliance Status by Framework (ISO 27001, NIS2, GDPR)',
                barmode='group',
                color_discrete_map=COLORS
            ).update_layout(
                plot_bgcolor='white',
                paper_bgcolor='white',
                xaxis_title='Framework',
                yaxis_title='Number of Controls'
            )
        )
    ], style={'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 
              'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'marginBottom': '30px'}),
    
    # Row 3: Risk Register Table
    html.Div([
        html.H3("🚨 High-Risk & Overdue Items", style={'color': '#2c3e50', 'marginBottom': '15px'}),
        dash_table.DataTable(
            id='risk-table',
            columns=[
                {'name': 'Control ID', 'id': 'Control_ID'},
                {'name': 'Control Name', 'id': 'Control_Name'},
                {'name': 'Framework', 'id': 'Framework'},
                {'name': 'Status', 'id': 'Status'},
                {'name': 'Risk', 'id': 'Risk_Level'},
                {'name': 'Owner', 'id': 'Owner'},
                {'name': 'Due Date', 'id': 'Due_Date'},
                {'name': 'Days Overdue', 'id': 'Days_Overdue'},
            ],
            data=df[(df['Risk_Level'] == 'High') | (df['Is_Overdue'] == True)].sort_values('Days_Overdue', ascending=False).to_dict('records'),
            style_cell={
                'textAlign': 'left',
                'padding': '10px',
                'fontSize': '12px'
            },
            style_header={
                'backgroundColor': '#2c3e50',
                'color': 'white',
                'fontWeight': 'bold'
            },
            style_data_conditional=[
                {
                    'if': {'filter_query': '{Risk_Level} = "High"'},
                    'backgroundColor': '#ffebee',
                },
                {
                    'if': {'filter_query': '{Is_Overdue} = True'},
                    'color': '#dc3545',
                    'fontWeight': 'bold'
                }
            ],
            page_size=10,
            sort_action='native',
            filter_action='native'
        )
    ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '8px', 
              'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'marginBottom': '30px'}),
    
    # Footer
    html.Div([
        html.P("📊 Dashboard created by Ivana Đuričić | Data Analysis & Security Compliance", 
               style={'textAlign': 'center', 'color': '#7f8c8d', 'fontSize': '12px', 'margin': '0'}),
        html.P("🔗 GitHub: github.com/ivanadjuricic", 
               style={'textAlign': 'center', 'color': '#3498db', 'fontSize': '12px', 'margin': '5px 0 0 0'})
    ], style={'backgroundColor': '#ecf0f1', 'padding': '15px', 'marginTop': '20px'})
    
], style={'backgroundColor': '#f8f9fa', 'padding': '20px', 'fontFamily': 'Arial, sans-serif'})

# Run app
if __name__ == '__main__':
    app.run(debug=True, port=8050)
