import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ===============================
# CONFIG
# ===============================
st.set_page_config(
    page_title="Construction Cost Estimator",
    layout="wide"
)

FT_TO_M = 0.3048
cement_density = 1440
cement_bag_weight = 50

# ===============================
# HEADER
# ===============================
st.title("🏗️ Construction Cost Estimator App")
st.markdown(
    "<h4 style='color:steelblue;'>Engineering-Standard Cost Estimation</h4>",
    unsafe_allow_html=True
)

# ✅ CORRECT IMAGE USAGE (NO PIL)
st.image(
    "https://images.unsplash.com/photo-1503387762-592deb58ef4e",
    use_column_width=True
)

# ===============================
# SIDEBAR INPUTS
# ===============================
st.sidebar.header("Project Inputs")

num_floors = st.sidebar.number_input("Number of Floors", 1, 20, 2)
floor_height_ft = st.sidebar.number_input("Floor Height (ft)", 8.0)
wall_thickness_ft = st.sidebar.number_input("Wall Thickness (ft)", 0.5)
slab_thickness_ft = st.sidebar.number_input("Slab Thickness (ft)", 0.5)

cement_cost_per_bag = st.sidebar.number_input("Cement Cost per Bag", 1.0)

indirect_pct = st.sidebar.slider("Indirect Cost %", 0.0, 30.0, 5.0)
overhead_pct = st.sidebar.slider("Overhead %", 0.0, 30.0, 5.0)
profit_pct = st.sidebar.slider("Profit %", 0.0, 40.0, 10.0)
contingency_pct = st.sidebar.slider("Contingency %", 0.0, 20.0, 5.0)

floor_height = floor_height_ft * FT_TO_M
wall_thickness = wall_thickness_ft * FT_TO_M
slab_thickness = slab_thickness_ft * FT_TO_M

# ===============================
# ROOM INPUTS
# ===============================
st.header("🏢 Room Dimensions (Feet)")

room_data = []

for f in range(num_floors):
    st.subheader(f"Floor {f + 1}")
    rooms = st.number_input(
        f"Rooms on Floor {f + 1}",
        1, 10, 2,
        key=f"rooms_{f}"
    )

    for r in range(rooms):
        col1, col2 = st.columns(2)
        length_ft = col1.number_input(
            f"Room {r + 1} Length (ft)",
            5.0,
            key=f"l_{f}_{r}"
        )
        width_ft = col2.number_input(
            f"Room {r + 1} Width (ft)",
            5.0,
            key=f"w_{f}_{r}"
        )

        room_data.append(
            (f, length_ft * FT_TO_M, width_ft * FT_TO_M)
        )

# ===============================
# CALCULATIONS
# ===============================
def cement_bags(length, width):
    wall_vol = 2 * (length + width) * floor_height * wall_thickness
    slab_vol = length * width * slab_thickness
    concrete_vol = wall_vol + slab_vol
    cement_vol = concrete_vol * 0.30
    return (cement_vol * cement_density) / cement_bag_weight

total_bags = sum(cement_bags(l, w) for _, l, w in room_data)
cement_cost = total_bags * cement_cost_per_bag

indirect_cost = cement_cost * indirect_pct / 100
overhead_cost = cement_cost * overhead_pct / 100
profit = (cement_cost + indirect_cost + overhead_cost) * profit_pct / 100
contingency = (
    cement_cost + indirect_cost + overhead_cost + profit
) * contingency_pct / 100

final_cost = (
    cement_cost + indirect_cost +
    overhead_cost + profit + contingency
)

# ===============================
# COST DASHBOARD
# ===============================
st.header("💰 Cost Breakdown")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Cement Bags", f"{total_bags:.2f}")
c2.metric("Direct Cost", f"{cement_cost:.2f}")
c3.metric("Profit", f"{profit:.2f}")
c4.metric("Final Cost", f"{final_cost:.2f}")

# ===============================
# PIE CHART
# ===============================
labels = ["Direct", "Indirect", "Overhead", "Profit", "Contingency"]
values = [
    cement_cost,
    indirect_cost,
    overhead_cost,
    profit,
    contingency
]

fig1, ax1 = plt.subplots()
ax1.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
ax1.axis("equal")
st.pyplot(fig1)

# ===============================
# 3D BUILDING MODEL
# ===============================
st.header("🏗️ 3D Building Model")

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection="3d")

x_offset = 0
y_offset = 0

for floor, length, width in room_data:
    z = floor * floor_height
    ax.bar3d(
        x_offset, y_offset, z,
        length, width, floor_height,
        alpha=0.85
    )
    x_offset += length + 0.5

ax.set_xlabel("Length (m)")
ax.set_ylabel("Width (m)")
ax.set_zlabel("Height (m)")
st.pyplot(fig)

# ===============================
# FOOTER IMAGE
# ===============================
st.image(
    "https://images.unsplash.com/photo-1581090700227-1e37b190418e",
    use_column_width=True
)

st.success("✅ Estimation Completed Successfully")
