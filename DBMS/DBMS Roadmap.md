# Database Management Systems (DBMS) & SQL Roadmap (PostgreSQL Focus)

A structured roadmap to revise **DBMS fundamentals** while practicing SQL in **PostgreSQL** for placement preparation.

---

## 1. Fundamentals of DBMS

Lessons: [What is DBMS](Introduction/1.%20What%20is%20DBMS.md) · [Data Abstraction](Introduction/5.%20Data%20Abstraction.md) · [Important Terms](Introduction/6.%20Important%20Terms.md) · [What is RDBMS](RDBMS/1.%20What%20is%20RDBMS.md) · [Keys in Relational Model](RDBMS/5.%20Keys%20in%20Relational%20Model.md) · [Integrity Constraints](RDBMS/6.%20Integrity%20Constraints.md)

- **What is DBMS?**
- **Types of DBMS**
  - Hierarchical
  - Network
  - Relational (RDBMS)
  - NoSQL
- **DBMS vs RDBMS**
- **Schemas & Instances**
- **Keys in DBMS**
  - Primary Key
  - Candidate Key
  - Alternate Key
  - Foreign Key
  - Composite Key
  - Super Key
- **Constraints**
  - NOT NULL
  - UNIQUE
  - DEFAULT
  - CHECK
  - PRIMARY KEY, FOREIGN KEY

---

## 2. ER Model (Entity-Relationship Model)

Lessons: [Introduction to ER Model](RDBMS/2.%20Introduction%20to%20ER%20Model.md) · [How to draw an ER Diagram](RDBMS/3.%20How%20to%20draw%20an%20ER%20Diagram.md) · [Mapping ER to Tables](RDBMS/7.%20Mapping%20ER%20to%20Tables.md)

- **Entities, Attributes, Relationships**
- **Types of Attributes**
  - Simple, Composite, Derived, Multivalued
- **Types of Relationships**
  - One-to-One
  - One-to-Many
  - Many-to-Many
- **Mapping ER to Relational Model**

---

## 3. Relational Model

Lessons: [Introduction to Relational Model](RDBMS/4.%20Introduction%20to%20Relational%20Model.md) · [Relational Algebra](RDBMS/8.%20Relational%20Algebra.md)

- **Relation Schema & Relation Instance**
- **Degree & Cardinality**
- **Tuples vs Attributes**
- **Relational Algebra**
  - Selection (σ)
  - Projection (π)
  - Union, Set Difference, Intersection
  - Cartesian Product
  - Join Operations (Theta Join, Natural Join, Outer Join)

---

## 4. Normalization

Lessons: [Features of Good Design](RDBMS%20Design/1.%20Features%20of%20Good%20Design.md) · [Functional Dependencies and Types](RDBMS%20Design/2.%20Functional%20Dependencies%20and%20Types.md) · [Attribute Closure and Candidate Keys](RDBMS%20Design/2a.%20Attribute%20Closure%20and%20Candidate%20Keys.md) · [Introduction to Decomposition](RDBMS%20Design/3.%20Introduction%20to%20Decomposition.md) · [Understand Normalisation](RDBMS%20Design/4.%20Understand%20Normalisation.md) · [First Normal Form (1NF)](RDBMS%20Design/5.%20First%20Normal%20Form%20%281NF%29.md) · [Second Normal Form (2NF)](RDBMS%20Design/6.%20Second%20Normal%20Form%20%282NF%29.md) · [Third Normal Form (3NF)](RDBMS%20Design/7.%20Third%20Normal%20Form%20%283NF%29.md) · [Boyce-Codd Normal Form (BCNF)](RDBMS%20Design/8.%20Boyce-Codd%20Normal%20Form%20%28BCNF%29.md) · [Fourth and Fifth Normal Form](RDBMS%20Design/9.%20Fourth%20and%20Fifth%20Normal%20Form.md) · [Denormalization](RDBMS%20Design/10.%20Denormalization.md)

- **Functional Dependencies (FDs)**
- **Closure of Attributes**
- **Types of Normal Forms**
  - 1NF
  - 2NF
  - 3NF
  - BCNF
  - 4NF, 5NF
- **Denormalization (When & Why?)**

---

## 5. Transaction Management

Lessons: [What is a transaction](ACID%20Properties/1.%20What%20is%20a%20transaction.md) · [Isolation](ACID%20Properties/4.%20Isolation.md) · [Durability](ACID%20Properties/5.%20Durability.md) · [Complete Overview](ACID%20Properties/6.%20Complete%20Overview.md) · [Serializability](Transaction%20Processing/3.%20Serializability.md) · [Problems in Concurrency Control](Transaction%20Processing/5.%20Problems%20in%20Concurrency%20Control.md) · [Locking Protocols](Transaction%20Processing/6.%20Locking%20Protocols.md) · [Deadlocks](Transaction%20Processing/7.%20Deadlocks.md) · [MVCC and Snapshot Isolation](Transaction%20Processing/9.%20MVCC%20and%20Snapshot%20Isolation.md) · [WAL and Crash Recovery](Transaction%20Processing/10.%20WAL%20and%20Crash%20Recovery.md)

- **ACID Properties**
- **States of a Transaction**
- **Concurrency Control**
  - Locking (Shared, Exclusive)
  - Two-Phase Locking (2PL)
  - Deadlocks (Prevention, Detection, Recovery)
- **Isolation Levels**
  - Read Uncommitted
  - Read Committed
  - Repeatable Read
  - Serializable
- **Write-Ahead Logging (WAL) in PostgreSQL**

---

## 6. Indexing & Query Optimization

