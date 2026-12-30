# Database Management Systems

From the first table to transactions, indexes and distributed databases. Every lesson starts with a problem, works through an example with real data, and ends with the questions interviewers ask.

The examples use **PostgreSQL**. Where MySQL or Oracle behave differently, it is mentioned. Query results, error messages and measurements come from a real database.

**New to the subject?** Read the sections in order. **Short on time?** Start with the lessons marked ⭐, which come up most often in interviews. If you have only one evening: [joins](SQL/6.%20SQL%20Joins.md), [interview queries](SQL/15.%20SQL%20Interview%20Queries.md), [normalization](RDBMS%20Design/4.%20Understand%20Normalisation.md), [ACID](ACID%20Properties/6.%20Complete%20Overview.md) and [indexes](SQL/8.%20SQL%20Indexes.md).

![The main parts of a DBMS and the way of a query](Introduction/diagrams/dbms-components.svg)

---

## Lessons

### 1. Introduction

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is DBMS](Introduction/1.%20What%20is%20DBMS.md) ⭐ | Say what a DBMS solves that files can't, and name the data models |
| 2 | [DBA and Functions](Introduction/2.%20DBA%20and%20Functions.md) | Explain the tasks of a DBA and the kinds of backups |
| 3 | [DBMS Architecture](Introduction/3.%20DBMS%20Architecture.md) ⭐ | Compare two and three tiers |
| 4 | [Database Languages](Introduction/4.%20Database%20Languages.md) ⭐ | Sort commands into DDL, DML, DQL, DCL and TCL |
| 5 | [Data Abstraction](Introduction/5.%20Data%20Abstraction.md) ⭐ | Explain the three levels and data independence |
| 6 | [Important Terms](Introduction/6.%20Important%20Terms.md) | Tell schema and instance apart; read the data dictionary |

### 2. RDBMS

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is RDBMS](RDBMS/1.%20What%20is%20RDBMS.md) ⭐ | Explain how tables are connected and stored in pages |
| 2 | [Introduction to ER Model](RDBMS/2.%20Introduction%20to%20ER%20Model.md) ⭐ | Use entities, attributes, cardinality and participation |
| 3 | [How to draw an ER Diagram](RDBMS/3.%20How%20to%20draw%20an%20ER%20Diagram.md) ⭐ | Turn a text into an ER diagram in six steps |
| 4 | [Introduction to Relational Model](RDBMS/4.%20Introduction%20to%20Relational%20Model.md) | Name the parts of a relation and how SQL differs from the theory |
| 5 | [Keys in Relational Model](RDBMS/5.%20Keys%20in%20Relational%20Model.md) ⭐ | Tell all kinds of keys apart and count super keys |
| 6 | [Integrity Constraints](RDBMS/6.%20Integrity%20Constraints.md) ⭐ | Protect data with constraints and choose `ON DELETE` |
| 7 | [Mapping ER to Tables](RDBMS/7.%20Mapping%20ER%20to%20Tables.md) ⭐ | Turn an ER diagram into tables and count them |
| 8 | [Relational Algebra](RDBMS/8.%20Relational%20Algebra.md) | Write queries with σ, π, ⋈ and ÷ |

### 3. SQL

The result tables are real output. Load the [sample database](SQL/company.sql) to try the queries yourself, then solve the [practice problems](SQL/README.md).

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Introduction to SQL](SQL/1.%20Introduction%20to%20SQL.md) ⭐ | Explain the real order in which a query is evaluated |
| 2 | [SQL Datatypes](SQL/2.%20SQL%20Datatypes.md) | Choose the right type, especially for money and time |
| 3 | [Basic SQL Commands](SQL/3.%20Basic%20SQL%20Commands.md) ⭐ | Create tables; insert, update, delete and upsert safely |
| 4 | [Other SQL Commands](SQL/4.%20Other%20SQL%20Commands.md) ⭐ | Filter, sort, combine results, and master `NULL` |
| 5 | [Aggregate Functions](SQL/5.%20Aggregate%20Functions.md) ⭐ | Group rows; tell `WHERE` and `HAVING` apart |
| 6 | [SQL Joins](SQL/6.%20SQL%20Joins.md) ⭐ | Use every join and avoid the classic mistakes |
| 7 | [SQL Views](SQL/7.%20SQL%20Views.md) | Use views and materialized views |
| 8 | [SQL Indexes](SQL/8.%20SQL%20Indexes.md) ⭐ | Say when an index helps and when it doesn't |
| 9 | [SQL Subqueries](SQL/9.%20SQL%20Subqueries.md) ⭐ | Use scalar, list, table and correlated subqueries |
| 10 | [SQL Stored Procedures](SQL/10.%20SQL%20Stored%20Procedures.md) | Write functions and procedures in PL/pgSQL |
| 11 | [Window Functions](SQL/11.%20Window%20Functions.md) ⭐ | Rank, compare neighbours, and find the top N per group |
| 12 | [Common Table Expressions](SQL/12.%20Common%20Table%20Expressions.md) ⭐ | Write queries step by step and follow hierarchies |
| 13 | [Triggers](SQL/13.%20Triggers.md) | Write triggers and know when not to |
| 14 | [Users Roles and Privileges](SQL/14.%20Users%20Roles%20and%20Privileges.md) | Give rights and prevent SQL injection |
| 15 | [SQL Interview Queries](SQL/15.%20SQL%20Interview%20Queries.md) ⭐ | Recognize the pattern behind the twelve classic tasks |
| 16 | [SQL Cheat Sheet](SQL/16.%20SQL%20Cheat%20Sheet.md) | Revise all of SQL on one page |

