SELECT 
    p.id AS professor_id,
    p.name AS professor_name,
    SUM(TIMESTAMPDIFF(HOUR, cs.start_time, cs.end_time)) AS total_hours
FROM professor p
JOIN subject s ON s.professor_id = p.id   
JOIN class c ON c.subject_id = s.id
JOIN class_schedule cs ON cs.class_id = c.id
GROUP BY p.id, p.name
ORDER BY total_hours DESC;
