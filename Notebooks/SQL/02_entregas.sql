SELECT
    CASE
        WHEN order_status = 'delivered'
        THEN 'Entregues'
        ELSE 'Não entregues'
    END AS categoria,
    COUNT(*) AS total
FROM public.orders
GROUP BY categoria;