### 4. RDBMS Design

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Features of Good Design](RDBMS%20Design/1.%20Features%20of%20Good%20Design.md) ⭐ | Show the three anomalies in a bad table |
| 2 | [Functional Dependencies and Types](RDBMS%20Design/2.%20Functional%20Dependencies%20and%20Types.md) ⭐ | Find dependencies and use Armstrong's axioms |
| 2a | [Attribute Closure and Candidate Keys](RDBMS%20Design/2a.%20Attribute%20Closure%20and%20Candidate%20Keys.md) ⭐ | Find all candidate keys and the canonical cover |
| 3 | [Introduction to Decomposition](RDBMS%20Design/3.%20Introduction%20to%20Decomposition.md) | Test whether a split is lossless and keeps all rules |
| 4 | [Understand Normalisation](RDBMS%20Design/4.%20Understand%20Normalisation.md) ⭐ | Normalize a table from 1NF to 3NF |
| 5 | [First Normal Form (1NF)](RDBMS%20Design/5.%20First%20Normal%20Form%20%281NF%29.md) | Get rid of lists and numbered columns |
| 6 | [Second Normal Form (2NF)](RDBMS%20Design/6.%20Second%20Normal%20Form%20%282NF%29.md) ⭐ | Find and remove partial dependencies |
| 7 | [Third Normal Form (3NF)](RDBMS%20Design/7.%20Third%20Normal%20Form%20%283NF%29.md) ⭐ | Remove transitive dependencies; use the synthesis |
| 8 | [Boyce-Codd Normal Form (BCNF)](RDBMS%20Design/8.%20Boyce-Codd%20Normal%20Form%20%28BCNF%29.md) ⭐ | Explain the gap in 3NF and the price of BCNF |
| 9 | [Fourth and Fifth Normal Form](RDBMS%20Design/9.%20Fourth%20and%20Fifth%20Normal%20Form.md) | Recognize independent lists in one table |
| 10 | [Denormalization](RDBMS%20Design/10.%20Denormalization.md) | Add redundancy on purpose, and keep it correct |

### 5. ACID Properties

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is a transaction](ACID%20Properties/1.%20What%20is%20a%20transaction.md) ⭐ | Use `COMMIT`, `ROLLBACK` and savepoints; name the states |
| 2 | [Atomicity](ACID%20Properties/2.%20Atomicity.md) ⭐ | Explain all or nothing, also after a crash |
| 3 | [Consistency](ACID%20Properties/3.%20Consistency.md) ⭐ | Say which rules the database can check and which it can't |
| 4 | [Isolation](ACID%20Properties/4.%20Isolation.md) ⭐ | Compare the four levels and choose one |
| 5 | [Durability](ACID%20Properties/5.%20Durability.md) | Explain write-ahead logging and why replicas aren't backups |
| 6 | [Complete Overview](ACID%20Properties/6.%20Complete%20Overview.md) ⭐ | Summarize ACID and compare it with BASE |

