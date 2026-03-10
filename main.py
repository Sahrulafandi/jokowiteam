import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import random
import time
from datetime import datetime
from streamlit_autorefresh import st_autorefresh


# ===============================
# PAGE CONFIG
# ===============================

st.set_page_config(
    page_title="Number System Intelligence Lab",
    layout="wide"
)
# ===============================
# AUTO REFRESH EVERY SECOND
# ==============================

st_autorefresh(interval=1000, key="timer")

# ===============================
# VINTAGE NEON STYLE
# ===============================

st.markdown("""
<style>

.stApp{
background: radial-gradient(circle,#0b0b0b,#000);
color:#00ff9f;
font-family:monospace;
}

.binary-rain{
position:fixed;
top:0;
left:0;
width:100%;
height:100%;
opacity:0.07;
pointer-events:none;
font-size:18px;
color:#00ff9f;
white-space:nowrap;
animation: rain 20s linear infinite;
}

h1,h2,h3{
color:#00ff9f;
text-shadow:0px 0px 8px #00ff9f;
}

.block-container{
padding-top:2rem;
}

.stButton>button{
background:linear-gradient(45deg,#00ff9f,#00d4ff);
color:black;
border:none;
border-radius:8px;
font-weight:bold;
box-shadow:0 0 8px #00ff9f;
}

.metric-card{
background:#111;
border:1px solid #00ff9f;
border-radius:10px;
padding:20px;
text-align:center;
box-shadow:0 0 10px #00ff9f;
}

.metric-value{
font-size:36px;
color:#00ff9f;
font-weight:bold;
}

.metric-label{
font-size:14px;
color:#aaa;
}

@keyframes rain{
0%{transform:translateY(-100%)}
100%{transform:translateY(100%)}
}

.stTabs [data-baseweb="tab-list"]{
gap:8px;
background:#111;
padding:8px;
border-radius:12px;
}

.stTabs [data-baseweb="tab"]{
height:50px;
background:#1a1a1a;
border-radius:10px;
padding:10px 18px;
color:#aaa;
font-weight:600;
border:1px solid rgba(255,255,255,0.05);
}

.stTabs [aria-selected="true"]{
transform:scale(1.05);
transition:0.2s;
background:linear-gradient(135deg,#00ff9f,#00d4ff);
color:black;
box-shadow:0 0 10px rgba(0,255,159,0.7);
}

</style>
""", unsafe_allow_html=True)


binary = "01 " * 400
st.markdown(f'<div class="binary-rain">{binary}</div>', unsafe_allow_html=True)

# ===============================
# SESSION BOOT
# ===============================

def init_state():

    defaults = {
        "history": [],
        "score": 0,
        "streak": 0,
        "session_start": time.time(),
        "game_q": None,
        "convert_result": None
    }

    for k,v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()
    
# ===============================
# SESSION TIME
# ==============================
elapsed = int(time.time() - st.session_state.session_start)

hours = elapsed // 3600
minutes = (elapsed % 3600) // 60
seconds = elapsed % 60

session_time = f"{hours:02d}:{minutes:02d}:{seconds:02d}"

# ===============================
# HEADER
# ===============================

st.title("Number System Intelligence Lab")
st.caption("Binary • Octal • Decimal • Hexadecimal • Data Integrity • 3D Visualization")

# =============================
# CPU Meter
# =============================
cpu = random.randint(10,90) # berfungsi sebagai placeholder untuk load CPU nyata yang dapat diintegrasikan dengan psutil atau library serupa untuk data real-time

# ===============================
# METRICS
# ===============================

col1,col2,col3,col4=st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-value">{len(st.session_state.history)}</div>
    <div class="metric-label">CONVERSIONS</div>
    </div>
    """, unsafe_allow_html=True)
    
with col2:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-value">10K</div>
    <div class="metric-label">DATASET TESTED</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-value">{session_time}</div>
    <div class="metric-label">SESSION TIME</div>
    </div>
    """, unsafe_allow_html=True)
    
