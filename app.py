import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(
    page_title="Smart Traffic Control",
    page_icon="🚦",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #1e3c72, #2a5298);
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
    .info-box {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ff4b4b;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header"><h1 style="color:white;">🚦 Smart Traffic Control System</h1><p style="color:white;">Multi-Agent Game Theory & Reinforcement Learning</p></div>', unsafe_allow_html=True)

# Helper Functions
def get_density_level(queue):
    if queue < 5:
        return ("Low", "🟢", queue)
    elif queue < 15:
        return ("Medium", "🟡", queue)
    else:
        return ("High", "🔴", queue)

def get_cars_to_pass(total_congestion):
    if total_congestion > 40:
        return 8
    elif total_congestion > 20:
        return 5
    else:
        return 3

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Configuration Panel")
    
    system_type = st.selectbox(
        "🎮 Traffic System",
        ["Smart Adaptive System", "Fixed Traffic System"]
    )
    
    st.markdown("---")
    
    time_steps = st.slider("⏱️ Simulation Duration", 10, 100, 30)
    max_arrival = st.slider("🚗 Max Cars per Road", 1, 10, 5)
    emergency_probability = st.slider("🚨 Emergency Probability", 0, 100, 10)
    
    st.markdown("---")
    
    run_simulation = st.button("▶️ Run Simulation", use_container_width=True)

# Game Theory Section
with st.expander("🎲 Game Theory Framework", expanded=False):
    st.markdown("### Nash Equilibrium Analysis")
    
    strategies = ["Green", "Red", "Extended Green", "Emergency Green"]
    
    payoff_matrix = {
        ("Green", "Green"): (-10, -10), ("Green", "Red"): (8, 2),
        ("Green", "Extended Green"): (-5, 5), ("Green", "Emergency Green"): (-8, 12),
        ("Red", "Green"): (2, 8), ("Red", "Red"): (-3, -3),
        ("Red", "Extended Green"): (1, 9), ("Red", "Emergency Green"): (0, 15),
        ("Extended Green", "Green"): (5, -5), ("Extended Green", "Red"): (9, 1),
        ("Extended Green", "Extended Green"): (-8, -8), ("Extended Green", "Emergency Green"): (-6, 15),
        ("Emergency Green", "Green"): (12, -8), ("Emergency Green", "Red"): (15, 0),
        ("Emergency Green", "Extended Green"): (15, -6), ("Emergency Green", "Emergency Green"): (-12, -12)
    }
    
    def best_response_a(b_strategy):
        return max(strategies, key=lambda a: payoff_matrix[(a, b_strategy)][0])
    
    def best_response_b(a_strategy):
        return max(strategies, key=lambda b: payoff_matrix[(a_strategy, b)][1])
    
    equilibria = [(a, b) for a in strategies for b in strategies 
                  if a == best_response_a(b) and b == best_response_b(a)]
    
    col1, col2 = st.columns(2)
    with col1:
        st.info("**Pure Nash Equilibrium**")
        for eq in equilibria:
            st.success(f"🚦 {eq[0]} ↔️ {eq[1]}")
    
    with col2:
        st.info("**Mixed Strategy Calculator**")
        road_a = st.number_input("North/South Queue", 0, 50, 8, key="mixed_a")
        road_b = st.number_input("East/West Queue", 0, 50, 2, key="mixed_b")
        total = road_a + road_b
        if total > 0:
            st.metric("Priority Probability", f"North/South: {road_a/total:.0%} | East/West: {road_b/total:.0%}")

# Simulation
if run_simulation:
    # Initialize queues
    queues = {"North": 0, "South": 0, "East": 0, "West": 0}
    history = {road: [] for road in queues}
    ns_history, ew_history = [], []
    reward_history = []
    total_reward = 0
    emergency_count = 0
    total_waiting_ns = total_waiting_ew = 0
    actions = []
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for t in range(time_steps):
        # Car arrival
        for road in queues:
            queues[road] += random.randint(0, max_arrival)
        
        before = queues.copy()
        ns_total = queues["North"] + queues["South"]
        ew_total = queues["East"] + queues["West"]
        
        # Emergency detection
        emergency = {road: random.randint(1, 100) <= emergency_probability for road in queues}
        emergency_detected = any(emergency.values())
        
        if emergency_detected:
            emergency_count += 1
        
        # Decision making
        if emergency["North"] or emergency["South"]:
            action_a, action_b = "Emergency Green 🚑", "Red"
            cars_to_pass = 10
            queues["North"] -= min(queues["North"], cars_to_pass)
            queues["South"] -= min(queues["South"], cars_to_pass)
            explanation = "🚨 Emergency vehicle detected on North/South"
            
        elif emergency["East"] or emergency["West"]:
            action_a, action_b = "Red", "Emergency Green 🚑"
            cars_to_pass = 10
            queues["East"] -= min(queues["East"], cars_to_pass)
            queues["West"] -= min(queues["West"], cars_to_pass)
            explanation = "🚨 Emergency vehicle detected on East/West"
            
        else:
            predicted_ns = ns_total + max_arrival
            predicted_ew = ew_total + max_arrival
            
            if predicted_ns > predicted_ew:
                action_a, action_b = "Extended Green", "Red"
                cars_to_pass = get_cars_to_pass(ns_total) if system_type == "Smart Adaptive System" else 3
                queues["North"] -= min(queues["North"], cars_to_pass)
                queues["South"] -= min(queues["South"], cars_to_pass)
                explanation = f"📊 Higher congestion on North/South ({predicted_ns} vs {predicted_ew})"
                
            elif predicted_ew > predicted_ns:
                action_a, action_b = "Red", "Extended Green"
                cars_to_pass = get_cars_to_pass(ew_total) if system_type == "Smart Adaptive System" else 3
                queues["East"] -= min(queues["East"], cars_to_pass)
                queues["West"] -= min(queues["West"], cars_to_pass)
                explanation = f"📊 Higher congestion on East/West ({predicted_ew} vs {predicted_ns})"
                
            else:
                action_a, action_b = "Green", "Red"
                cars_to_pass = 2
                queues["North"] -= min(queues["North"], cars_to_pass)
                queues["South"] -= min(queues["South"], cars_to_pass)
                explanation = "⚖️ Balanced congestion - default priority"
        
        # Ensure non-negative queues
        for road in queues:
            queues[road] = max(0, queues[road])
        
        # Calculate reward
        current_congestion = sum(queues.values())
        reward = (sum(before.values()) - current_congestion)
        total_reward += reward
        reward_history.append(reward)
        
        # Store history
        for road in queues:
            history[road].append(queues[road])
        ns_history.append(queues["North"] + queues["South"])
        ew_history.append(queues["East"] + queues["West"])
        total_waiting_ns += ns_history[-1]
        total_waiting_ew += ew_history[-1]
        
        # Log action
        actions.append({
            "Time": t + 1,
            "Decision": explanation[:50] + "...",
            "North/South Action": action_a,
            "East/West Action": action_b,
            "North": queues["North"], "South": queues["South"],
            "East": queues["East"], "West": queues["West"],
            "Emergency": "Yes" if emergency_detected else "No",
            "Reward": reward
        })
        
        progress_bar.progress((t + 1) / time_steps)
        status_text.info(f"🔄 Step {t+1}/{time_steps} | 🚗 Total Cars: {current_congestion}")
    
    progress_bar.empty()
    status_text.empty()
    
    # Results Display
    st.success("✅ Simulation Complete!")
    
    # Key Metrics
    st.markdown("### 📊 Key Performance Indicators")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("🚦 System", system_type.replace(" System", ""))
    with col2:
        st.metric("🚨 Emergencies", emergency_count)
    with col3:
        st.metric("🎯 Total Reward", f"{total_reward:.0f}")
    with col4:
        st.metric("⬆️ Avg NS Wait", f"{total_waiting_ns/time_steps:.1f}")
    with col5:
        st.metric("➡️ Avg EW Wait", f"{total_waiting_ew/time_steps:.1f}")
    
    # Live Intersection View
    st.markdown("### 🚦 Live Intersection Status")
    last = actions[-1]
    
    cols = st.columns([1, 2, 1])
    
    with cols[0]:
        st.markdown("#### Westbound")
        if "Emergency" in last["East/West Action"]:
            st.error(f"🚦 {last['East/West Action']}")
        else:
            st.success(f"🚦 {last['East/West Action']}")
        st.metric("🚗 Queue", last["West"])
    
    with cols[1]:
        st.markdown("""
        <div style='text-align:center; padding:20px; border:3px solid #333; border-radius:15px; background:linear-gradient(135deg, #667eea 0%, #764ba2 100%);'>
            <h3 style='color:white;'>🚦 INTERSECTION 🚦</h3>
            <p style='color:white; font-size:24px;'>⬆️ 🚗 ⬆️</p>
            <p style='color:white;'>🚗 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 🚗</p>
            <p style='color:white; font-size:24px;'>⬇️ 🚗 ⬇️</p>
        </div>
        """, unsafe_allow_html=True)
    
    with cols[2]:
        st.markdown("#### Eastbound")
        if "Emergency" in last["East/West Action"]:
            st.error(f"🚦 {last['East/West Action']}")
        else:
            st.success(f"🚦 {last['East/West Action']}")
        st.metric("🚗 Queue", last["East"])
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Northbound")
        st.metric("🚦 Signal", last["North/South Action"])
        st.metric("🚗 Queue", last["North"])
    
    with col2:
        st.markdown("#### Southbound")
        st.metric("🚦 Signal", last["North/South Action"])
        st.metric("🚗 Queue", last["South"])
    
    st.info(f"🧠 **AI Decision:** {last['Decision']}")
    
    # Visualizations
    st.markdown("### 📈 Traffic Analysis")
    
    # Congestion chart
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(ns_history, label="North/South", linewidth=2, color='#ff6b6b')
    ax.plot(ew_history, label="East/West", linewidth=2, color='#4ecdc4')
    ax.fill_between(range(len(ns_history)), ns_history, alpha=0.3, color='#ff6b6b')
    ax.fill_between(range(len(ew_history)), ew_history, alpha=0.3, color='#4ecdc4')
    ax.set_xlabel("Time Step", fontsize=12)
    ax.set_ylabel("Waiting Cars", fontsize=12)
    ax.set_title("Traffic Congestion Over Time", fontsize=14, fontweight='bold')
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
    
    # Individual roads
    fig2, ax2 = plt.subplots(figsize=(12, 5))
    colors = ['#ff6b6b', '#feca57', '#4ecdc4', '#45b7d1']
    for (road, color) in zip(queues.keys(), colors):
        ax2.plot(history[road], label=f"{road} Road", linewidth=1.5, color=color, alpha=0.8)
    ax2.set_xlabel("Time Step", fontsize=12)
    ax2.set_ylabel("Queue Length", fontsize=12)
    ax2.set_title("Individual Road Queue Analysis", fontsize=14, fontweight='bold')
    ax2.legend(loc='upper left')
    ax2.grid(True, alpha=0.3)
    st.pyplot(fig2)
    
    # Reward chart
    fig3, ax3 = plt.subplots(figsize=(12, 4))
    ax3.plot(reward_history, color='#2ecc71', linewidth=2, marker='o', markersize=3)
    ax3.axhline(y=0, color='red', linestyle='--', alpha=0.5)
    ax3.fill_between(range(len(reward_history)), reward_history, 0, alpha=0.3, color='#2ecc71')
    ax3.set_xlabel("Time Step", fontsize=12)
    ax3.set_ylabel("Reward", fontsize=12)
    ax3.set_title("Reinforcement Learning Reward Signal", fontsize=14, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    st.pyplot(fig3)
    
    # Comparison chart
    fig4, ax4 = plt.subplots(figsize=(8, 6))
    avg_ns = total_waiting_ns / time_steps
    avg_ew = total_waiting_ew / time_steps
    bars = ax4.bar(["North/South", "East/West"], [avg_ns, avg_ew], 
                   color=['#ff6b6b', '#4ecdc4'], edgecolor='black', linewidth=2)
    ax4.set_ylabel("Average Waiting Cars", fontsize=12)
    ax4.set_title("Average Wait Time by Direction", fontsize=14, fontweight='bold')
    for bar, val in zip(bars, [avg_ns, avg_ew]):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                f'{val:.1f}', ha='center', fontsize=11, fontweight='bold')
    st.pyplot(fig4)
    
    # Heatmap
    fig5, ax5 = plt.subplots(figsize=(12, 4))
    heatmap_data = np.array([history["North"], history["South"], history["East"], history["West"]])
    im = ax5.imshow(heatmap_data, aspect='auto', cmap='YlOrRd')
    ax5.set_yticks([0, 1, 2, 3])
    ax5.set_yticklabels(["North", "South", "East", "West"])
    ax5.set_xlabel("Time Step", fontsize=12)
    ax5.set_title("Traffic Density Heatmap", fontsize=14, fontweight='bold')
    plt.colorbar(im, ax=ax5, label="Cars Waiting")
    st.pyplot(fig5)
    
    # Data table
    with st.expander("📋 Detailed Simulation Log", expanded=False):
        st.dataframe(pd.DataFrame(actions), use_container_width=True, height=400)

else:
    st.info("👈 Configure settings in the sidebar and click 'Run Simulation' to start")