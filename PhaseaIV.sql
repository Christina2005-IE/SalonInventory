create database if not exists storageroom;
use storageroom;

drop table if exists Stock_Transactions;
drop table if exists Products;
drop table if exists Warehouses;
drop table if exists Shops;
drop table if exists Categories;

create table Categories (
	category_id int auto_increment primary key,
    category_label varchar(100) not null unique, 
    details varchar(255)
);

create table Shops (
	shop_id int auto_increment primary key, 
    shop_label varchar(150) not null,
    email varchar(150) not null unique,
    phone varchar (25),
    created_at timestamp default current_timestamp
);
create table Warehouses (
	warehouse_id int auto_increment primary key,
    warehouse_label varchar(100) not null unique,
    warehouse_location varchar (255),
    capacity int not null default 1000,
    
    constraint warehouse_capacity_check
		check (capacity>=0)
);

create table Products(
	product_id int auto_increment primary key,
    sku varchar(30) not null unique, 
    product_label varchar(150) not null,
    category_id int not null,
    shop_id int not null,
    warehouse_id int not null, 
    unit_price decimal(10,2) not null, 
    quantity_stock int not null default 0,
    reorder_level int not null default 10,
    
    constraint productcat
		foreign key (category_id)
        references Categories(category_id),
	constraint productshop
		foreign key (shop_id)
        references Shops(shop_id),
	constraint productwarehouse
		foreign key (warehouse_id)
        references Warehouses(warehouse_id),
	constraint productprice
		check (unit_price >=0),
	constraint productquantity
		check (quantity_stock >=0),
	constraint productreorder
		check (reorder_level >= 0)
);

create table Stock_Transactions (
	transaction_id int auto_increment primary key,
    product_id int not null,
    
    transaction_type enum(
		'Received',
        'Removed',
        'Damaged',
        'Adjustment'
	) not null,
    quantity_change int not null,
    tdate timestamp default current_timestamp,
    reason varchar(255),
        
	constraint transactionquantity
		check(
			(transaction_type= 'Received'
				and quantity_change > 0 )
			or 
			(transaction_type in ('Removed', 'Damaged')
				and quantity_change <0)
			or 
			(transaction_type = 'Adjustment'
				and quantity_change <> 0)
		),
	constraint transactionproduct
		foreign key(product_id)
        references Products(product_id)
);

create index index_products_category
on Products(category_id);
create index index_products_warehouse
on Products(warehouse_id);
create index index_products_shop
on Products(shop_id);
create index index_tdate_products
on Stock_Transactions(product_id, tdate);

insert into Categories(category_label, details)
values
('Color', 'hair dye and foil etc.'),
('Wash', 'hair conditioner and shampoo etc.'),
('Enhancements', 'mousse and oils etc.'),
('Equipment', 'blow dryer and scissors etc.'),
('Other', 'business cards and papers etc.');

insert into Shops(shop_label, email, phone)
values 
('RainbowMagic', 'contact@rainbowmagic.com', '111-222-3333'),
('CleanFreak', 'contact@cleanfreak.com', '222-333-4444'),
('WonderHair', 'contact@wonderhair.com', '333-444-5555'),
('UtilityHair', 'contact@utilityhair.com', '444-555-6666'),
('RegularStore', 'contact@regularstore.com', '555-666-7777');

insert into Warehouses(warehouse_label, warehouse_location, capacity)
values
('Main', 'Atlanta, GA', 200),
('North', 'Marietta, GA', 1000),
('South', 'College Park, GA', 500);

insert into Products
	(sku, product_label, category_id, shop_id, warehouse_id, unit_price, 
    quantity_stock, reorder_level)
values 
('COLOR001', 'Red Hair Dye', 1, 1, 1, 24.99, 45, 10), 
('COLOR002', 'Blue Hair Dye', 1, 1, 1, 24.99, 40, 10),
('COLOR003', 'Brown Hair Dye', 1, 4, 2, 10.99, 12, 4),
('COLOR004', 'Bleach', 1, 4, 2, 5.99, 100, 45),

('WASH001', 'Shampoo', 2, 2, 2, 8.99, 200, 100),
('WASH002', 'Conditioner', 2, 2, 2, 10.99, 200, 100),
('WASH003', 'Premium Bubbly Conditioner', 2, 3, 1, 20, 50, 10),

('ENHANCEMENTS001', 'Oil', 3, 3, 1, 20.99, 50, 5),
('ENHANCEMENTS002', 'Frizzy Smooth', 3, 3, 1, 10.99, 30, 25),
('ENHANCEMENTS003', 'Heat Protectant', 2, 4, 2, 10.99, 90, 50),

