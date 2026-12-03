
import streamlit as st
from datetime import datetime, timezone
import random

st.set_page_config(
    page_title="PitGuard AI",
    page_icon="🏎️",
    layout="wide"
)

st.title("🏎️ PitGuard AI")
st.subheader("Human-Approved Autonomous Race Decisions")

st.warning(
    "Prototype mode: telemetry and Kafka provenance are simulated. "
    "This is not connected to a live Confluent cluster."
)

st.sidebar.header("Race Telemetry")

lap = st.sidebar.slider("Current lap", 1, 70, 24)
tire_wear = st.sidebar.slider("Tire wear (%)", 0, 100, 78)
tire_age = st.sidebar.slider("Tire age (laps)", 1, 40, 22)
gap = st.sidebar.slider("Gap to next car (seconds)", 0.0, 20.0, 2.5)
rain = st.sidebar.checkbox("Rain expected")
provenance_present = st.sidebar.checkbox(
    "Kafka provenance available", value=True
)

st.sidebar.caption("All values are simulated for this demo.")

col1, col2, col3 = st.columns(3)
col1.metric("Current Lap", lap)
col2.metric("Tire Wear", f"{tire_wear}%")
col3.metric("Gap Ahead", f"{gap:.1f}s")

st.divider()
st.header("🤖 Strategy Recommendation")

if not provenance_present:
    decision = "HOLD"
    reason = "Required Kafka provenance is missing. Human review required."
elif tire_wear >= 75 or (rain and tire_wear >= 55):
    decision = "PIT NOW"
    reason = "Tire wear is high or wet conditions may require a strategy change."
else:
    decision = "STAY OUT"
    reason = "Current simulated tire conditions do not require an immediate stop."

if decision == "HOLD":
    st.error(f"⛔ {decision}")
elif decision == "PIT NOW":
    st.warning(f"🟠 {decision}")
else:
    st.success(f"🟢 {decision}")

st.write(reason)

st.subheader("📡 Event Provenance")

if provenance_present:
    provenance = {
        "topic": "pitguard.race.telemetry",
        "partition": 0,
        "offset": random.randint(1000, 9999),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    st.json(provenance)
    st.caption("Simulated metadata — not a real Kafka event.")
else:
    st.error("Missing provenance. Recommendation cannot be approved.")

st.divider()
st.header("👨‍✈️ Race Engineer Approval")

st.write("AI proposes. A human engineer makes the final decision.")

if decision == "HOLD":
    st.info("Approval disabled until valid provenance is available.")
else:
    c1, c2 = st.columns(2)

    if c1.button("✅ Approve Suggestion", use_container_width=True):
        st.session_state["approval"] = f"APPROVED: {decision}"

    if c2.button("❌ Reject Suggestion", use_container_width=True):
        st.session_state["approval"] = f"REJECTED: {decision}"

    if "approval" in st.session_state:
        st.success(st.session_state["approval"])

st.divider()
st.caption(
    "PitGuard AI | Hackathon prototype | "
    "Simulated telemetry | Human approval required"
)
