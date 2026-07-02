SELECT
    ROUND(
        AVG(
            EXTRACT(
                DAY FROM 
                (order_delivered_customer_date - order_purchase_timestamp)
            )
        ),
        2
    ) AS media_dias_entrega
FROM orders
WHERE order_status = 'delivered';
