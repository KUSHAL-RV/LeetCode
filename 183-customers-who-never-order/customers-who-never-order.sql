Select Name As Customers
From Customers
Where id NOT IN (
    Select CustomerId
    From orders
)