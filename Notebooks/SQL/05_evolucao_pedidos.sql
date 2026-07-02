SELECT
    DATE_TRUNC('month', order_purchase_timestamp) AS mes,
    COUNT(*) AS quantidade_pedidos
FROM orders
GROUP BY mes
ORDER BY mes;
