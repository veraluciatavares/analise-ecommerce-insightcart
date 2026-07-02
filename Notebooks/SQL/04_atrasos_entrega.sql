SELECT
    CASE
        WHEN order_delivered_customer_date <= order_estimated_delivery_date
        THEN 'No prazo'
        ELSE 'Atrasado'
    END AS status_entrega,

    COUNT(*) AS quantidade,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) 
         FROM orders 
         WHERE order_status='delivered'),
        2
    ) AS percentual

FROM orders

WHERE order_status='delivered'

GROUP BY status_entrega;
