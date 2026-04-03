import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="Obesity Risk Checker",
    page_icon="🩺",
    layout="wide"
)


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    if height_m <= 0:
        return 0
    return weight_kg / (height_m ** 2)


def bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def estimate_risk(bmi: float, activity: str) -> str:
    if bmi < 18.5:
        risk_score = 1
    elif bmi < 25:
        risk_score = 0
    elif bmi < 30:
        risk_score = 1
    else:
        risk_score = 2

    activity_adjust = {
        "Rendah": 1,
        "Sedang": 0,
        "Tinggi": -1,
    }
    risk_score += activity_adjust.get(activity, 0)
    risk_score = max(0, min(2, risk_score))

    return {0: "Low", 1: "Medium", 2: "High"}[risk_score]


def risk_color(risk: str) -> str:
    return {
        "Low": "#16a34a",
        "Medium": "#f59e0b",
        "High": "#dc2626",
    }.get(risk, "#6b7280")


def category_color(category: str) -> str:
    return {
        "Underweight": "#3b82f6",
        "Normal": "#16a34a",
        "Overweight": "#f59e0b",
        "Obese": "#dc2626",
    }.get(category, "#6b7280")


def short_explanation(category: str) -> str:
    if category == "Obese":
        return "BMI menunjukkan obesitas. Risiko kesehatan metabolik cenderung meningkat, terutama bila aktivitas fisik rendah."
    if category == "Overweight":
        return "BMI berada di atas rentang normal. Ini sinyal untuk mulai perbaikan pola makan dan rutin bergerak."
    if category == "Normal":
        return "BMI berada dalam rentang normal. Pertahankan kebiasaan sehat agar risiko tetap rendah."
    return "BMI di bawah rentang normal. Tetap perlu perhatian agar asupan nutrisi dan massa tubuh lebih seimbang."


def recommendation(category: str, activity: str) -> str:
    if category == "Obese":
        return (
            "• Fokus defisit kalori moderat (makan lebih terukur, kurangi minuman manis)\n"
            "• Olahraga 150–300 menit/minggu (jalan cepat, sepeda, renang)\n"
            "• Tambahkan latihan kekuatan 2–3x/minggu\n"
            "• Konsultasi tenaga kesehatan bila ada komorbid"
        )
    if category == "Overweight":
        return (
            "• Perbanyak protein, sayur, dan serat; kurangi snack ultra-proses\n"
            "• Target 8.000–10.000 langkah/hari\n"
            "• Latihan kardio + kekuatan secara konsisten"
        )
    if category == "Normal":
        base = (
            "• Pertahankan pola makan seimbang (protein, serat, hidrasi cukup)\n"
            "• Jaga rutinitas olahraga 3–5x/minggu"
        )
        if activity == "Rendah":
            base += "\n• Naikkan aktivitas harian bertahap (jalan 20–30 menit/hari)"
        return base
    return (
        "• Tingkatkan asupan kalori berkualitas (protein, karbo kompleks, lemak sehat)\n"
        "• Latihan kekuatan untuk membangun massa otot\n"
        "• Pantau progres berat badan secara bertahap"
    )


st.markdown(
    """
<style>
.main-title {
    font-size: 2rem;
    font-weight: 700;
    margin-bottom: 0.2rem;
}
.sub-title {
    color: #6b7280;
    margin-bottom: 1.2rem;
}
.card {
    padding: 1rem 1.1rem;
    border-radius: 14px;
    background: #0f172a08;
    border: 1px solid #e5e7eb;
}
.badge {
    display: inline-block;
    padding: 0.28rem 0.7rem;
    border-radius: 999px;
    color: white;
    font-weight: 600;
    font-size: 0.84rem;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🩺 Obesity Risk Checker</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Aplikasi sederhana untuk cek BMI, kategori WHO, dan estimasi risiko.</div>',
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([1, 1.25], gap="large")

with left_col:
    st.markdown("### Input Data")
    with st.form("bmi_form"):
        gender = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
        age = st.number_input("Umur", min_value=5, max_value=100, value=25, step=1)
        height_cm = st.number_input("Tinggi Badan (cm)", min_value=80.0, max_value=250.0, value=170.0, step=0.1)
        weight_kg = st.number_input("Berat Badan (kg)", min_value=20.0, max_value=300.0, value=70.0, step=0.1)
        activity = st.selectbox("Aktivitas Fisik", ["Rendah", "Sedang", "Tinggi"])

        submitted = st.form_submit_button("Analisis Sekarang", use_container_width=True)

with right_col:
    st.markdown("### Hasil Analisis")
    if submitted:
        bmi = calculate_bmi(weight_kg, height_cm)
        category = bmi_category(bmi)
        risk = estimate_risk(bmi, activity)

        cat_color = category_color(category)
        risk_col = risk_color(risk)

        metric1, metric2, metric3 = st.columns(3)
        metric1.metric("BMI", f"{bmi:.1f}")
        metric2.markdown(
            f'<div class="card">Kategori<br><span class="badge" style="background:{cat_color};">{category}</span></div>',
            unsafe_allow_html=True,
        )
        metric3.markdown(
            f'<div class="card">Risiko<br><span class="badge" style="background:{risk_col};">{risk}</span></div>',
            unsafe_allow_html=True,
        )

        st.write("")
        st.progress(min(int((bmi / 40) * 100), 100), text=f"BMI Scale Indicator: {bmi:.1f}/40")

        st.markdown("#### Penjelasan Singkat")
        st.info(short_explanation(category))

        st.markdown("#### Rekomendasi")
        st.success(recommendation(category, activity))

        st.markdown("#### Grafik Posisi BMI")
        chart_df = pd.DataFrame(
            {
                "range": ["Underweight", "Normal", "Overweight", "Obese"],
                "start": [0, 18.5, 25, 30],
                "end": [18.5, 25, 30, 40],
                "color": ["#3b82f6", "#16a34a", "#f59e0b", "#dc2626"],
            }
        )

        base = alt.Chart(chart_df).mark_bar(size=32).encode(
            x=alt.X("start:Q", title="BMI", scale=alt.Scale(domain=[0, 40])),
            x2="end:Q",
            y=alt.value(25),
            color=alt.Color("range:N", legend=alt.Legend(title="Kategori WHO")),
            tooltip=["range:N", "start:Q", "end:Q"],
        )

        marker_df = pd.DataFrame({"bmi": [bmi], "y": [25]})
        marker = alt.Chart(marker_df).mark_point(size=230, filled=True, color="black").encode(
            x="bmi:Q",
            y="y:Q",
            tooltip=[alt.Tooltip("bmi:Q", format=".1f")],
        )

        st.altair_chart((base + marker).properties(height=90), use_container_width=True)
        st.caption(f"Data input: {gender}, {age} tahun, aktivitas {activity}.")
    else:
        st.markdown(
            '<div class="card">Isi form di sebelah kiri lalu klik <b>Analisis Sekarang</b> untuk melihat hasil.</div>',
            unsafe_allow_html=True,
        )
