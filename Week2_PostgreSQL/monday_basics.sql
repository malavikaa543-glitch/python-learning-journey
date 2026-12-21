create table departments(
	dept_id int primary key,
	dept_name varchar(30) not null unique
);

create table employers(
	employee_id int primary key,
	name varchar(30) not null,
	email varchar(30) unique,
	age int check (age>=18),
	salary numeric(10,2) check (salary>0),
	dept_id int references departments(dept_id)
);

insert into departments 
(dept_id,dept_name)
values
(1,'IT'),
(2,'HR'),
(3,'finance');

insert into employers
(employee_id,name,email,age,salary,dept_id)
values 
(123,'xelio','xelioa@gmail.com',24,240000,1),
(234,'starly','starly@gmail.com',26,260000,2),
(345,'qwerty','qwerty@gmail.com',27,270000,3);

update employers 
set salary = 350000
where employee_id = 123;

delete from employers
where employee_id = 234;

SELECT *FROM employers;
SELECT *FROM departments;

