import streamlit as st
import json

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="School Van Manager",
    page_icon="🚌",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main Container */
.main .block-container{
    max-width: 95%;
    padding-top: 1rem;
    padding-bottom: 1rem;
}

/* Reduce spacing */
div[data-testid="stVerticalBlock"]{
    gap: 0.4rem;
}

/* Dropdown Width */
div[data-baseweb="select"] {
    width: 320px;
}

/* Student Card */
.student-card {
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #444;
    background-color: #1e1e1e;
    color: #ffffff;
    margin-bottom: 12px;
    font-size: 14px;
    line-height: 1.7;
    min-height: 120px;
}

/* Pickup Box */
.pickup-box {
    padding: 10px;
    border-radius: 8px;
    border: 1px solid #444;
    background-color: #1e1e1e;
    color: #ffffff;
    margin-bottom: 8px;
    font-size: 14px;
}

/* Hardcoded Map Container */
.map-container {
    margin-top: 15px;
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #444;
}

/* Hide Streamlit Branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# TITLE
# ==========================================

st.title("🚌 School Van Student Manager")

# ==========================================
# LOAD JSON DATA
# ==========================================

with open("data.json", "r") as file:
    data = json.load(file)

vans = data["vans"]

# ==========================================
# DRIVER OPTIONS
# ==========================================

driver_options = []

for van in vans:
    option = f"{van['driver_name']} ({van['driver_phone']})"
    driver_options.append(option)

# ==========================================
# DRIVER SELECTION
# ==========================================

selected_driver = st.selectbox(
    "Select Driver",
    driver_options
)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# DISPLAY DATA
# ==========================================

for van in vans:

    option = f"{van['driver_name']} ({van['driver_phone']})"

    if option == selected_driver:

        # ==================================
        # MAIN CONTENT
        # ==================================

        left_col, right_col = st.columns([1, 2])

        # ==================================
        # LEFT SIDE
        # ==================================

        with left_col:

            # ----------------------------------
            # PICKUP AREAS
            # ----------------------------------

            st.markdown("### 📍 Pickup Areas")

            for point in van["pickup_points"]:

                # Supports both string and object
                if isinstance(point, dict):
                    point_name = point["name"]
                else:
                    point_name = point

                st.markdown(
                    f"""
                    <div class="pickup-box">
                        📌 {point_name}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            # ----------------------------------
            # BIJAPUR MAP
            # ----------------------------------

            st.markdown("### 🗺️ Bijapur Route Map")

            st.markdown("""
            <div class="map-container">

            <iframe
                src="https://www.google.com/maps?q=Bijapur,Karnataka&output=embed"
                width="100%"
                height="350"
                style="border:0;"
                allowfullscreen=""
                loading="lazy">
            </iframe>

            </div>
            """, unsafe_allow_html=True)

        # ==================================
        # RIGHT SIDE
        # ==================================

        with right_col:

            st.markdown("### 👨‍🎓 Students")

            students = van["students"]

            # ----------------------------------
            # DISPLAY 2 STUDENTS PER ROW
            # ----------------------------------

            for i in range(0, len(students), 2):

                col1, col2 = st.columns(2)

                # ----------------------------------
                # FIRST STUDENT
                # ----------------------------------

                with col1:

                    student = students[i]

                    st.markdown(
                        f"""
                        <div class="student-card">

                        <b>{i+1}. {student['name']}</b><br>

                        🎓 Standard: {student['standard']}<br>
                        📞 Parent Contact: {student['parent_contact']}<br>
                        📍 Pickup Point: {student['pickup_point']}

                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                # ----------------------------------
                # SECOND STUDENT
                # ----------------------------------

                if i + 1 < len(students):

                    with col2:

                        student = students[i + 1]

                        st.markdown(
                            f"""
                            <div class="student-card">

                            <b>{i+2}. {student['name']}</b><br>

                            🎓 Standard: {student['standard']}<br>
                            📞 Parent Contact: {student['parent_contact']}<br>
                            📍 Pickup Point: {student['pickup_point']}

                            </div>
                            """,
                            unsafe_allow_html=True
                        )