with col4:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-value">{cpu}%</div>
    <div class="metric-label">CPU LOAD</div>
    </div>
    """, unsafe_allow_html=True)
st.divider()

# ===============================
# TABS
# ===============================

tab1,tab2,tab3,tab4,tab5,tab6,tab7,tab8 = st.tabs([
"🔄 Converter",
"📂 Dataset Analyzer",
"🧠 Binary Logic",
"🛡 Error Detection Lab",
"📡 Packet Simulator",
"📊 Analytics Dashboard",
"🎮 Learning Game",
"🧊 3D Binary Visualizer"
])
# ===============================
# FUNCTIONS
# ===============================

def convert_number(value, base):
    """Convert number to all number systems"""

    try:

        decimal = int(value, base)

        return {
            "decimal": str(decimal),
            "binary": bin(decimal)[2:],
            "octal": oct(decimal)[2:],
            "hex": hex(decimal)[2:].upper()
        }

    except ValueError:

        return None


def parity_bit(binary):
    """Calculate parity bit"""

    ones = binary.count("1")

    if ones % 2 == 0:
        return "Even Parity"
    else:
        return "Odd Parity"


def crc(data, polynomial="1011"):
    """CRC error detection"""

    data = list(data + "0" * (len(polynomial) - 1))
    poly = list(polynomial)

    for i in range(len(data) - len(poly) + 1):

        if data[i] == "1":

            for j in range(len(poly)):
                data[i + j] = str(int(data[i + j] != poly[j]))

    return "".join(data[-(len(poly) - 1):])


def render_binary_grid(binary):
    """Visual binary LED grid"""

    if not binary:
        return

    bits = list(binary)

    # limit visualization
    if len(bits) > 32:
        st.info("Binary visualization limited to first 32 bits")
        bits = bits[:32]

    cols = st.columns(len(bits))

    for i, bit in enumerate(bits):

        if bit == "1":

            cols[i].markdown(
                """
                <div style="
                background:#00ff9f;
                color:black;
                padding:16px;
                text-align:center;
                border-radius:6px;
                font-weight:bold;
                ">
                1
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            cols[i].markdown(
                """
                <div style="
                background:#111;
                border:1px solid #00ff9f;
                padding:16px;
                text-align:center;
                border-radius:6px;
                color:#aaa;
                ">
                0
                </div>
                """,
                unsafe_allow_html=True
            )


# ===============================
# SESSION STATE INIT
# ===============================

if "history" not in st.session_state:
    st.session_state.history = []

if "convert_result" not in st.session_state:
    st.session_state.convert_result = None


# ===============================
# TAB 1 CONVERTER
# ===============================

with tab1:

    st.subheader("Universal Number Converter")

    col1, col2 = st.columns(2)

    with col1:

        system = st.selectbox(
            "Input Number System",
            ["Decimal", "Binary", "Octal", "Hexadecimal"]
        )

    with col2:

        number = st.text_input(
            "Enter Number",
            placeholder="Example: 25 / 11001 / 31 / 1F"
        )

    # convert button
    if st.button("Convert Number"):

        if number == "":
            st.warning("Please enter a number first")
            st.stop()

        base_map = {
            "Decimal": 10,
            "Binary": 2,
            "Octal": 8,
            "Hexadecimal": 16
        }

        result = convert_number(number, base_map[system])

        if result is None:

            st.error("Invalid number for selected system")

        else:

            st.session_state.convert_result = result

            # save history
            st.session_state.history.append({
                "input": number,
                "system": system,
                "time": datetime.now()
            })


    # ===============================
    # SHOW RESULT (stable)
    # ===============================

    if st.session_state.convert_result:

        result = st.session_state.convert_result

        df = pd.DataFrame({
            "System": ["Decimal", "Binary", "Octal", "Hexadecimal"],
            "Value": [
                result["decimal"],
                result["binary"],
                result["octal"],
                result["hex"]
            ]
        }).astype(str)

        st.success("Conversion Result")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Binary Visualization")

        render_binary_grid(result["binary"])
# ===============================
# TAB 2 DATASET ANALYZER (UPGRADED)
# ===============================

