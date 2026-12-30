-- Sample database for the SQL lessons (PostgreSQL)
-- Load it with:  psql -d yourdb -f company.sql

DROP TABLE IF EXISTS works_on, projects, employees, departments CASCADE;

CREATE TABLE departments (
    id    INT PRIMARY KEY,
    name  VARCHAR(30) NOT NULL UNIQUE,
    city  VARCHAR(30) NOT NULL
);

CREATE TABLE employees (
    id          INT PRIMARY KEY,
    name        VARCHAR(50) NOT NULL,
    dept_id     INT REFERENCES departments(id),
    manager_id  INT REFERENCES employees(id),
    salary      NUMERIC(10) NOT NULL CHECK (salary > 0),     -- whole rupees
    hired       DATE NOT NULL,
    email       VARCHAR(80) UNIQUE
);

CREATE TABLE projects (
    id      INT PRIMARY KEY,
    name    VARCHAR(40) NOT NULL,
    budget  NUMERIC(12) NOT NULL
);

CREATE TABLE works_on (
    emp_id      INT REFERENCES employees(id),
    project_id  INT REFERENCES projects(id),
    hours       INT NOT NULL,
    PRIMARY KEY (emp_id, project_id)
);

INSERT INTO departments VALUES
    (1, 'Engineering', 'Bengaluru'),
    (2, 'Sales',       'Mumbai'),
    (3, 'HR',          'Pune'),
    (4, 'Research',    'Delhi');            -- nobody works here yet

INSERT INTO employees VALUES
    (1, 'Asha',  1,    NULL, 120000, '2019-04-01', 'asha@corp.in'),
    (2, 'Ben',   1,    1,     90000, '2021-07-15', 'ben@corp.in'),
    (3, 'Kiran', 1,    1,     90000, '2022-01-10', 'kiran@corp.in'),
    (4, 'Meera', 2,    1,     70000, '2020-03-20', 'meera@corp.in'),
    (5, 'Ravi',  2,    4,     50000, '2023-06-01', 'ravi@corp.in'),
    (6, 'Zoya',  2,    4,     60000, '2021-11-11', 'zoya@corp.in'),
    (7, 'Farid', 3,    1,     55000, '2022-09-05', 'farid@corp.in'),
    (8, 'Tara',  NULL, 1,     45000, '2024-02-01', NULL);          -- no department, no email yet

INSERT INTO projects VALUES
    (1, 'Website',    300000),
    (2, 'Mobile App', 500000),
    (3, 'Audit',       80000);

INSERT INTO works_on VALUES
    (1, 1, 10), (2, 1, 30), (2, 2, 10), (3, 2, 40), (4, 1, 5), (7, 3, 20);
