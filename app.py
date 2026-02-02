import streamlit as st
import math
import numpy as np

st.set_page_config(page_title="Квадрат теңдеу (7–9)", page_icon="📘")

st.title("📘 Квадрат теңдеуді бірге түсінейік")
st.write("**ax² + bx + c = 0** теңдеуін қадаммен шешеміз")

st.divider()

# Көмек
with st.expander("ℹ️ Еске салу"):
    st.markdown("""
- **a ≠ 0** болса — квадрат теңдеу  
- **D = b² − 4ac**
- D > 0 → 2 түбір  
- D = 0 → 1 түбір  
- D < 0 → түбір жоқ
""")

# Енгізу
a = st.number_input("a коэффициенті", value=1)
b = st.number_input("b коэффициенті", value=0)
c = st.number_input("c коэффициенті", value=0)

if st.button("🔍 Есептейік"):
    if a == 0:
        st.error("a = 0 болса, бұл квадрат теңдеу болмайды")
    else:
        D = b*b - 4*a*c

        st.subheader("1️⃣ Дискриминант")
        st.latex("D = b^2 - 4ac")
        st.write(f"D = {b}² − 4·{a}·{c} = **{D}**")

        st.subheader("2️⃣ Қорытынды")
        if D > 0:
            x1 = (-b - math.sqrt(D)) / (2*a)
            x2 = (-b + math.sqrt(D)) / (2*a)
            st.success("✅ D > 0 → екі түбір бар")
            st.write(f"x₁ = {x1:.2f}")
            st.write(f"x₂ = {x2:.2f}")
        elif D == 0:
            x = -b / (2*a)
            st.info("ℹ️ D = 0 → бір түбір бар")
            st.write(f"x = {x:.2f}")
        else:
            st.warning("⚠️ D < 0 → нақты түбір жоқ")

        st.subheader("3️⃣ График түсінейік")
        st.write("Парабола бағыты a-ға байланысты:")
        if a > 0:
            st.write("📈 a > 0 → парабола жоғары қарай ашылады")
        else:
            st.write("📉 a < 0 → парабола төмен қарай ашылады")

        x = np.linspace(-10, 10, 200)
        y = a*x*x + b*x + c
        st.line_chart(y)

st.divider()
st.caption("👩‍🏫 Кеңес: a, b, c-ні өзгертіп, нәтиже қалай өзгеретінін салыстырыңыз.")
