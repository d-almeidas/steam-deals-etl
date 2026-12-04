SELECT 
    t2.name AS game_name,
    t1.*
FROM promotions AS t1
JOIN games AS t2 USING (appid)
ORDER BY t1.discount_percent DESC;

SELECT 
    t2.name AS game_name,
    t1.*
FROM promotions AS t1
JOIN games AS t2 USING (appid)
ORDER BY t1.discount_percent DESC;