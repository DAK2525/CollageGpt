import streamlit as st
import pandas as pd

st.set_page_config(page_title="Campus Navigator", page_icon="🎓")

st.title("🏫 CollegeGPT")
st.write(" Driven for your dream colleges ")

# ---- INPUT SECTION ----
st.subheader("👇Enter your details")

col1, col2 = st.columns(2)

with col1:
    rank = st.number_input("Enter your rank🔢", min_value=1)
    budget = st.number_input("Budget per year 💵(₹)", min_value=50000)

with col2:
    location = st.text_input("Preferred location 📍(state)")
    course = st.text_input("Course 🔖(CSE/CSC/CSM/CSD/MECH/ECE/EEE/MBBS/MBA)")

    gender = st.sidebar.selectbox(
    "Select Gender",
    ["Men", "Women","co-ed"]
)

    
    course=st.text_input("category(sc,st,obc,bc,oc)")
# ---- BUTTON ----
if st.button("🕵️‍♂️ Find Campus"):

    df = pd.read_csv("colleges.csv")

    # filter logic
    result = df[
        (df["cutoff_rank"] >= rank) &
        (df["fees"] <= budget) &
        (df["course"].str.contains(course, case=False)) &
        (df["location"].str.contains(location, case=False))
    ]

    st.subheader("🏹Best Colleges For You...")

    if result.empty:
        st.error("No colleges found!!. Try changing rank/budget/location")
    else:
        # ranking logic
        result = result.sort_values(by="cutoff_rank")

        for i, row in result.iterrows():

            if rank < row["cutoff_rank"] * 0.5:
                tag = "🔥 Dream College"
            elif rank <= row["cutoff_rank"]:
                tag = "✔️ High Chance"
            else:
                tag = "🔐 Safe Option"

            st.markdown(f"""
### {row['college']} — {tag}
- Course: {row['course']}
- Location: {row['location']}
- Fees: ₹{row['fees']}/year
- Cutoff Rank: {row['cutoff_rank']}
""")
            st.markdown("""
<div style='
    background-colour:#00FF00;
    padding:15px;
    border-radius:10px;
    border-left:6px solid green;
'>
    <h3 style='color:green;'>NIT Example — High Chance ✅</h3>
    <p>Fees: ₹1,20,000</p>
</div>
""", unsafe_allow_html=True)
            st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #FFFFFF, #808080);
}
</style>
""", unsafe_allow_html=True)
            