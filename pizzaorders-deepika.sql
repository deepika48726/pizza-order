CREATE DATABASE pizzaordersdb;
USE pizzaordersdb;
drop table if exists orders;

CREATE TABLE orders(
orderid varchar(20),
customername varchar(20),
pizzatype varchar(20),
quantity int
);
select * from orders;
insert into orders(orderid,customername,pizzatype,quantity)
values(1,'dia','cheese',1);

