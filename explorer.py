from dash import Dash,html,dcc,Input,Output
import pandas as pd,folium,plotly.express as px
from pathlib import Path
from math import radians,cos,hypot
file=Path('spacex_launch_geo.csv')
d=pd.read_csv(file if file.exists() else 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_geo.csv')
site='Launch Site'
kg='Payload Mass (kg)'
d['Outcome']=d['class'].map({1:'Success',0:'Other'})
a=Dash(__name__)
a.layout=html.Div([html.H2('Falcon 9 landing outcomes'),dcc.Dropdown(['All sites',*sorted(d[site].unique())],'All sites',id='site',clearable=False),dcc.Graph(id='pie'),html.H3('Payload range (kg)'),dcc.RangeSlider(0,10000,1000,value=[0,4000],id='mass'),dcc.Graph(id='scatter')],style={'maxWidth':'800px','padding':'12px','fontFamily':'Arial','color':'#154773'})
@a.callback(Output('pie','figure'),Output('scatter','figure'),Input('site','value'),Input('mass','value'))
def figures(s,mass):
    data=d if s=='All sites' else d[d[site]==s]
    pie=px.pie(data[data['class']==1] if s=='All sites' else data,names=site if s=='All sites' else 'Outcome',title='Successful outcomes by site' if s=='All sites' else 'Landing outcomes at '+s,color_discrete_sequence=['#176699','#e99042','#189785','#725399'])
    pie.update_traces(textinfo='value+percent')
    data=data[data[kg].between(*mass)]
    points=px.scatter(data,x=kg,y='Outcome',color=site,hover_name='Booster Version',title=f'{len(data)} launches from {mass[0]:,} to {mass[1]:,} kg')
    points.update_traces(marker_size=12)
    for f in [pie,points]:f.update_layout(height=330,margin=dict(t=55,b=35,l=20,r=20),font_size=16,template='plotly_white')
    return pie,points
@a.server.route('/map/<int:i>')
def maps(i):
    center,zoom=[([32,-100],4),([28.567,-80.61],12),([28.563,-80.572],15)][i]
    m=folium.Map(center,zoom_start=zoom,tiles='OpenStreetMap')
    for name,g in d.groupby(site):
        point=g[['Lat','Long']].iloc[0].tolist()
        if i==0:
            folium.Marker(point,tooltip=name).add_to(m)
        if i==1 and name.startswith(('KSC','CCAFS SLC')):
            n=int(g['class'].sum())
            folium.Marker(point,icon=folium.DivIcon(icon_anchor=(75,48),html=f'<div style="background:white;width:155px;text-align:center;font:bold 17px Arial;padding:6px">{name}<br><span style="color:green">{n} success</span> / <span style="color:#bf4421">{len(g)-n} other</span></div>')).add_to(m)
            folium.CircleMarker(point,radius=6,fill=True).add_to(m)
    if i==2:
        p,q=(28.56318,-80.57685),(28.56369,-80.56813)
        km=111.195*hypot(q[0]-p[0],(q[1]-p[1])*cos(radians(p[0])))
        folium.PolyLine([p,q],color='#ca4422',weight=5).add_to(m)
        for pt,t in [(p,'SLC-40'),(q,f'Coast: {km:.2f} km')]:
            folium.Marker(pt,tooltip=folium.Tooltip(t,permanent=True,direction='top',style='font: bold 18px Arial')).add_to(m)
    return m.get_root().render()
if __name__=='__main__':a.run(port=8064)