with tab2:

    st.subheader("Dataset Conversion Analyzer")

    file = st.file_uploader(
        "Upload CSV Dataset",
        type=["csv"]
    )

    if file is not None:

        try:

            df = pd.read_csv(file)

            st.success("Dataset Loaded")

            st.write("Dataset Preview")

            st.dataframe(df.head(), use_container_width=True)

            # =========================
            # VALIDATION
            # =========================

            if "number" not in df.columns:

                st.error("CSV must contain column named 'number'")
                st.stop()

            # =========================
            # CLEAN DATA
            # =========================

            df["number"] = pd.to_numeric(df["number"], errors="coerce")

            before = len(df)

            df = df.dropna()

            after = len(df)

            if before != after:

                st.warning(f"{before-after} invalid rows removed")

            df["number"] = df["number"].astype(int)

            # =========================
            # CONVERSIONS
            # =========================

            df["binary"] = df["number"].apply(lambda x: bin(x)[2:])
            df["octal"] = df["number"].apply(lambda x: oct(x)[2:])
            df["hex"] = df["number"].apply(lambda x: hex(x)[2:].upper())

            st.subheader("Converted Dataset")

            st.dataframe(df, use_container_width=True)

            # =========================
            # DATASET STATISTICS
            # =========================

            st.subheader("Dataset Statistics")

            col1, col2, col3 = st.columns(3)

            col1.metric("Rows", len(df))
            col2.metric("Min", df["number"].min())
            col3.metric("Max", df["number"].max())

            # =========================
            # VISUALIZATION
            # =========================

            st.subheader("Dataset Distribution")

            fig = px.histogram(
                df,
                x="number",
                nbins=30,
                template="plotly_dark"
            )

            st.plotly_chart(fig, use_container_width=True)

            # =========================
            # BINARY LENGTH ANALYSIS
            # =========================

            df["bit_length"] = df["binary"].apply(len)

            fig2 = px.histogram(
                df,
                x="bit_length",
                template="plotly_dark",
                title="Binary Length Distribution"
            )

            st.plotly_chart(fig2, use_container_width=True)

            # =========================
            # DOWNLOAD OPTIONS
            # =========================

            st.subheader("Download Results")

            col1, col2 = st.columns(2)

            with col1:

                st.download_button(
                    "Download CSV",
                    df.to_csv(index=False),
                    "converted_dataset.csv",
                    "text/csv"
                )

            with col2:

                st.download_button(
                    "Download JSON",
                    df.to_json(orient="records"),
                    "converted_dataset.json",
                    "application/json"
                )

        except Exception as e:

            st.error("Error processing dataset")
            st.write(e)

# ===============================
# TAB 3 BINARY LOGIC LAB (UPGRADED)
# ===============================

