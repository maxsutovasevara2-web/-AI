import streamlit as st
import numpy as np

st.set_page_config(page_title="Пневмония AI", layout="centered")
st.title("🩺 Интеллектуальный симулятор пневмонии")
st.write("""
Введите параметры пациента, и система покажет прогноз прогрессирования состояния на 5 дней.
Если не знаете точные значения — оставьте среднее.
""")

# ----------------------
# Ввод данных
# ----------------------
age = st.slider("Возраст", 18, 90, 30)
temp = st.slider("Температура (°C)", 36.0, 41.0, 38.0, 0.1)
resp = st.slider("Частота дыхания", 12, 40, 20)

pulse = st.slider(
    "Пульс (уд/мин)", 60, 140, 80,
    help="Измерьте вручную или с браслета; если не знаете, оставьте 80"
)

spo2_option = st.radio(
    "Знаете ли вы SpO₂?",
    ["Да", "Нет"]
)

if spo2_option == "Да":
    spo2 = st.slider(
        "SpO₂ (%)", 80, 100, 96,
        help="Используйте пульсоксиметр; если нет прибора, оставьте 96%"
    )
else:
    spo2 = 96
    st.info("SpO₂ установлено на среднее значение 96%, так как точные данные отсутствуют.")

dyspnea = st.radio("Одышка", ["Нет", "Да"])

# ----------------------
# Индекс воспаления
# ----------------------
dyspnea_val = 1 if dyspnea == "Да" else 0
inflammation_index = 0.3 * (temp - 37) + 0.3 * (resp / 30) + 0.2 * ((100 - spo2) / 20) + 0.2 * dyspnea_val
inflammation_index = round(max(0, inflammation_index), 2)

# ----------------------
# Симуляция на 5 дней
# ----------------------
forecast = []
idx = inflammation_index
for day in range(1, 6):
    change = np.random.uniform(-0.1, 0.1)
    idx = max(0, idx + change)
    forecast.append(round(idx, 2))

# ----------------------
# Вывод результата
# ----------------------
st.subheader("📊 Прогноз на 5 дней")
for i, val in enumerate(forecast, 1):
    if val < 0.5:
        emoji = "🟢 Стабильно"
    elif val < 1.0:
        emoji = "🟡 Возможное ухудшение"
    else:
        emoji = "🔴 Риск ухудшения"
    st.markdown(f"**День {i}: {val} — {emoji}**")

st.write("---")
st.write("💡 Этот прогноз — симуляция на основе простого ИИ. Не заменяет консультацию врача.")