### 6. Transaction Processing

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is Transaction Processing](Transaction%20Processing/1.%20What%20is%20Transaction%20Processing.md) | Explain why transactions overlap |
| 2 | [Schedules and Types](Transaction%20Processing/2.%20Schedules%20and%20Types.md) | Tell serial, serializable, recoverable and strict apart |
| 3 | [Serializability](Transaction%20Processing/3.%20Serializability.md) ⭐ | Test a schedule with the precedence graph |
| 4 | [What is Concurrency Control](Transaction%20Processing/4.%20What%20is%20Concurrency%20Control.md) | Compare locks, timestamps, optimistic control and versions |
| 5 | [Problems in Concurrency Control](Transaction%20Processing/5.%20Problems%20in%20Concurrency%20Control.md) ⭐ | Recognize the five anomalies and fix them |
| 6 | [Locking Protocols](Transaction%20Processing/6.%20Locking%20Protocols.md) ⭐ | Explain shared and exclusive locks and two-phase locking |
| 7 | [Deadlocks](Transaction%20Processing/7.%20Deadlocks.md) ⭐ | Detect, avoid and prevent deadlocks |
| 8 | [Recoverability](Transaction%20Processing/8.%20Recoverability.md) | Avoid cascading rollbacks |
| 9 | [MVCC and Snapshot Isolation](Transaction%20Processing/9.%20MVCC%20and%20Snapshot%20Isolation.md) ⭐ | Explain why readers don't block writers |
| 10 | [WAL and Crash Recovery](Transaction%20Processing/10.%20WAL%20and%20Crash%20Recovery.md) | Carry out redo and undo after a crash |

### 7. Indexing and Query Optimization

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [File Organization and Indexes](Indexing%20and%20Query%20Optimization/1.%20File%20Organization%20and%20Indexes.md) | Calculate page accesses; tell dense, sparse and clustered apart |
| 2 | [B-Trees and B+ Trees](Indexing%20and%20Query%20Optimization/2.%20B-Trees%20and%20B%2B%20Trees.md) ⭐ | Search, insert and split in a B+ tree |
| 3 | [Hash and Special Indexes](Indexing%20and%20Query%20Optimization/3.%20Hash%20and%20Special%20Indexes.md) | Choose between hash, GIN, GiST and BRIN |
| 4 | [Query Processing and EXPLAIN](Indexing%20and%20Query%20Optimization/4.%20Query%20Processing%20and%20EXPLAIN.md) ⭐ | Read a query plan and make a slow query faster |

### 8. Scaling and NoSQL

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Replication Partitioning and Sharding](Scaling%20and%20NoSQL/1.%20Replication%20Partitioning%20and%20Sharding.md) ⭐ | Choose the right tool when one server isn't enough |
| 2 | [CAP Theorem and Consistency Models](Scaling%20and%20NoSQL/2.%20CAP%20Theorem%20and%20Consistency%20Models.md) ⭐ | Explain CAP correctly, and use quorums |
| 3 | [SQL vs NoSQL](Scaling%20and%20NoSQL/3.%20SQL%20vs%20NoSQL.md) ⭐ | Choose a database and give reasons |

---

## Checklist

- [ ] I can draw an ER diagram from a text and turn it into tables
- [ ] I can explain why `NOT IN` with a `NULL` returns nothing
- [ ] I can write the query for the highest salary in each department in two ways
- [ ] I can explain why a `LEFT JOIN` sometimes behaves like an `INNER JOIN`
- [ ] I can find all candidate keys of a relation with the closure
- [ ] I can normalize a table to 3NF and explain when BCNF loses a rule
- [ ] I can explain ACID with a bank transfer, and say which letter depends on the program
- [ ] I can name the isolation levels and an anomaly for each one
- [ ] I can draw a precedence graph and decide whether a schedule is serializable
- [ ] I can explain two-phase locking, MVCC and what happens in a deadlock
- [ ] I can explain why a B+ tree needs only three or four steps for millions of rows
- [ ] I can read the output of `EXPLAIN ANALYZE` and find a missing index
- [ ] I can explain the CAP theorem without saying "choose two of three"
- [ ] I can choose between SQL and NoSQL for a given task and give reasons

---

## Roadmap

The [DBMS Roadmap](DBMS%20Roadmap.md) lists all topics at a glance, with links to the lessons.

## Diagrams

Every diagram is original. Each `.svg` has an editable `.drawio` file with the same name in the section's `diagrams/` folder. They are generated by the `db_*.py` files in [`tools/diagrams`](../tools/diagrams).

## Further reading

- **Database System Concepts**, Silberschatz, Korth and Sudarshan
- **Fundamentals of Database Systems**, Elmasri and Navathe
- **Designing Data-Intensive Applications**, Martin Kleppmann
- [PostgreSQL documentation](https://www.postgresql.org/docs/current/)
- [Use The Index, Luke](https://use-the-index-luke.com/), a free guide to SQL performance

---

[Back to the main guide](../README.md)