with tab3:

    st.subheader("Binary Logic Simulator")

    col1, col2 = st.columns(2)

    with col1:
        a = st.text_input("Binary A", placeholder="Example: 1010")

    with col2:
        b = st.text_input("Binary B", placeholder="Example: 1100")

    if st.button("Compute Logic"):

        # =========================
        # VALIDATION
        # =========================

        if a == "" or b == "":
            st.warning("Enter both binary numbers")
            st.stop()

        if not all(c in "01" for c in a+b):
            st.error("Inputs must be binary (0 or 1)")
            st.stop()

        # =========================
        # NORMALIZE LENGTH
        # =========================

        max_len = max(len(a), len(b))

        a = a.zfill(max_len)
        b = b.zfill(max_len)

        A = int(a, 2)
        B = int(b, 2)

        # =========================
        # LOGIC OPERATIONS
        # =========================

        AND = bin(A & B)[2:].zfill(max_len)
        OR = bin(A | B)[2:].zfill(max_len)
        XOR = bin(A ^ B)[2:].zfill(max_len)
        NAND = bin(~(A & B) & ((1 << max_len)-1))[2:].zfill(max_len)
        NOR = bin(~(A | B) & ((1 << max_len)-1))[2:].zfill(max_len)

        # =========================
        # RESULT TABLE
        # =========================

        st.subheader("Logic Results")

        df = pd.DataFrame({
            "Operation": ["AND", "OR", "XOR", "NAND", "NOR"],
            "Result": [AND, OR, XOR, NAND, NOR]
        })

        st.dataframe(df, use_container_width=True, hide_index=True)

        # =========================
        # BIT VISUALIZATION
        # =========================

        st.subheader("Bitwise Visualization")

        st.write("A:", a)
        st.write("B:", b)
        st.write("AND:", AND)
        st.write("OR:", OR)
        st.write("XOR:", XOR)

        # =========================
        # VISUAL GRID
        # =========================

        st.subheader("Binary Grid")

        cols = st.columns(max_len)

        for i in range(max_len):

            bit = AND[i]

            if bit == "1":

                cols[i].markdown(
                    "<div style='background:#00ff9f;color:black;padding:20px;text-align:center;border-radius:6px'>1</div>",
                    unsafe_allow_html=True
                )

            else:

                cols[i].markdown(
                    "<div style='background:#111;border:1px solid #00ff9f;padding:20px;text-align:center;border-radius:6px'>0</div>",
                    unsafe_allow_html=True
                )

        # =========================
        # TRUTH TABLE
        # =========================

        st.subheader("Logic Truth Table")

        truth = pd.DataFrame({
            "A": [0,0,1,1],
            "B": [0,1,0,1],
            "AND":[0,0,0,1],
            "OR":[0,1,1,1],
            "XOR":[0,1,1,0]
        })

        st.dataframe(truth, use_container_width=True, hide_index=True)
# ===============================
# TAB 4 ERROR DETECTION LAB (UPGRADED)
# ===============================

with tab4:

    st.subheader("Error Detection Laboratory")

    data = st.text_input(
        "Binary Data",
        placeholder="Example: 101101"
    )

    if data:

        # =========================
        # VALIDATION
        # =========================

        if not all(c in "01" for c in data):

            st.error("Input must contain only 0 and 1")
            st.stop()

        st.subheader("Input Data")

        st.code(data)

        # =========================
        # PARITY BIT
        # =========================

        st.subheader("Parity Detection")

        ones = data.count("1")

        if ones % 2 == 0:
            parity_type = "Even"
            parity_bit = 0
        else:
            parity_type = "Odd"
            parity_bit = 1

        st.write("Number of 1 bits:", ones)
        st.write("Parity Type:", parity_type)
        st.write("Parity Bit:", parity_bit)

        st.write("Data with parity:", data + str(parity_bit))

        # =========================
        # CRC DETECTION
        # =========================

        st.subheader("CRC Detection")

        poly = st.selectbox(
            "Generator Polynomial",
            ["1011", "1101", "10011"]
        )

        crc_code = crc(data, poly)

        transmitted = data + crc_code

        st.write("Polynomial:", poly)
        st.write("CRC Code:", crc_code)
        st.write("Transmitted Data:", transmitted)

        # =========================
        # ERROR INJECTION
        # =========================

        st.subheader("Error Injection Simulator")

        if st.button("Inject Random Error"):

            pos = random.randint(0, len(transmitted)-1)

            corrupted = list(transmitted)

            corrupted[pos] = "1" if corrupted[pos]=="0" else "0"

            corrupted = "".join(corrupted)

            st.write("Original:", transmitted)
            st.write("Corrupted:", corrupted)

        # =========================
        # BIT VISUALIZATION
        # =========================

        st.subheader("Binary Visualization")

        bits = list(data)

        cols = st.columns(len(bits))

        for i, bit in enumerate(bits):

            if bit == "1":

                cols[i].markdown(
                    "<div style='background:#00ff9f;color:black;padding:20px;text-align:center;border-radius:6px'>1</div>",
                    unsafe_allow_html=True
                )

            else:

                cols[i].markdown(
                    "<div style='background:#111;border:1px solid #00ff9f;padding:20px;text-align:center;border-radius:6px'>0</div>",
                    unsafe_allow_html=True
                )

# ===============================
# TAB 5 PACKET SIMULATOR (UPGRADED)
# ===============================

