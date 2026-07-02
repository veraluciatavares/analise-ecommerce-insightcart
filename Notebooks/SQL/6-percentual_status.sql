SELECT
    order_status,
    COUNT(*) AS quantidade,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders),
        2
    ) AS percentual
FROM orders
GROUP BY order_status;
