import pandas as pd

ocupados = pd.DataFrame([
    {"room_id": 1, "day_of_week": "Segunda", "start_time": "08:00", "end_time": "10:00"},
    {"room_id": 1, "day_of_week": "Segunda", "start_time": "14:00", "end_time": "16:00"},
    {"room_id": 2, "day_of_week": "Terça",  "start_time": "09:00", "end_time": "11:00"},
])

horarios = [
    {"start_time": "08:00", "end_time": "10:00"},
    {"start_time": "10:00", "end_time": "12:00"},
    {"start_time": "14:00", "end_time": "16:00"},
    {"start_time": "16:00", "end_time": "18:00"},
]

horarios_df = pd.DataFrame(horarios)

resultados = []
for (room_id, day), group in ocupados.groupby(["room_id", "day_of_week"]):
    for _, h in horarios_df.iterrows():
        ocupado = ((group["start_time"] == h["start_time"]) & 
                   (group["end_time"] == h["end_time"])).any()
        resultados.append({
            "room_id": room_id,
            "day_of_week": day,
            "start_time": h["start_time"],
            "end_time": h["end_time"],
            "status": "Ocupado" if ocupado else "Livre"
        })

df_resultado = pd.DataFrame(resultados)

print(df_resultado)