Lessons: [SQL Indexes](SQL/8.%20SQL%20Indexes.md) · [File Organization and Indexes](Indexing%20and%20Query%20Optimization/1.%20File%20Organization%20and%20Indexes.md) · [B-Trees and B+ Trees](Indexing%20and%20Query%20Optimization/2.%20B-Trees%20and%20B%2B%20Trees.md) · [Hash and Special Indexes](Indexing%20and%20Query%20Optimization/3.%20Hash%20and%20Special%20Indexes.md) · [Query Processing and EXPLAIN](Indexing%20and%20Query%20Optimization/4.%20Query%20Processing%20and%20EXPLAIN.md)

- **What is Indexing?**
- **Types of Indexes**
  - Primary, Secondary
  - Clustered, Non-clustered
  - B-Tree Index (PostgreSQL Default)
  - Hash Index
  - GIN/ GiST Index (Full-text search in PostgreSQL)
- **Cost-based Query Optimization**
- **EXPLAIN & EXPLAIN ANALYZE in PostgreSQL**

---

## 7. SQL (with PostgreSQL Focus)

Lessons: [Introduction to SQL](SQL/1.%20Introduction%20to%20SQL.md) · [SQL Datatypes](SQL/2.%20SQL%20Datatypes.md) · [Basic SQL Commands](SQL/3.%20Basic%20SQL%20Commands.md) · [Other SQL Commands](SQL/4.%20Other%20SQL%20Commands.md) · [Aggregate Functions](SQL/5.%20Aggregate%20Functions.md) · [SQL Joins](SQL/6.%20SQL%20Joins.md) · [SQL Subqueries](SQL/9.%20SQL%20Subqueries.md) · [Window Functions](SQL/11.%20Window%20Functions.md) · [Common Table Expressions](SQL/12.%20Common%20Table%20Expressions.md)


### **Basics**
- CREATE, DROP, ALTER
- INSERT, UPDATE, DELETE
- SELECT with WHERE, ORDER BY, LIMIT, OFFSET

### **Joins**
- INNER JOIN
- LEFT JOIN
- RIGHT JOIN
- FULL OUTER JOIN
- SELF JOIN
- CROSS JOIN

### **Aggregation & Grouping**
- GROUP BY, HAVING
- Aggregate functions: COUNT, SUM, AVG, MIN, MAX
- Window functions: ROW_NUMBER(), RANK(), DENSE_RANK(), PARTITION BY

### **Advanced SQL in PostgreSQL**
- Subqueries (Scalar, Correlated, EXISTS/NOT EXISTS)
- Common Table Expressions (CTEs) with `WITH`
- Recursive CTEs
- JSON & JSONB operations
- Array data types
- UPSERT with `ON CONFLICT`
- PostgreSQL-specific operators (`->`, `->>`, `#>>`, `@>`, `<@`)

---

## 8. Views & Stored Procedures

Lessons: [SQL Views](SQL/7.%20SQL%20Views.md) · [SQL Stored Procedures](SQL/10.%20SQL%20Stored%20Procedures.md) · [Triggers](SQL/13.%20Triggers.md)

- **Views**
  - CREATE VIEW
  - Materialized Views (PostgreSQL Feature)
- **Functions**
  - User-defined functions
  - PL/pgSQL basics
- **Stored Procedures vs Functions**
- **Triggers**
  - BEFORE, AFTER, INSTEAD OF
  - Row-level vs Statement-level

---

## 9. Security in PostgreSQL

Lessons: [Users Roles and Privileges](SQL/14.%20Users%20Roles%20and%20Privileges.md)

- **Users & Roles**
- **GRANT & REVOKE**
- **Row-Level Security (RLS)**
- **Authentication methods**

---

## 10. Distributed Databases & Scaling

Lessons: [Replication Partitioning and Sharding](Scaling%20and%20NoSQL/1.%20Replication%20Partitioning%20and%20Sharding.md) · [CAP Theorem and Consistency Models](Scaling%20and%20NoSQL/2.%20CAP%20Theorem%20and%20Consistency%20Models.md) · [SQL vs NoSQL](Scaling%20and%20NoSQL/3.%20SQL%20vs%20NoSQL.md)

- **Sharding**
- **Replication**
  - Primary and Replica
  - Streaming Replication in PostgreSQL
- **Partitioning**
  - Range Partitioning
  - List Partitioning
  - Hash Partitioning
- **CAP Theorem in Databases**
- **Consistency Models**

---

## 11. Real-World PostgreSQL Features

Lessons: [Hash and Special Indexes](Indexing%20and%20Query%20Optimization/3.%20Hash%20and%20Special%20Indexes.md) · [Query Processing and EXPLAIN](Indexing%20and%20Query%20Optimization/4.%20Query%20Processing%20and%20EXPLAIN.md)

- **Full-Text Search**
- **Extensions in PostgreSQL**
  - `pg_trgm` (fuzzy search)
  - `PostGIS` (geospatial data)
- **Parallel Queries**
- **Foreign Data Wrappers (FDW)**

---

## 12. Practice Section

Lessons: [SQL Interview Queries](SQL/15.%20SQL%20Interview%20Queries.md) · [SQL Cheat Sheet](SQL/16.%20SQL%20Cheat%20Sheet.md) · [SQL Practice Problems](SQL/README.md)

- **LeetCode Database Questions**
- **HackerRank SQL Challenges**
- **PostgreSQL Hands-on**
  - Build a sample DB (e.g., Employee Management / E-commerce)
  - Write complex queries
  - Optimize with indexes
  - Try recursive queries & JSON operations

---

[Subject index](README.md)
