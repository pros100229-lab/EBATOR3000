SELECT 
    o.id AS order_id,
    o.order_number,
    c.name AS customer_name,
    o.order_date,
    ROUND(SUM(oi.quantity * oi.price), 2) AS products_total,
    ROUND(SUM(m.price * s.quantity * oi.quantity), 2) AS materials_total,
    ROUND(
        SUM(oi.quantity * oi.price) + 
        SUM(m.price * s.quantity * oi.quantity), 
        2
    ) AS full_order_cost
FROM Orders o
JOIN Customers c ON o.customer_id = c.id
JOIN OrderItems oi ON o.id = oi.order_id
LEFT JOIN Products p ON oi.product_id = p.id
LEFT JOIN Specification s ON p.id = s.product_id
LEFT JOIN Materials m ON s.material_id = m.id
GROUP BY o.id, o.order_number, c.name, o.order_date
ORDER BY o.id;