with tab5:

    st.subheader("Network Packet Error Simulator")

    data = st.text_input(
        "Binary Packet",
        placeholder="Example: 1011010101"
    )

    col1, col2 = st.columns(2)

    with col1:
        error_count = st.slider(
            "Number of Bit Errors",
            1,
            5,
            1
        )

    with col2:
        simulate = st.button("Inject Error")

    if simulate:

        # =========================
        # VALIDATION
        # =========================

        if data == "":
            st.warning("Enter packet data")
            st.stop()

        if not all(c in "01" for c in data):

            st.error("Input must be binary")
            st.stop()

        # =========================
        # ERROR INJECTION
        # =========================

        corrupted = list(data)

        positions = random.sample(
            range(len(data)),
            min(error_count, len(data))
        )

        for i in positions:

            corrupted[i] = "1" if corrupted[i] == "0" else "0"

        corrupted = "".join(corrupted)

        # =========================
        # RESULT DISPLAY
        # =========================

        st.subheader("Transmission Result")

        col1, col2 = st.columns(2)

        with col1:
            st.write("Original Packet")
            st.code(data)

        with col2:
            st.write("Corrupted Packet")
            st.code(corrupted)

        # =========================
        # ERROR REPORT
        # =========================

        st.subheader("Error Report")

        st.write("Error Positions:", positions)
        st.write("Total Errors:", len(positions))

        error_rate = len(positions) / len(data)

        st.write("Error Rate:", round(error_rate * 100, 2), "%")

        # =========================
        # PACKET VISUALIZATION
        # =========================

        st.subheader("Packet Bit Visualization")

        cols = st.columns(len(data))

        for i, bit in enumerate(corrupted):

            if i in positions:

                cols[i].markdown(
                    "<div style='background:#ff4b4b;color:white;padding:20px;text-align:center;border-radius:6px'>"
                    + bit +
                    "</div>",
                    unsafe_allow_html=True
                )

            elif bit == "1":

                cols[i].markdown(
                    "<div style='background:#00ff9f;color:black;padding:20px;text-align:center;border-radius:6px'>1</div>",
                    unsafe_allow_html=True
                )

            else:

                cols[i].markdown(
                    "<div style='background:#111;border:1px solid #00ff9f;padding:20px;text-align:center;border-radius:6px'>0</div>",
                    unsafe_allow_html=True
                )
                
# ===============================
# TAB 6 ANALYTICS (UPGRADED)
# ===============================

with tab6:

    st.subheader("Conversion Analytics Dashboard")

    if len(st.session_state.history) > 0:

        # dataframe aman
        df = pd.DataFrame(st.session_state.history)
        df["system"] = df["system"].astype(str)

        # =========================
        # KPI METRICS
        # =========================

        total = len(df)

        decimal = (df["system"] == "Decimal").sum()
        binary = (df["system"] == "Binary").sum()
        octal = (df["system"] == "Octal").sum()
        hexa = (df["system"] == "Hexadecimal").sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Conversions", total)
        col2.metric("Binary", binary)
        col3.metric("Octal", octal)
        col4.metric("Hexadecimal", hexa)

        st.divider()

        # =========================
        # CHART AREA
        # =========================

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Usage Distribution")

            fig1 = px.pie(
                df,
                names="system",
                template="plotly_dark",
                hole=0.4
            )

            st.plotly_chart(fig1, use_container_width=True)

        with col2:

            st.markdown("### Conversion Frequency")

            fig2 = px.histogram(
                df,
                x="system",
                color="system",
                template="plotly_dark",
                text_auto=True
            )

            st.plotly_chart(fig2, use_container_width=True)

        st.divider()

        # =========================
        # TREND VISUALIZATION
        # =========================

        st.markdown("### Activity Timeline")

        df["step"] = range(1, len(df)+1)

        fig3 = px.line(
            df,
            x="step",
            y=[1]*len(df),
            markers=True,
            template="plotly_dark"
        )

        fig3.update_layout(
            yaxis_visible=False,
            xaxis_title="Conversion Order",
            showlegend=False
        )

        st.plotly_chart(fig3, use_container_width=True)

        st.divider()

        # =========================
        # TABLE SUMMARY
        # =========================

        summary = df["system"].value_counts().reset_index()
        summary.columns = ["System", "Count"]

        st.markdown("### Summary Table")

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No conversion data available yet")