('EQUIPMENT001', 'Hair Dryer', 4, 4, 3, 50.99, 20, 5),
('EQUIPMENT002', 'Straightener', 4, 4, 3, 60.99, 10, 5),
('EQUIPMENT003', 'Scissors', 4, 4, 3, 10.99, 30, 10),
('EQUIPMENT004', 'Comb', 4, 4, 3, 5.99, 70, 30),

('OTHER001', 'Paper', 5, 5, 2, 2.99, 500, 250),
('OTHER002', 'Business Cards', 5, 5, 1, 2.99, 100, 25),
('OTHER003', 'Candy', 5, 5, 1, 1.99, 150, 10);

Insert into Stock_Transactions
	(product_id, transaction_type, quantity_change, tdate, reason)
values
(1, 'Received', 20, '2026-11-01 09:00:00', 'New'),
(1, 'Damaged', -10, '2026-11-06 10:30:00', 'Damaged package'),
(1, 'Removed', -5, '2026-11-01 09:30:00', 'Used for Service'),

(2, 'Received', 15, '2026-11-01 12:30:00', 'New'),
(2, 'Damaged', -3, '2026-11-02 10:30:00', 'Damaged package'),

(3, 'Received', 10, '2026-11-15 14:30:00', 'Restock'),
(3, 'Removed', -3, '2026-11-05 11:30:00', 'Missing'),

(5, 'Received', 5, '2026-11-12 12:00:00', 'New'),
(5, 'Removed', -1, '2026-11-02 07:30:00', 'Used for Service'),

(8, 'Received', 10, '2026-11-03 02:00:00', 'New'),
(8, 'Damaged', -1, '2026-11-02 08:00:00', 'Damaged package'),

(11, 'Received', 15, '2026-11-01 14:30:00', 'New'),
(11, 'Damaged', -10, '2026-11-04 11:30:00', 'Damaged package'),

(14, 'Received', 15, '2026-11-13 01:00:00', 'New'),
(14, 'Removed', -3, '2026-11-11 10:00:00', 'Used for Service');

set @search_term = '';
set @selected_category = 0;
set @selected_warehouse = 0;

select 
	p.product_id,
    p.sku,
    p.product_label,
    c.category_label, 
    s.shop_label as shop,
    w.warehouse_label,
    p.unit_price,
    p.quantity_stock, 
    p.reorder_level
from Products p
JOIN Categories c
	on p.category_id = c.category_id
join Shops s
	on p.shop_id = s.shop_id
join Warehouses w
	on p.warehouse_id = w.warehouse_id
where
	(p.product_label LIKE concat('%', @search_term, '%')
    or p.sku like concat('%', @search_term, '%'))
    and (@selected_category = 0
		or p.category_id = @selected_category)
	and (@selected_warehouse = 0
		or p.warehouse_id = @selected_warehouse)
order by p.product_label;

set @selected_product=1;
set @start_date = '2026-11-01';
set @end_date = '2026-11-30';

select t.transaction_id,
p.sku,
p.product_label,
c.category_label,
s.shop_label as shop,
t.transaction_type,
t.quantity_change,
t.tdate,
t.reason
from Stock_Transactions t
join Products p
	on t.product_id = p.product_id
join Categories c
	on p.category_id = c.category_id
join Shops s
	on p.shop_id = s.shop_id
where
	(@selected_product = 0
    or p.product_id = @selected_product)
    and date(t.tdate)>= @start_date
    and date(t.tdate) <= @end_date
order by t.tdate desc;

select 
	w.warehouse_label,
    c.category_label,
    s.shop_label AS shop,
    count(p.product_id) as number_of_products,
    sum(p.quantity_stock) as total_units, 
    sum(p.quantity_stock * p.unit_price) as total_value
from Products p
join Warehouses w
	on p.warehouse_id = w.warehouse_id
join Categories c
	on p.category_id = c.category_id
join Shops s 
	on p.shop_id = s.shop_id
group by 
	w.warehouse_id,
    w.warehouse_label,
	c.category_id,
    c.category_label,
    s.shop_id,
    s.shop_label
order by total_value desc;

select c.category_label, t.transaction_type, count(t.transaction_id) as 
	number_of_transactions, sum(abs(t.quantity_change)) as total_units_affected
from Stock_Transactions t
join Products p 
	on t.product_id = p.product_id
join Categories c 
	on p.category_id = c.category_id
group by c.category_label, t.transaction_type
order by c.category_label, total_units_affected DESC;

select 
	p.sku,
    p.product_label,
    c.category_label,
    p.quantity_stock,
    p.reorder_level
from Products p
join Categories c
	on p.category_id = c.category_id
where p.quantity_stock <= p.reorder_level
order by p.quantity_stock asc;

select * from Categories;
Select * from Shops;
select * from Warehouses;
select * from Products;
select * from Stock_Transactions;
