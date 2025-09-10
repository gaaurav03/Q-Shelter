"""
Project Q-SHELTER Dashboard
===========================

A Streamlit dashboard demonstrating integrated disaster response capabilities:
1. Simulated Data Fabric with location mapping
2. AI Damage Assessment from satellite imagery  
3. Quantum-optimized logistics routing

This is a Proof-of-Concept for hackathon demonstration.
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from data_simulator import (
    get_locations, 
    get_warehouse_location, 
    get_delivery_points,
    generate_aid_requests,
    create_mock_satellite_image,
    calculate_distance_matrix
)
from ai_damage import classify_damage_from_pil, get_damage_recommendations
from quantum_optimizer import QuantumRouteOptimizer, format_route_for_display

# Page configuration
st.set_page_config(
    page_title="Project Q-SHELTER",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def create_location_map(locations, aid_requests=None, optimal_route=None):
    """
    Create an interactive map showing disaster locations and aid requests.
    
    Args:
        locations (dict): Dictionary of location data
        aid_requests (list): List of aid request data
        optimal_route (list): List of location IDs in optimal visiting order
    
    Returns:
        plotly.graph_objects.Figure: Interactive map figure
    """
    
    # Create base map
    fig = go.Figure()
    
    # Add location markers
    for loc_key, loc_data in locations.items():
        color = "red" if loc_data["type"] == "warehouse" else "blue"
        symbol = "star" if loc_data["type"] == "warehouse" else "circle"
        size = 15 if loc_data["type"] == "warehouse" else 10
        
        fig.add_trace(go.Scattermapbox(
            lat=[loc_data["lat"]],
            lon=[loc_data["lon"]],
            mode="markers",
            marker=dict(size=size, color=color, symbol=symbol),
            text=f"{loc_data['name']}<br>{loc_data['description']}<br>Type: {loc_data['type']}",
            name=loc_data["name"],
            hovertemplate="<b>%{text}</b><br>Lat: %{lat}<br>Lon: %{lon}<extra></extra>"
        ))
    
    # Add aid request markers if provided
    if aid_requests:
        for req in aid_requests:
            if not req["resolved"]:  # Only show unresolved requests
                urgency_colors = {"critical": "red", "high": "orange", "medium": "yellow"}
                color = urgency_colors.get(req["urgency"], "gray")
                
                fig.add_trace(go.Scattermapbox(
                    lat=[req["lat"]],
                    lon=[req["lon"]],
                    mode="markers",
                    marker=dict(size=8, color=color, symbol="triangle-up"),
                    text=f"AID REQUEST<br>{req['text'][:50]}...<br>Urgency: {req['urgency']}<br>Category: {req['category']}",
                    name=f"Aid Request ({req['urgency']})",
                    hovertemplate="<b>%{text}</b><br>Lat: %{lat}<br>Lon: %{lon}<extra></extra>"
                ))
    
    # Add optimal route if provided
    if optimal_route:
        route_lats = []
        route_lons = []
        location_list = list(locations.values())
        
        for location_id in optimal_route:
            if location_id < len(location_list):
                route_lats.append(location_list[location_id]["lat"])
                route_lons.append(location_list[location_id]["lon"])
        
        # Add route lines
        fig.add_trace(go.Scattermapbox(
            lat=route_lats,
            lon=route_lons,
            mode="lines",
            line=dict(width=4, color="purple"),
            name="Optimal Route",
            hovertemplate="Optimal Route<extra></extra>"
        ))
    
    # Configure map layout
    fig.update_layout(
        mapbox=dict(
            style="open-street-map",
            center=dict(lat=40.758, lon=-73.985),
            zoom=13
        ),
        height=600,
        margin=dict(l=0, r=0, t=30, b=0),
        title="Q-SHELTER Disaster Response Map"
    )
    
    return fig

def main():
    """Main Streamlit application."""
    
    # Title and header
    st.title("🛡️ Project Q-SHELTER")
    st.subheader("Integrated Disaster Response Dashboard")
    st.markdown("---")
    
    # Load data
    locations = get_locations()
    warehouse = get_warehouse_location()
    delivery_points = get_delivery_points()
    aid_requests = generate_aid_requests()
    
    # Initialize session state for optimal route and results
    if "optimal_route" not in st.session_state:
        st.session_state.optimal_route = None
    if "optimization_results" not in st.session_state:
        st.session_state.optimization_results = None
    
    # Sidebar
    with st.sidebar:
        st.header("📊 Dashboard Controls")
        
        # Data overview
        st.subheader("📍 Situation Overview")
        st.info(f"""
        **Active Locations:** {len(locations)}
        **Aid Requests:** {len(aid_requests)}
        **Unresolved Requests:** {len([req for req in aid_requests if not req['resolved']])}
        **Warehouse:** {warehouse['name']}
        """)
        
        # Aid requests display
        st.subheader("🆘 Active Aid Requests")
        unresolved_requests = [req for req in aid_requests if not req["resolved"]]
        
        for i, req in enumerate(unresolved_requests[:5]):  # Show top 5
            urgency_emoji = {"critical": "🔴", "high": "🟠", "medium": "🟡"}
            emoji = urgency_emoji.get(req["urgency"], "⚪")
            
            with st.expander(f"{emoji} {req['id']} - {req['urgency'].upper()}"):
                st.write(f"**Location:** {req['location']}")
                st.write(f"**Category:** {req['category']}")
                st.write(f"**Time:** {req['timestamp']}")
                st.write(f"**Request:** {req['text']}")
        
        if len(unresolved_requests) > 5:
            st.caption(f"... and {len(unresolved_requests) - 5} more requests")
        
        st.markdown("---")
        
        # AI Damage Assessment placeholder
        st.subheader("🤖 AI Damage Assessment")
        
        # Generate and display a sample satellite image
        if st.button("🛰️ Analyze New Satellite Image"):
            sample_image = create_mock_satellite_image("mixed")
            st.image(sample_image, caption="Satellite Image Analysis", width=200)
            
            # Real AI analysis using our AI damage assessment module
            damage_level, confidence, details = classify_damage_from_pil(sample_image)
            
            # Display results with appropriate styling
            if damage_level == "Low Damage":
                st.success(f"✅ {damage_level} (Confidence: {confidence:.1%})")
            elif damage_level == "Medium Damage":
                st.warning(f"⚠️ {damage_level} (Confidence: {confidence:.1%})")
            elif damage_level == "High Damage":
                st.error(f"❌ {damage_level} (Confidence: {confidence:.1%})")
            else:
                st.error(f"❌ Analysis Error: {damage_level}")
            
            # Show AI reasoning
            if "classification_reasoning" in details:
                with st.expander("🧠 AI Analysis Details"):
                    st.write(f"**Reasoning:** {details['classification_reasoning']}")
                    
                    # Get and display recommendations
                    recommendations = get_damage_recommendations(damage_level, confidence)
                    st.write(f"**Priority:** {recommendations['priority']}")
                    st.write(f"**Timeline:** {recommendations['timeline']}")
                    st.write("**Recommended Actions:**")
                    for action in recommendations['actions'][:3]:
                        st.write(f"• {action}")
        
        st.markdown("---")
        
        # Quantum Optimizer placeholder
        st.subheader("⚛️ Quantum Route Optimizer")
        st.write("Optimize delivery routes using QAOA")
        
        if st.button("🚛 Calculate Optimal Routes", type="primary"):
            with st.spinner("Running quantum optimization..."):
                try:
                    # Real quantum optimization using our quantum optimizer
                    distance_matrix = calculate_distance_matrix()
                    quantum_optimizer = QuantumRouteOptimizer(locations, distance_matrix)
                    
                    # Run optimization (this will take a moment)
                    optimization_results = quantum_optimizer.optimize_routes()
                    
                    # Store results in session state
                    st.session_state.optimal_route = optimization_results["optimal_route"]
                    st.session_state.optimization_results = optimization_results
                    
                    # Display success message with details
                    st.success("✅ Quantum route optimization complete!")
                    
                    improvement = optimization_results["improvement_percentage"]
                    optimization_time = optimization_results["optimization_time"]
                    
                    st.info(f"""🎯 **Optimization Results:**
                    • **Route Cost:** {optimization_results['optimal_cost']:.2f} units
                    • **Improvement:** {improvement:.1f}% over classical
                    • **Optimization Time:** {optimization_time:.2f}s
                    • **Algorithm:** QAOA with {quantum_optimizer.num_qubits} qubits""")
                    
                    # Show route summary
                    route_display = format_route_for_display(optimization_results["optimal_route"], locations)
                    st.write(f"**Optimal Route:** {route_display}")
                    
                except Exception as e:
                    st.error(f"❌ Optimization failed: {str(e)}")
                    # Fallback to simple route
                    delivery_ids = list(range(1, len(locations)))
                    np.random.shuffle(delivery_ids)
                    st.session_state.optimal_route = [0] + delivery_ids + [0]
    
    # Main content area
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("🗺️ Real-time Disaster Zone Map")
        
        # Create and display the map
        map_fig = create_location_map(
            locations, 
            aid_requests=aid_requests, 
            optimal_route=st.session_state.optimal_route
        )
        st.plotly_chart(map_fig, use_container_width=True)
        
        # Map legend
        st.markdown("""
        **Map Legend:**
        - ⭐ **Red Star**: Emergency Warehouse (Supply Depot)
        - 🔵 **Blue Circles**: Key Locations (Hospitals, Shelters, etc.)
        - 🔺 **Triangles**: Aid Requests (Color by urgency: Red=Critical, Orange=High, Yellow=Medium)
        - 🟣 **Purple Line**: Quantum-Optimized Route (when calculated)
        """)
        
        # Show optimization details if available
        if st.session_state.optimization_results is not None:
            st.subheader("⚡ Quantum Optimization Results")
            results = st.session_state.optimization_results
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("Route Cost", f"{results['optimal_cost']:.2f}", 
                         delta=f"-{results['improvement_percentage']:.1f}%")
            with col_b:
                st.metric("Optimization Time", f"{results['optimization_time']:.2f}s")
            with col_c:
                st.metric("Qubits Used", results['algorithm_info']['qubits'])
            
            # Route details
            with st.expander("📝 Detailed Route Steps"):
                route_df = pd.DataFrame(results['route_details'])
                if not route_df.empty:
                    st.dataframe(route_df[['step', 'from', 'to', 'distance']], use_container_width=True)
    
    with col2:
        st.subheader("📈 Quick Stats")
        
        # Statistics
        critical_requests = len([req for req in aid_requests if req["urgency"] == "critical" and not req["resolved"]])
        high_requests = len([req for req in aid_requests if req["urgency"] == "high" and not req["resolved"]])
        medium_requests = len([req for req in aid_requests if req["urgency"] == "medium" and not req["resolved"]])
        
        st.metric("Critical Requests", critical_requests, delta=None)
        st.metric("High Priority", high_requests, delta=None)
        st.metric("Medium Priority", medium_requests, delta=None)
        
        # Request categories
        st.subheader("📊 Request Categories")
        categories = {}
        for req in aid_requests:
            if not req["resolved"]:
                categories[req["category"]] = categories.get(req["category"], 0) + 1
        
        if categories:
            cat_df = pd.DataFrame(list(categories.items()), columns=["Category", "Count"])
            fig_pie = px.pie(cat_df, values="Count", names="Category", title="Unresolved Requests by Category")
            fig_pie.update_layout(height=300)
            st.plotly_chart(fig_pie, use_container_width=True)
        
        # System status
        st.subheader("🔧 System Status")
        st.success("✅ Data Fabric: Online")
        st.success("✅ AI Assessment: Ready")  
        st.success("✅ Quantum Optimizer: Ready")
        st.info("🔄 Map Updates: Real-time")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray;'>
    <p>Project Q-SHELTER • Hackathon PoC • Integrating Data Fabric + AI + Quantum Computing</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