# ===============================
# TAB 7 GAME (UPGRADED VERSION)
# ===============================

with tab7:

    st.subheader("Number System Challenge")

    # ==========================
    # SESSION STATE INIT
    # ==========================

    if "score" not in st.session_state:
        st.session_state.score = 0

    if "streak" not in st.session_state:
        st.session_state.streak = 0

    if "game_q" not in st.session_state:
        st.session_state.game_q = None

    if "game_ans" not in st.session_state:
        st.session_state.game_ans = None

    if "game_from" not in st.session_state:
        st.session_state.game_from = None

    if "game_to" not in st.session_state:
        st.session_state.game_to = None

    if "game_decimal" not in st.session_state:
        st.session_state.game_decimal = None

    if "game_history" not in st.session_state:
        st.session_state.game_history = []

    # ==========================
    # GAME DASHBOARD
    # ==========================

    col1,col2,col3=st.columns(3)

    col1.metric("Score",st.session_state.score)
    col2.metric("Streak",st.session_state.streak)
    col3.metric("Questions Played",len(st.session_state.game_history))

    st.divider()

    # ==========================
    # DIFFICULTY
    # ==========================

    difficulty=st.selectbox(
        "Difficulty",
        ["Easy","Medium","Hard"]
    )

    if difficulty=="Easy":
        min_val,max_val=5,50
    elif difficulty=="Medium":
        min_val,max_val=20,255
    else:
        min_val,max_val=100,1024


    # ==========================
    # GENERATE QUESTION
    # ==========================

    if st.session_state.game_q is None:

        if st.button("Generate Question"):

            num=random.randint(min_val,max_val)

            systems=["Decimal","Binary","Octal","Hexadecimal"]

            from_sys=random.choice(systems)
            to_sys=random.choice(systems)

            while from_sys==to_sys:
                to_sys=random.choice(systems)

            decimal=num

            # question representation

            if from_sys=="Decimal":
                q=str(decimal)

            elif from_sys=="Binary":
                q=bin(decimal)[2:]

            elif from_sys=="Octal":
                q=oct(decimal)[2:]

            else:
                q=hex(decimal)[2:].upper()

            # answer

            if to_sys=="Decimal":
                ans=str(decimal)

            elif to_sys=="Binary":
                ans=bin(decimal)[2:]

            elif to_sys=="Octal":
                ans=oct(decimal)[2:]

            else:
                ans=hex(decimal)[2:].upper()

            st.session_state.game_q=q
            st.session_state.game_ans=ans
            st.session_state.game_from=from_sys
            st.session_state.game_to=to_sys
            st.session_state.game_decimal=decimal

            st.rerun()

    # ==========================
    # SHOW QUESTION
    # ==========================

    if st.session_state.game_q is not None:

        q=st.session_state.game_q
        ans=st.session_state.game_ans

        st.markdown(f"""
        ### Convert

        **{q} ({st.session_state.game_from})**

        → **{st.session_state.game_to}**
        """)

        user=st.text_input("Your Answer",key="game_answer_input")

        col1,col2=st.columns(2)

        # ==========================
        # SUBMIT
        # ==========================

        with col1:

            if st.button("Submit Answer"):

                correct=user.upper()==ans.upper()

                if correct:

                    st.success("Correct!")

                    st.session_state.score+=10
                    st.session_state.streak+=1

                    st.balloons()

                else:

                    st.error("Wrong Answer")
                    st.session_state.streak=0

                # save history

                st.session_state.game_history.append({
                    "question":q,
                    "from":st.session_state.game_from,
                    "to":st.session_state.game_to,
                    "answer":ans,
                    "user":user,
                    "correct":correct
                })

                # ==========================
                # EXPLANATION
                # ==========================

                st.markdown("### Explanation")

                dec=st.session_state.game_decimal

                st.write("Step 1: Convert to Decimal")

                if st.session_state.game_from!="Decimal":

                    st.write(f"{q} ({st.session_state.game_from}) = {dec} (Decimal)")

                else:

                    st.write(f"{dec} already Decimal")

                st.write("Step 2: Convert Decimal → Target")

                if st.session_state.game_to=="Binary":

                    n=dec

                    while n>0:

                        st.write(f"{n} ÷ 2 = {n//2} remainder {n%2}")
                        n//=2

                elif st.session_state.game_to=="Octal":

                    n=dec

                    while n>0:

                        st.write(f"{n} ÷ 8 = {n//8} remainder {n%8}")
                        n//=8

                elif st.session_state.game_to=="Hexadecimal":

                    n=dec

                    while n>0:

                        r=n%16
                        st.write(f"{n} ÷ 16 = {n//16} remainder {r}")
                        n//=16

                st.write("Correct Answer:",ans)

        # ==========================
        # NEXT QUESTION
        # ==========================

        with col2:

            if st.button("Next Question"):

                st.session_state.game_q=None
                st.rerun()


    # ==========================
    # GAME HISTORY
    # ==========================

    if st.session_state.game_history:

        st.subheader("Game History")

        df=pd.DataFrame(st.session_state.game_history)

        st.dataframe(df,use_container_width=True)
