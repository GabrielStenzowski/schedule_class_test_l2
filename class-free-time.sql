SELECT 
    r.id AS room_id,
    r.building_id,
    cs.day_of_week,
    cs.start_time,
    cs.end_time,
    'Ocupado' AS status
FROM room r
JOIN class_schedule cs ON cs.room_id = r.id
ORDER BY r.id, cs.day_of_week, cs.start_time;
