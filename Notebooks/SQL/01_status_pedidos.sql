SELECT 
    order_status,
    COUNT(*) AS quantidade_pedidos,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders),
        2
    ) AS percentual
FROM public.orders
GROUP BY order_status
ORDER BY quantidade_pedidos DESC;