# ===============================
# TAB 8 3D BINARY VISUALIZATION
# ===============================

with tab8:

    st.subheader("3D Binary Visualization")

    number = st.number_input(
        "Input Decimal Number",
        min_value=0,
        max_value=4096,
        value=25
    )

    binary = bin(number)[2:]

    st.write("Binary Representation:", binary)

    bits = list(binary)

    # ===============================
    # CREATE 3D STRUCTURE
    # ===============================

    x=[]
    y=[]
    z=[]
    value=[]
    label=[]

    for i,bit in enumerate(bits):

        x.append(i)
        y.append(int(bit))
        z.append(int(bit)*3)

        value.append(int(bit))

        label.append(f"Bit {i} = {bit}")

    df = pd.DataFrame({
        "x":x,
        "y":y,
        "z":z,
        "bit":value,
        "label":label
    })

    # ===============================
    # 3D PLOT
    # ===============================

    fig = px.scatter_3d(
        df,
        x="x",
        y="y",
        z="z",
        color="bit",
        size="bit",
        hover_name="label",
        color_continuous_scale=["#1f77b4","#00ff9f"],
        title="3D Binary Bit Structure"
    )

    fig.update_traces(marker=dict(
        sizeref=2,
        sizemode='diameter',
        line=dict(width=2,color='white')
    ))

    fig.update_layout(
        template="plotly_dark",
        scene=dict(
            xaxis_title="Bit Position",
            yaxis_title="Binary Value",
            zaxis_title="Binary Depth",
            bgcolor="rgba(0,0,0,0)"
        ),
        margin=dict(l=0,r=0,b=0,t=40)
    )

    st.plotly_chart(fig,use_container_width=True)

    # ===============================
    # BIT GRID VISUALIZATION
    # ===============================

    st.subheader("Binary Bit Grid")

    cols = st.columns(len(bits))

    for i,bit in enumerate(bits):

        if bit=="1":

            cols[i].markdown(
            "<div style='background:#00ff9f;color:black;padding:20px;text-align:center;border-radius:6px'>1</div>",
            unsafe_allow_html=True
            )

        else:

            cols[i].markdown(
            "<div style='background:#111;border:1px solid #00ff9f;padding:20px;text-align:center;border-radius:6px'>0</div>",
            unsafe_allow_html=True
            )

    # ===============================
    # BINARY BREAKDOWN
    # ===============================

    st.subheader("Binary Power Breakdown")

    powers=[]
    values=[]

    for i,bit in enumerate(reversed(bits)):

        power=2**i
        powers.append(power)

        if bit=="1":
            values.append(power)
        else:
            values.append(0)

    breakdown=pd.DataFrame({
        "Power of 2":powers,
        "Contribution":values
    })

    st.dataframe(breakdown,use_container_width=True)

    st.write("Decimal Result:",sum(values))