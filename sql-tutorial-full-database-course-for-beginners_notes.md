# SQL Tutorial - Full Database Course for Beginners

Source: https://youtu.be/HXV3zeQKqGY

## Course Scope and Learning Roadmap

This course introduces **SQL**, a language used to interact with **relational database management systems**. It begins with database fundamentals and progresses toward writing queries and designing database structures.

### Planned Topics

1. **Database fundamentals:** What databases are, why they are used, and the different types of databases.
2. **MySQL installation:** MySQL is the relational database management system used in the course and is presented as a popular system for beginners.
3. **SQL fundamentals:** Create databases and tables, add information, and retrieve information.
4. **Queries:** Write SQL queries to request specific information from a database, including more advanced retrieval techniques.
5. **Database and schema design:** Plan tables and the relationships between them. A **database schema** describes the database’s tables and relationships.

> **Key Rule:** SQL is the language; a relational database management system (RDBMS) is the software that manages relational databases.

Course code and additional material are available through the Giraffe Academy website.

## What Is a Database?

### Definition

A **database** is any collection of related information. The term is sometimes abbreviated as **DB**.

A database does not have to be digital. It can be information organized or stored in many forms.

![Chart at 03:03](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0001_00-03-04.jpg)

### Examples of Databases

| Example | Related information stored |
|---|---|
| Phone book | People’s names and phone numbers |
| Shopping list | Products to buy |
| To-do list | Tasks to complete |
| List of friends | Information about people in a person’s social circle |
| Facebook’s user base | Information about users |
| Video comment section | Comments associated with a video |

> **Key Rule:** A collection of related information qualifies as a database, whether it is large or small and whether it is stored digitally or not.

### Ways to Store a Database

- **On paper:** For example, a handwritten shopping list.
- **In memory:** A person may remember a list, such as the names of friends.
- **On a computer:** Commonly used to store and manage larger collections of information.

The defining feature is the related information being collected—not the medium used to store it.

## Why Store Databases on Computers?

Computers are useful for storing information when a collection becomes large, valuable, or important to an organization’s operations.

### Comparing Amazon with a Shopping List

Both Amazon and a shopping list are databases, but they differ greatly in scale and importance.

![Chart at 06:09](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0002_00-06-10.jpg)

| Dimension | Amazon | Shopping list |
|---|---|---|
| Information tracked | Products, reviews, orders, payment details, users, and media | Products to purchase |
| Scale described | Trillions of pieces of information | Roughly 10–20 pieces of information |
| Availability needs | Information must be readily available at very large scale | A relatively small list must be available |
| Importance | The information is essential to Amazon’s operation | The information is mainly for convenience |
| Security | Essential because records can include personal and financial information | The transcript contrasts its lower operational importance with Amazon’s needs |

### Practical Implications

- **Scale matters:** A small list and a large commercial database may both be databases, but they require very different levels of information management.
- **Business dependence matters:** Information that is critical to an organization’s operation requires more careful management.
- **Sensitive information requires protection:** Personal details and financial information—such as addresses, phone numbers, and credit-card information—make security essential.

> **Key Rule:** Database needs depend not only on how much information is stored, but also on how valuable, sensitive, and operationally important that information is.

## Databases and Where Data Is Stored

A **database** is an organized collection of information. It does not have to be stored on a computer: information can be kept in a person’s memory, on paper, or in a digital system.

The storage method should fit the scale and needs of the information:

- A simple shopping list can be kept on paper or memorized.
- A large application such as Amazon needs to store vast amounts of information and manage it reliably.
- Computer-based storage makes it easier to **scale**, **secure**, **back up**, and **duplicate** data.

> **Key Rule:** A database is the organized information; it is not necessarily a particular file, computer, or software product.

## Database Management Systems

### Definition and Purpose

A **database management system (DBMS)** is software used to create and maintain databases on a computer. It helps users and applications manage large collections of information.

A DBMS commonly supports:

- Storing and organizing data
- Controlling access through permissions and authentication
- Backing up data
- Importing and exporting data
- Allowing software applications to interact with stored information

A database could be kept in a text file or spreadsheet, but large applications generally use a DBMS designed to manage data more effectively.

### Application, DBMS, and Database

An application typically does not manipulate the stored database directly. Instead, it sends requests to the DBMS, which performs the requested operation on the database.

![Chart at 11:03](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0003_00-11-04.jpg)

- **Application:** The software users interact with, such as an online store.
- **DBMS:** The software that processes requests and manages the data.
- **Database:** The organized information being stored and maintained.

> **Key Rule:** The DBMS is not the database itself. It is the software that creates, maintains, and operates on the database.

## CRUD Operations

**CRUD** names the four fundamental operations performed on database information. The “R” is sometimes described as **Read** or **Retrieve**.

| Operation | Meaning |
|---|---|
| **Create** | Add new information or entries |
| **Read** | Retrieve existing information |
| **Update** | Change existing information |
| **Delete** | Remove information |

These operations form the basic set of actions a DBMS must support.

> **Key Rule:** Creating, reading, updating, and deleting are the core operations for managing stored data.

## Main Types of Databases

### Relational Databases

A **relational database** organizes information into one or more tables made up of rows and columns. Each table generally represents a type of entity, such as students or users.

- A **row** contains one record or entry.
- A **column** contains a particular attribute, such as a name or major.
- A **key** can uniquely identify a row.

Relational databases are often called **SQL databases** because SQL is commonly used to work with them. The terms are related, but they are not identical: a relational database is a way of organizing data, while SQL is a language used to interact with databases.

### Non-Relational Databases

A **non-relational database** is a broad category for databases that do not organize information using the traditional relational-table model. Examples include systems that store data as:

- Key-value pairs
- Documents, such as JSON or XML
- Graphs
- Flexible table-like structures

| Feature | Relational database | Non-relational database |
|---|---|---|
| Organization | Structured tables with rows and columns | Other models, such as documents, key-value pairs, or graphs |
| Common terminology | Often called a SQL database | Often called NoSQL or “not just SQL” |
| Category scope | A specific data model | A broad category for non-relational models |

![Chart at 13:29](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0004_00-13-30.jpg)

> **Key Rule:** “Non-relational” describes a broad range of database models; it does not refer to one single structure.

## Example: Tables and Unique Identifiers

![Chart at 15:20](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0005_00-15-21.jpg)

A student table might contain columns for **ID**, **name**, and **major**. Each row represents one student. A user table might contain fields such as **username**, **password**, and **email**.

A unique identifier, such as a student ID, distinguishes one row from every other row in the same table. This lets the database refer to a particular record reliably.

> **Key Rule:** In a relational table, use a unique key to identify each row—not an attribute that could be shared by multiple records.

## Database Management Systems and SQL

### Relational Database Management Systems

A **database management system (DBMS)** is software for creating, maintaining, and working with databases. A **relational database management system (RDBMS)** is a DBMS designed for relational databases, which organize data into tables.

Examples of RDBMSs include **MySQL**, **Oracle**, **PostgreSQL**, and **MariaDB**.

An RDBMS can support tasks such as:

- Creating tables and defining their structure
- Inserting, retrieving, updating, and deleting data
- Managing users and security
- Performing administrative tasks such as backups

These data operations are often summarized as **CRUD**:

| Operation | Purpose |
|---|---|
| **Create** | Add new data |
| **Read** | Retrieve data |
| **Update** | Change existing data |
| **Delete** | Remove data |

### SQL

**SQL (Structured Query Language)** is a standardized language used to interact with relational database systems. It can be used to define database structures, work with data, and perform administrative tasks.

SQL is widely supported across RDBMSs, but implementations may differ. A query written for one system may need small changes to run on another because each system can have its own **SQL dialect** or features.

> **Key Rule:** SQL is broadly standardized, but SQL code is not guaranteed to work identically across every RDBMS.

## Relational and Non-Relational Databases

### Relational Databases

A **relational database** organizes data into tables made up of rows and columns. Tables can represent different entities, and relationships can be defined between them.

For example, a user table might store a username, password, and email address. A unique username can identify a user’s row, though database design should deliberately select and enforce an appropriate key.

### Non-Relational Databases

A **non-relational database** stores data using structures other than the traditional relational table model. Common approaches include:

| Data model | How it organizes information |
|---|---|
| **Document** | Stores records as documents, often in formats such as JSON or XML |
| **Graph** | Represents entities as nodes and their connections as relationships |
| **Key–value** | Maps a key to an associated value, which may take different forms |

![Chart at 17:48](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0006_00-17-49.jpg)

![Chart at 18:25](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0007_00-18-26.jpg)

Examples of non-relational database systems include **MongoDB**, **Amazon DynamoDB**, **Apache Cassandra**, and **Firebase**. These systems are often grouped under the term **NoSQL**.

Unlike SQL for relational systems, NoSQL does not refer to one universal query language. Non-relational systems may provide their own query languages, APIs, or other ways to perform CRUD and administrative operations.

> **Key Rule:** Choose a database model based on how the application needs to organize and access its data; relational and non-relational systems use different data models and interfaces.

## Database Queries

A **database query** is a request sent to a DBMS for specific information or an operation on the database. Queries help retrieve the desired data, especially when a database contains many tables or has a complex structure.

A useful analogy is a search engine:

- A search engine receives a search request and returns matching results.
- A database receives a query written in its supported language or interface and returns matching data or performs a requested operation.

Unlike an ordinary search-engine request, a database query must follow the syntax and rules supported by the database system—for example, SQL in an RDBMS.

## Core Database Concepts: Tables, Rows, and Columns

### Tables

A **table** organizes related records about a particular subject. For example, a student table could store each student’s ID, name, and major.

![Chart at 23:22](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0008_00-23-23.jpg)

### Rows and Columns

A relational table has two main components:

- A **row** represents one record, such as one student.
- A **column** represents one attribute shared by the records, such as student ID, name, or major.

In the example, each student’s ID, name, and major are stored together in a row. The corresponding values for all students appear under the same columns.

![Chart at 24:00](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0009_00-24-01.jpg)

### Keys and Relationships

A **key** is used to identify records or connect data across tables. A unique value such as a student ID can distinguish one student’s row from another. Relational databases can also define relationships between tables; those relationships are a core part of how related information is organized.

## Summary

- A **database** is a collection of related information.
- A **DBMS** helps create, maintain, and secure a database.
- An **RDBMS** organizes data into tables and commonly uses SQL.
- **Non-relational databases** use other models, including document, graph, and key–value structures.
- A **query** requests information or an operation from a database system.
- Relational tables contain **rows** (records) and **columns** (attributes).

## Relational Tables: Rows and Columns

A **relational database** organizes data into tables.

- A **column** represents an attribute shared by the entries in the table. In a student table, columns might include `student_id`, `name`, and `major`.
- A **row** represents one individual entry. In the student table, each row contains the information for one student.

| Table element | Represents | Student-table example |
|---|---|---|
| Column | An attribute or field | `name`, `major` |
| Row | One record or entry | One student’s ID, name, and major |

> **Key Rule:** Columns describe the kinds of information stored; rows hold the information for individual records.

## Primary Keys

A **primary key** is a column—or, in some designs, a set of columns—that uniquely identifies each row in a table.

### Why a Primary Key Matters

Names and other descriptive attributes may be repeated. For example, two students could both be named Jack and have the same major. A unique student ID distinguishes their records.

- Each row must have a primary-key value that is unique within its table.
- A primary key can be a number, text value, or another suitable value.
- A primary key should reliably identify one specific row.

> **Key Rule:** Do not rely on an attribute being unique merely because current records happen to have different values. The primary key is the designated identifier for each row.

## Types of Primary Keys

### Surrogate Keys

A **surrogate key** is an identifier created for use within the database. It has no inherent meaning in the real world.

For example, an employee table might use an assigned `employee_id` such as `100` or `101`. The number identifies the employee’s row; it does not necessarily describe the employee.

### Natural Keys

A **natural key** is an identifier drawn from information that already has a real-world purpose. The example in the lesson is a Social Security Number used to identify a person.

| Key type | Source | Example from the lesson |
|---|---|---|
| Surrogate key | Created for the database | `employee_id` |
| Natural key | Has meaning outside the database | `SSN` |

![Chart at 28:12](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0010_00-28-13.jpg)

### Choosing Between Them

- A surrogate key provides a database-specific identifier.
- A natural key uses an existing real-world identifier.
- A real-world identifier may be sensitive or subject to change, so choosing a natural key requires care.

## Foreign Keys and Relationships

A **foreign key** is a column in one table that refers to a key in another table. It allows the database to represent a relationship between records.

In the lesson’s example:

- The `branch` table has a branch identifier as its primary key.
- The `employee` table contains `branch_id` as a foreign key.
- An employee’s `branch_id` identifies the branch to which that employee belongs.

| Employee | `branch_id` | Referenced branch |
|---|---:|---|
| Jan Levinson | 1 | Corporate |
| Michael Scott | 2 | Scranton |
| Andy Bernard | 3 | Stamford |

![Chart at 31:16](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0011_00-31-17.jpg)

> **Key Rule:** A foreign key refers to a key in another table; it does not replace the primary key that identifies the current row.

### Relationships Can Point in Either Direction

The example also shows `mgr_id` in the `branch` table. This field refers to an employee and therefore creates a link from the branch table to the employee table. A foreign key’s role depends on which table contains the reference and which table it points to.

### Common Design Pitfall

Do not confuse a foreign key with a descriptive label. Storing a branch identifier links an employee record to the branch record, where the branch’s name and other details are maintained. This keeps related information organized across tables.

## Foreign Keys and Relationships Between Tables

A **foreign key** is a column (or set of columns) in one table that refers to a key in another table. Foreign keys connect records across tables and help represent relationships in a database.

### Branch Managers

The `branch` table can store a `manager_id` that refers to an employee’s ID in the `employee` table.

![Chart at 33:10](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0012_00-33-11.jpg)

| Branch | Manager ID | Matching employee |
|---|---:|---|
| Scranton | 101 | Michael Scott |
| Stamford | 102 | Josh Porter |
| Corporate | 108 | Employee with ID 108 |

To identify a branch manager, match `branch.manager_id` with `employee.employee_id`.

> **Key Rule:** A foreign key in one table can refer to a primary key in another table, allowing the database to represent a relationship between their records.

### Multiple Foreign Keys in One Table

A table can contain more than one foreign key. For example, an `employee` table might include:

- `branch_id` — identifies the employee’s branch.
- `super_id` — identifies the employee’s supervisor.

Each foreign key represents a different relationship.

| Employee table column | Relationship represented |
|---|---|
| `branch_id` | Employee → branch |
| `super_id` | Employee → supervisor |

### Self-Referencing Foreign Keys

A foreign key can refer back to the same table. This is called a **self-referencing relationship**.

For example, `employee.super_id` refers to `employee.employee_id`:

- Angela Martin has `super_id = 101`, so her supervisor is the employee with ID 101: Michael Scott.
- Michael Scott has `super_id = 100`, so his supervisor is the employee with ID 100: Jan Levinson.

This design can represent hierarchical relationships, such as employees and their supervisors, without creating a separate supervisor table.

> **Key Rule:** A self-referencing foreign key uses an ID in a table to identify another row in that same table.

## Composite Primary Keys

A **composite key** is a key made up of two or more columns. It uniquely identifies a row when no single column is sufficient by itself.

### Branch Supplier Example

A `branch_supplier` table records which suppliers serve which branches. Its primary key is composed of:

- `branch_id`
- `supplier_name`

![Chart at 36:19](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0013_00-36-20.jpg)

| `branch_id` | `supplier_name` | What the row identifies |
|---:|---|---|
| 2 | Hammer Mill | Hammer Mill supplies branch 2 |
| 3 | Hammer Mill | Hammer Mill supplies branch 3 |
| 2 | Uni-ball | Uni-ball supplies branch 2 |
| 3 | Uni-ball | Uni-ball supplies branch 3 |

Neither column is unique on its own:

- A supplier can serve multiple branches, so `supplier_name` can repeat.
- A branch can have multiple suppliers, so `branch_id` can repeat.
- Together, the two columns identify a particular branch–supplier pairing.

> **Key Rule:** Use a composite key when the combination of columns uniquely identifies a row, but the individual columns do not.

## Modeling Client and Employee Sales Relationships

### Connecting Clients to Branches

A `client` table can include a `branch_id` foreign key to record which branch serves each client.

For example:

- A client associated with branch 2 is served by the Scranton branch.
- A client associated with branch 3 is served by the Stamford branch.

This relationship is represented by matching `client.branch_id` with the branch’s ID.

### The `Works_With` Relationship Table

A separate `Works_With` table can record sales between employees and clients. It contains:

- `employee_id` — a foreign key referring to the `employee` table.
- `client_id` — a foreign key referring to the `client` table.
- `total_sales` — the sales amount associated with that employee–client pairing.

![Chart at 39:23](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0014_00-39-24.jpg)

| Employee ID | Client ID | Example interpretation |
|---:|---:|---|
| 101 | 401 | Michael Scott’s sales to client 401 |
| 104 | 403 | Andy Bernard’s sales to client 403 |

The `Works_With` table uses `(employee_id, client_id)` as a composite primary key. Both columns are also foreign keys, connecting each row to an employee and a client.

This structure allows the database to track a value—such as total sales—for each employee–client relationship.

### Relationship Table Summary

| Table | Key structure | Purpose |
|---|---|---|
| `branch_supplier` | Composite key: `branch_id` + `supplier_name` | Records which suppliers serve which branches |
| `Works_With` | Composite key: `employee_id` + `client_id` | Records relationships and sales between employees and clients |

> **Key Rule:** A relationship table can use the foreign keys of the related tables together as its composite primary key. This identifies each specific pairing and allows additional information about that relationship to be stored.

## Relational Database Structure: Tables and Keys

A **relational database** organizes data into tables and uses keys to define relationships between them.

- **Rows** represent individual records.
- **Columns** represent attributes of those records.
- **Primary keys** uniquely identify records in a table.
- **Foreign keys** refer to keys in other tables, linking related records.
- **Composite keys** use multiple columns together to identify a record.

A company database might include tables such as employees, clients, and `Works_With`. A table can contain more than one key: for example, an employee table may have a primary key and foreign keys, while a relationship table may use a composite key made from foreign keys.

> **Key Rule:** Keys make relationships between tables explicit. As a database grows, it may need more tables and more complex combinations of primary and foreign keys.

## SQL and Relational Database Management Systems

### What SQL Is

**SQL** stands for **Structured Query Language**. It is the language used to communicate instructions to a **relational database management system (RDBMS)**.

An **RDBMS** is software used to create and maintain relational databases. It helps store data according to the database’s structure and provides a way to manage that data.

SQL is often described as a programming language because it gives instructions to software. More precisely, it is a specialized language for working with relational databases rather than a general-purpose programming language.

### What SQL Can Do

SQL can be used to:

- Create and manage databases and tables.
- Retrieve information from stored data.
- Insert, update, and delete records.
- Define a database **schema**.
- Manage security, users, and permissions.
- Support administrative tasks such as importing, exporting, and backups.

A **schema** describes a database’s structure, including its tables, columns, and the types of data those columns can store.

> **Key Rule:** SQL is the interface for giving an RDBMS structured instructions; the RDBMS executes those instructions against the database.

## SQL Implementations

### Shared Language, Different Systems

Major database systems—including PostgreSQL, MySQL, Oracle, and Microsoft SQL Server—support SQL. They share many core concepts and commands, but each system may implement some features differently.

| Aspect | What to expect |
|---|---|
| Core concepts | Largely shared across systems |
| Common SQL operations | Often portable between systems |
| Specific commands or syntax | May differ by RDBMS |
| Moving code between systems | May require small changes |

> **Key Rule:** SQL knowledge transfers across database systems, but verify syntax and feature support for the specific RDBMS you are using.

## Four Broad Categories of SQL

SQL combines several kinds of database operations. The following categories describe common purposes for SQL statements:

| Category | Purpose | Typical task |
|---|---|---|
| **DQL — Data Query Language** | Retrieve existing data | Select records that meet criteria |
| **DDL — Data Definition Language** | Define database structure | Create or change tables and schemas |
| **DCL — Data Control Language** | Manage access to data | Configure users and permissions |
| **DML — Data Manipulation Language** | Change stored data | Insert, update, or delete records |

![Chart at 47:31](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0015_00-47-32.jpg)

These categories distinguish what an SQL statement is intended to do: retrieve data, define structure, control access, or modify stored records.

> **Key Rule:** DQL retrieves data; DDL defines structure; DCL controls access; DML changes data.

## Queries

### Definition and Purpose

A **query** is a set of instructions—usually written in SQL—that tells an RDBMS what information to retrieve from the database.

Queries are essential because databases may contain millions or billions of records, often distributed across multiple tables. A query lets a user request relevant information without needing to inspect every record manually.

- A query specifies what information is wanted.
- The RDBMS processes the request against the database.
- The requested results are returned to the user.

> **Key Rule:** A query is a request to the database, not the data itself. SQL expresses the request; the RDBMS retrieves and returns the results.

## SQL Queries: Retrieving Specific Data

A **query** is an instruction sent to a relational database management system (**RDBMS**) asking it to retrieve or manipulate data. Queries let users request only the information they need rather than manually searching through the entire database.

For example, a query can select particular columns from a table and limit the results to rows that meet a condition.

![Chart at 51:19](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0016_00-51-20.jpg)

```sql
SELECT employee.name, employee.age
FROM employee
WHERE employee.salary > 30000;
```

This query returns the **name** and **age** of employees whose **salary** is greater than 30,000.

| Clause | Purpose |
|---|---|
| `SELECT` | Specifies the columns to return |
| `FROM` | Specifies the table to read |
| `WHERE` | Filters rows according to a condition |

> **Key Rule:** A query specifies what data to retrieve; the RDBMS processes the request and returns the matching results.

## Tools Used in the Course

### MySQL

**MySQL** is an RDBMS: software for creating, maintaining, and working with databases. When installed and running, it provides a **database server** that can receive SQL queries and carry out database operations.

The course uses the **MySQL Community Server**, a free, open-source edition intended for learning and development.

### PopSQL

**PopSQL** is a query-writing application that connects to a database server. It acts as a convenient editor for entering SQL and viewing returned results.

| Tool | Role |
|---|---|
| MySQL Community Server | Runs the database server |
| PopSQL | Provides an interface for writing and running queries |
| MySQL command-line client | Allows direct interaction with the server through a terminal |

## Installing MySQL on Windows

### Choose and install the required components

1. Find the **MySQL Community Server** download on the MySQL website.
2. Download the Windows **MSI installer**. The installer can guide configuration and lets you choose which products to install.
3. Select a setup type:
   - **Developer Default** installs a broader collection of products.
   - **Custom** allows you to select only the components needed.
4. In the course demonstration, the custom selection includes:
   - **MySQL Server 5.7**
   - **MySQL Shell (64-bit)**

![Chart at 53:52](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0017_00-53-53.jpg)

![Chart at 55:05](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0018_00-55-06.jpg)

### Configure the server

1. Configure the server as a **standalone MySQL server** using the classic setup option shown.
2. Leave the **Type and Networking** settings at their defaults for this demonstration.
3. Set a password for the built-in administrative **`root` account**.
4. Choose whether MySQL should start automatically when Windows starts.
5. Complete the installer’s configuration steps.

> **Key Rule:** Record the `root` password securely. It is required to authenticate to the server.

> **Security Note:** The transcript uses `password` as a demonstration password. Do not use this or another weak password for a real database.

## Connecting to MySQL and Creating a Database

After installation, the course opens the **MySQL command-line client** from the Windows Start Menu. The client prompts for the `root` password; entering it connects the user to the MySQL server running on the computer.

![Chart at 57:30](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0019_00-57-31.jpg)

A database can then be created with a SQL statement such as:

```sql
CREATE DATABASE database_name;
```

Replace `database_name` with the desired database name. The transcript begins this step but does not specify a particular name.

## Key Takeaways

- SQL queries request targeted information from a database.
- `SELECT`, `FROM`, and `WHERE` respectively define the returned columns, source table, and row filter.
- MySQL runs the database server; PopSQL provides an interface for writing queries.
- A database connection requires valid credentials, including the configured `root` password.

## SQL, MySQL, and Database Creation

### SQL vs. MySQL

- **SQL (Structured Query Language)** is the language used to interact with relational databases.
- **MySQL** is a **relational database management system (RDBMS)**—software that stores and manages databases and runs SQL statements.
- This course uses MySQL to practise SQL, but SQL is used with other database management systems as well.

> **Key Rule:** SQL is the language; MySQL is one system that executes it.

### Create a Database

Use `CREATE DATABASE` followed by the database name. End the statement with a semicolon.

```sql
CREATE DATABASE giraffe;
```

The command creates a database named `giraffe` on the MySQL server. The name can be changed to suit your project.

![Chart at 00:58:06](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0020_00-58-07.jpg)

## Choosing a SQL Editor

### Terminal or PopSQL

SQL statements can be entered directly in a terminal connected to MySQL. The course instead uses **PopSQL**, a separate SQL editor that connects to a database server and lets you write and execute queries in a more visual interface.

| Tool | Role |
|---|---|
| MySQL | Stores and manages databases; executes SQL |
| Terminal | Allows SQL commands to be entered directly |
| PopSQL | Optional editor for writing and running SQL and viewing results |

PopSQL is optional: it improves the editing and results-viewing experience, but the SQL itself can also be run through the terminal.

### Connect PopSQL to a Local MySQL Server

When configuring the connection, provide the details for the MySQL server and database:

| Setting | Example value | Meaning |
|---|---|---|
| Nickname | `Giraffe` | A label for the connection in PopSQL |
| Type | `MySQL` | The database system to connect to |
| Host | `localhost` | The MySQL server on the current computer |
| Port | `3306` | MySQL’s usual default port |
| Database | `giraffe` | The database to connect to |
| Username | `root` | The account used in this setup |
| Password | The password set during MySQL installation | The credential for that account |

After entering the settings, select **Connect**. Queries written in PopSQL are sent to the connected MySQL server and run against the selected database.

![Chart at 01:00:36](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0021_01-00-37.jpg)

> **Key Rule:** `localhost` refers to the computer you are currently using. The host, port, database name, username, and password must match your MySQL installation.

## Installing MySQL on macOS

### Download and Install MySQL Community Server

**MySQL Community Server** is the free, open-source MySQL edition used in the course.

1. Find the MySQL Community Server download page.
2. Download the **DMG Archive** for macOS.
3. If prompted to sign in or create an account, choose the option to continue without signing in.
4. Open the downloaded DMG and run the included PKG installer.
5. Follow the installer prompts and keep the default installation location unless you have a reason to change it.

![Chart at 01:03:41](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0022_01-03-42.jpg)

### Save the Root Password

During installation, MySQL may display a **temporary password** for `root@localhost`. The username is `root`; the temporary password is needed to authenticate to the server.

- Record the password securely when it appears.
- Do not confuse the username (`root`) with the password.
- Use the password MySQL generated when a tool such as PopSQL requests the MySQL password.

> **Key Rule:** A database editor does not replace the database server. MySQL must be installed and running, and the editor must connect using valid server credentials.

## MySQL Server Setup on macOS

### MySQL Server and Localhost

**MySQL** is a relational database management system (RDBMS). In this setup, the MySQL server runs on the local computer, and command-line tools or other applications connect to it.

- **`localhost`** refers to the computer running the server.
- The server must be running before clients can connect to it.
- On macOS, the MySQL settings panel can be used to check server status and start the server.
- The server can optionally be configured to start automatically when the computer starts.

![Chart at 01:06:45](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0023_01-06-46.jpg)

> **Key Rule:** Starting the MySQL server makes it available for connections; it does not by itself log you in or create a database.

### Save the Temporary Password

The MySQL installer may provide a temporary password for the `root` account.

1. Record the temporary password somewhere secure before closing the installer.
2. Use it for the first login.
3. Replace it with a new password after logging in.

> **Key Rule:** If the temporary password is lost before the password is changed, you may be unable to log in.

## Configure the MySQL Command in Terminal

### Add MySQL to the `PATH`

The shell’s **`PATH`** is a list of directories it searches when you enter a command. If the MySQL executable directory is missing from the `PATH`, typing `mysql` may return a “command not found” error.

For the installation path shown in the lesson, the command adds MySQL’s binary directory to `.bash_profile`:

```bash
echo 'export PATH=/usr/local/mysql/bin:$PATH' >> ~/.bash_profile
```

Reload the profile so the current terminal session can use the updated setting:

```bash
source ~/.bash_profile
```

Then test whether the command is recognized:

```bash
mysql
```

An “Access denied” response indicates that the `mysql` command is recognized, even though authentication has not yet succeeded.

![Chart at 01:08:00](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0024_01-08-01.jpg)

> **Key Rule:** “Command not found” points to a command-location or `PATH` issue; “Access denied” means MySQL was found but rejected the connection credentials.

**Compatibility note:** The commands above reflect the lesson’s macOS setup and installation path. Current macOS installations may use a different MySQL path or the `zsh` shell, which typically uses files such as `~/.zshrc` or `~/.zprofile`.

## Log In and Change the Root Password

### First Login

Use the `-u` option to specify the username and `-p` to prompt for the password:

```bash
mysql -u root -p
```

Enter the temporary password when prompted. The password is not displayed as you type.

### Change the Password

After logging in, change the password for the local root account:

```sql
ALTER USER 'root'@'localhost' IDENTIFIED BY 'your_new_password';
```

The lesson uses `password` as an easy-to-remember example. **Do not use that weak value for a real database.** Choose a strong, unique password and store it securely.

### Verify the New Password

1. Exit the MySQL prompt:

   ```sql
   exit;
   ```

2. Log in again:

   ```bash
   mysql -u root -p
   ```

3. Enter the new password when prompted.

A successful login confirms that the password change worked.

> **Key Rule:** `-p` prompts securely for a password; do not put the password directly in the command.

## Create a Database

### Database Creation

A **database** is a container for related data and database objects, such as tables. Create one with `CREATE DATABASE`:

```sql
CREATE DATABASE giraffe;
```

The semicolon ends the SQL statement. The database name can be chosen to reflect the data the database will hold.

> **Key Rule:** SQL statements entered at the MySQL prompt should be terminated with a semicolon.

## Choose a SQL Client

### Terminal or PopSQL

SQL commands can be entered directly in the terminal, but the lesson uses **PopSQL** as a separate application for writing and viewing queries.

| Option | Use |
|---|---|
| MySQL terminal | Run SQL commands directly against the server |
| PopSQL | Write and manage SQL queries in a dedicated graphical interface |

PopSQL is optional; the database can still be managed from the terminal.

![Chart at 01:12:52](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0025_01-12-53.jpg)

## Connecting PopSQL to MySQL

### What PopSQL does

**PopSQL** is a SQL editor that lets you write and run queries against a database server. It is a client application; it does not replace MySQL. SQL can also be run from the terminal or another compatible editor.

To connect PopSQL to a local MySQL database, provide:

| Connection field | Example from the tutorial | Meaning |
|---|---|---|
| **Nickname** | `Draft` | A label for the saved connection |
| **Type** | MySQL | The database management system |
| **Host** | `localhost` | The address of the database server; `localhost` means the current computer |
| **Port** | `3306` | MySQL’s default port |
| **Database** | `giraffe` | The database to open |
| **Username** | `root` | The MySQL account to use |
| **Password** | The password set during MySQL setup | Authenticates the account |

![Chart at 01:14:47](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0026_01-14-48.jpg)

> **Key Rule:** The database name and password must match the values configured in MySQL. Use a secure password; `password` is only the instructor’s example.

After connecting, PopSQL can send SQL statements to the selected MySQL database.

## Creating Tables and Choosing Data Types

### Why tables come first

A **database schema** describes how data is organized. In a relational database, information is stored in **tables**, which contain columns and rows. Each column has a defined data type.

A typical sequence is:

1. Create or select a database.
2. Create tables and define their columns and data types.
3. Insert data into the tables.
4. Query the stored data.

> **Key Rule:** Define the table structure before inserting or querying its data.

### Common data types

The tutorial introduces several commonly used types. Exact availability and behavior can vary across database systems, so consult the documentation for the system in use.

| Data type | What it stores | Example or important detail |
|---|---|---|
| `INT` | Whole numbers | Does not store a fractional part |
| `DECIMAL(M, N)` | Exact decimal numbers | `M` is total precision; `N` is the number of digits after the decimal point |
| `VARCHAR(n)` | Variable-length text | Stores up to `n` characters |
| `BLOB` | Binary data | May be used for files or images, though storing large files directly in a database is a design choice |
| `DATE` | A calendar date | Common format: `YYYY-MM-DD` |
| `TIMESTAMP` | A date and time | Commonly used to record when an event occurred |

### Numeric and text types

- **`INT`** is appropriate for whole-number values.
- **`DECIMAL(M, N)`** specifies both the total number of digits and the number of fractional digits. For example, `DECIMAL(10, 4)` allows up to 10 digits in total, with 4 after the decimal point.
- **`VARCHAR(n)`** defines a maximum text length. For example, `VARCHAR(100)` allows up to 100 characters; shorter values are also allowed.

![Chart at 01:18:26](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0027_01-18-27.jpg)

### Binary and date/time types

- **`BLOB`** means *Binary Large Object* and can hold binary data such as file contents.
- **`DATE`** stores a date, such as `2025-03-08`; it does **not** include a time of day.
- **`TIMESTAMP`** stores date-and-time information and is useful for recording when an event occurred.

> **Key Rule:** Choose a type that matches the meaning and expected range of the data. Do not use `DATE` when a time of day must also be preserved.

## Defining a Table

### The `CREATE TABLE` statement

Use `CREATE TABLE` to define a new table and its columns. Each column needs a name and a data type. The tutorial begins the statement here; the specific table definition is not yet shown.

```sql
CREATE TABLE table_name (
    column_name data_type
);
```

SQL keywords are commonly written in uppercase for readability. SQL is generally case-insensitive for keywords, so capitalization is a style convention rather than a requirement.

![Chart at 01:20:50](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0028_01-20-51.jpg)

## Creating a Table

A **table** stores related records in rows and defines their attributes in columns. In the example, a `student` table has three columns: a student ID, a name, and a major.

### SQL Keywords and Naming

- SQL keywords such as `CREATE TABLE`, `PRIMARY KEY`, and `INT` are commonly written in **uppercase** to distinguish them from table and column names.
- Uppercase is a convention for readability; SQL keywords do not generally have to be uppercase.
- Table and column names are typically written in lowercase or `snake_case`, such as `student_id`.

### Defining Columns and Data Types

Each column definition specifies a **column name** and a **data type**. Separate column definitions with commas.

```sql
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name VARCHAR(20),
    major VARCHAR(20)
);
```

- `student_id INT` stores the student identifier as an integer.
- `name VARCHAR(20)` stores a variable-length string with a declared maximum length of 20 characters.
- `major VARCHAR(20)` stores the student’s major as a variable-length string.

Choose data types and string limits that suit the application. A limit that is too short can reject valid data; an unnecessarily broad limit can weaken data validation and, depending on the database system and data type, affect storage use.

![Chart at 01:22:01](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0029_01-22-02.jpg)

### Primary Keys

A **primary key** is a column, or combination of columns, that uniquely identifies each row in a table. A table can define its primary key inline with the column:

```sql
student_id INT PRIMARY KEY
```

Alternatively, define it as a table-level constraint:

```sql
CREATE TABLE student (
    student_id INT,
    name VARCHAR(20),
    major VARCHAR(20),
    PRIMARY KEY (student_id)
);
```

Both forms specify `student_id` as the primary key.

> **Key Rule:** A primary key must uniquely identify every row. Choose a column whose values are suitable for that role.

## Running and Inspecting Table Definitions

### Executing a Query

A SQL statement is commonly terminated with a semicolon (`;`). In the demonstrated SQL editor, select the query to run and use the editor’s **Run** control. A successful table-creation command may report zero rows affected because it creates a table rather than inserting records.

![Chart at 01:25:42](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0030_01-25-43.jpg)

### Describing a Table

Use `DESCRIBE` to inspect a table’s structure:

```sql
DESCRIBE student;
```

The output lists the table’s fields and data types, along with additional metadata such as key information.

![Chart at 01:27:33](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0031_01-27-34.jpg)

## Deleting a Table

### `DROP TABLE`

`DROP TABLE` removes a table from the database:

```sql
DROP TABLE student;
```

Afterward, attempting to inspect the removed table with `DESCRIBE student;` produces a table-not-found error.

![Chart at 01:28:09](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0032_01-28-10.jpg)

> **Key Rule:** `DROP TABLE` is destructive: it removes the table itself and its stored data. Confirm the target table and consider backups before running it. Do not use it when you only intend to remove selected rows or change a table’s structure.

## Modifying a Table’s Structure

A table’s **schema** defines its columns and their data types. After creating a table, you can change its structure with `ALTER TABLE`.

### Add a Column

Use `ADD` to append a column to an existing table:

```sql
ALTER TABLE student
ADD GPA DECIMAL(3, 2);
```

`DECIMAL(3, 2)` allows three digits in total, with two digits after the decimal point—for example, `4.00`. After running the command, use `DESCRIBE student` (or your database’s equivalent) to verify the updated schema.

### Drop a Column or Table

Remove a specific column with `DROP COLUMN`:

```sql
ALTER TABLE student
DROP COLUMN GPA;
```

To remove an entire table, use `DROP TABLE`:

```sql
DROP TABLE student;
```

> **Key Rule:** `DROP COLUMN` removes one column; `DROP TABLE` removes the table and its data. These operations can be destructive, so verify the target before running them.

### Recommended Workflow

1. Define the database schema: create the tables and columns you need.
2. Insert data into those tables.
3. Modify the schema later with `ALTER TABLE` when requirements change.

## Inserting Data into a Table

Use `INSERT INTO` to add a row. The basic form is:

```sql
INSERT INTO table_name
VALUES (value1, value2, ...);
```

### Insert Values in Column Order

If you omit a column list, provide values in the table’s defined column order. For a `student` table with columns `student_id`, `name`, and `major`:

```sql
INSERT INTO student
VALUES (1, 'Jack', 'Biology');
```

- Values must match the order and compatible data types of the columns.
- Text strings are generally written with **single quotes** in SQL. Double quotes are commonly used for identifiers, though quoting rules can vary by database.
- End each statement with a semicolon when required by the SQL environment.

The course demonstrates running the insert and receiving confirmation that one row was affected.

### Prefer an Explicit Column List

Specifying column names makes an insert clearer and less vulnerable to changes in column order:

```sql
INSERT INTO student (student_id, name, major)
VALUES (1, 'Jack', 'Biology');
```

To add a student when the major is unknown, omit that column from both the column list and the values:

```sql
INSERT INTO student (student_id, name)
VALUES (3, 'Claire');
```

The omitted column receives its default value—often `NULL` if the column allows it. The insert will fail if the column is defined as `NOT NULL` and has no default.

> **Key Rule:** When using a column list, provide exactly one value for each listed column, in the same order.

## Checking Inserted Rows

Use `SELECT` to retrieve data. `SELECT *` returns all columns:

```sql
SELECT * FROM student;
```

After inserting Jack, the result contains his student ID, name, and major. After inserting Kate, the result includes both students.

![Chart at 01:34:12](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0033_01-34-13.jpg)

## Common Errors to Avoid

- **Mismatched order:** Without a column list, values must follow the table’s column order.
- **Wrong number of values:** The number of values must match the number of specified columns.
- **Invalid string quoting:** Use the string-literal syntax supported by the database; single quotes are standard SQL practice.
- **Omitted required values:** A column omitted from an insert must allow `NULL` or have a default value.
- **Destructive schema changes:** Dropping a column or table may permanently remove data.

## Inserting Rows into a Table

SQL can insert a row by providing values for every column or by naming the columns that will receive values.

### Two Insertion Forms

1. **Provide a value for every column, in table order:**
   ```sql
   INSERT INTO student
   VALUES (3, 'Claire', NULL);
   ```
   This form depends on knowing the table’s column order.

2. **Name the columns explicitly:**
   ```sql
   INSERT INTO student (student_id, name)
   VALUES (3, 'Claire');
   ```
   Columns not listed must be allowed to remain `NULL` or have a default value.

> **Key Rule:** Use an explicit column list to make an `INSERT` statement clearer and less dependent on the table’s column order.

### `NULL` Values

**`NULL`** represents missing or unknown information; it is not the same as an empty string or the number zero. If a column allows `NULL`, an inserted row may leave that information unspecified.

For example, a student with no recorded major may have `NULL` in the `major` column.

### Primary Keys and Duplicate Rows

A **primary key** uniquely identifies each row. Inserting another row with an existing primary-key value fails, even if the other column values differ.

- A duplicate `student_id` such as `3` is rejected.
- A new `student_id` such as `4` can be used for a separate row.
- Names do not have to be unique unless the table defines a uniqueness constraint on them.

## Constraints: Rules for Table Data

A **constraint** is a rule applied to a table or column to control which values can be stored. Constraints are defined when creating a table and enforced when rows are inserted or updated.

### `NOT NULL`

`NOT NULL` requires a column to have a value.

```sql
name VARCHAR(20) NOT NULL
```

An insert that supplies `NULL` for `name` is rejected. A column with this constraint must receive a non-`NULL` value.

### `UNIQUE`

`UNIQUE` prevents duplicate values in a column.

```sql
major VARCHAR(20) UNIQUE
```

If one row already has `Biology` as its major, another row with `Biology` is rejected under this constraint.

> **Key Rule:** `UNIQUE` is appropriate only when the data is genuinely required to be unique. Making `major` unique, for example, would incorrectly prevent multiple students from sharing the same major in a typical student database.

### `PRIMARY KEY`

A **primary key** uniquely identifies each row and cannot be `NULL`. It therefore combines the essential properties of uniqueness and non-nullability.

```sql
student_id INT PRIMARY KEY
```

| Constraint | What it enforces |
|---|---|
| `NOT NULL` | A value must be provided |
| `UNIQUE` | Values cannot be duplicated |
| `PRIMARY KEY` | Each row has a unique, non-`NULL` identifier |

### Constraint Violations

If an insert violates a constraint, the database rejects the row. Common examples include:

- Supplying `NULL` to a `NOT NULL` column.
- Repeating a value in a `UNIQUE` column.
- Reusing a primary-key value.

  

## Default Values

A **default value** is automatically used when an insert does not provide a value for a column.

```sql
major VARCHAR(20) DEFAULT 'undecided'
```

If `major` is omitted from the insert, the database can store `'undecided'` instead.

```sql
INSERT INTO student (student_id, name)
VALUES (5, 'Alex');
```

With the default above, this row receives `'undecided'` for `major`.

> **Key Rule:** A default is used when a column is omitted or explicitly assigned `DEFAULT`. Providing `NULL` is not the same as omitting the column; a `NOT NULL` constraint may still reject an explicit `NULL`.

![Chart at 01:44:15](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0034_01-44-16.jpg)

## Recreating a Table

`DROP TABLE` removes a table, including its stored data. It can be useful when rebuilding a table during practice, but it is destructive.

```sql
DROP TABLE student;
```

After dropping it, the table must be created again before it can be queried or populated.

### Practical Checklist for an `INSERT`

1. Confirm the target table and the columns being populated.
2. Provide values in the same order as the listed columns.
3. Check whether omitted columns allow `NULL` or have defaults.
4. Ensure primary-key and `UNIQUE` values do not conflict.
5. Review any `NOT NULL` requirements before executing the statement.

## Column Constraints: `DEFAULT` and `AUTO_INCREMENT`

**Constraints** are rules attached to table columns that control or assist with the values stored in them.

### Default values

A column’s **default value** is inserted automatically when an `INSERT` statement omits that column.

For example, if `major` has a default of `'Undecided'`, an insert that provides only a student’s ID and name will give the student that major:

```sql
INSERT INTO student (student_id, name)
VALUES (1, 'Jack');
```

The resulting row has `major = 'Undecided'`.

> **Key Rule:** A default is used when a column is omitted from the insert. If a value is explicitly supplied, that supplied value is used instead.

![Chart at 01:45:28](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0035_01-45-29.jpg)

### Automatically generated identifiers

In MySQL, `AUTO_INCREMENT` assigns a new numeric value when a row is inserted without an explicit value for that column. It is commonly used for a table’s primary key.

```sql
CREATE TABLE student (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50),
    major VARCHAR(50) DEFAULT 'Undecided'
);
```

With this definition, an insert can omit `student_id`:

```sql
INSERT INTO student (name, major)
VALUES ('Jack', 'Biology');

INSERT INTO student (name, major)
VALUES ('Kate', 'Sociology');
```

The database supplies identifiers, such as `1` and `2`, automatically.

> **Key Rule:** List the columns you are inserting into. When an auto-increment column is omitted from that list, the database generates its value.

## Updating Rows with `UPDATE`

Use `UPDATE` to change values in existing rows.

### Basic syntax

```sql
UPDATE table_name
SET column_name = value
WHERE condition;
```

- `UPDATE` names the table to change.
- `SET` specifies the new value or values.
- `WHERE` identifies which rows should be changed.

For example, rename the major `'Biology'` to `'Bio'` for matching students:

```sql
UPDATE student
SET major = 'Bio'
WHERE major = 'Biology';
```

The example changes two rows because two students match the condition. A subsequent query can verify the result:

```sql
SELECT * FROM student;
```

### Filtering updates by different conditions

The `WHERE` condition can use a column other than the one being updated. This changes the major for the student with ID `4`:

```sql
UPDATE student
SET major = 'Comp Sci'
WHERE student_id = 4;
```

The condition selects a row by its identifier; `SET` changes that row’s major.

### Updating rows that match either condition

Use `OR` when a row should be updated if it matches either of multiple conditions:

```sql
UPDATE student
SET major = 'Biochemistry'
WHERE major = 'Bio'
   OR major = 'Chemistry';
```

This combines the two categories into one. In the demonstrated data, two rows matched.

### Updating multiple columns

A single `UPDATE` can assign values to more than one column. Separate assignments with commas:

```sql
UPDATE student
SET name = 'Tom',
    major = 'Undecided'
WHERE student_id = 1;
```

Only the row with `student_id = 1` receives both changes.

## Safe Update Workflow

1. **Identify the intended rows.** Write the condition that uniquely or appropriately selects them.
2. **Check the selection first.** Use a `SELECT` with the same `WHERE` condition to confirm which rows match.
3. **Run the `UPDATE`.** Set only the intended column or columns.
4. **Verify the result.** Query the affected data and check the reported rows affected.

> **Key Rule:** An `UPDATE` without a `WHERE` clause changes every row in the table. Include and verify a `WHERE` condition unless changing all rows is intentional.

## Common Errors to Avoid

| Mistake | Likely result | Safer practice |
|---|---|---|
| Omitting `WHERE` unintentionally | Every row is updated | Test the condition with `SELECT` first |
| Using the wrong condition | The wrong rows are changed, or no rows match | Check column names and values carefully |
| Forgetting quotes around text values | A syntax error or unintended interpretation | Use single quotes for text, such as `'Biology'` |
| Forgetting commas between assignments | A syntax error in a multi-column update | Separate each `SET` assignment with a comma |
| Assuming `AUTO_INCREMENT` applies to any kind of column | Confusion about generated values | Use it for a suitable numeric identifier, commonly a primary key |

## Scope of This Lesson Segment

The segment demonstrates default column values, auto-incrementing identifiers, and `UPDATE` statements. Although deletion is introduced as a topic, no `DELETE` syntax or deletion example is shown here.

## Updating and Deleting Rows

### Updating Multiple Columns or Every Row

An `UPDATE` statement can change multiple columns in one query. A `WHERE` clause limits which rows are changed; without it, the update applies to **every row** in the table.

```sql
UPDATE student
SET name = 'Tom',
    major = 'undecided'
WHERE student_id = 1;
```

To update the `major` column for all students, omit `WHERE`:

```sql
UPDATE student
SET major = 'undecided';
```

The database reports how many rows were affected. In the example, removing `WHERE` updated all five rows.

> **Key Rule:** An `UPDATE` without `WHERE` changes every row in the table. Check the condition carefully before running an update.

### Deleting Rows

Use `DELETE FROM` to remove rows from a table. Add `WHERE` to specify which rows to delete.

```sql
DELETE FROM student
WHERE student_id = 5;
```

This deletes rows whose `student_id` is `5`. Conditions can also be combined with `AND`:

```sql
DELETE FROM student
WHERE name = 'Tom'
  AND major = 'undecided';
```

Both conditions must be true for a row to be deleted.

To delete every row, omit `WHERE`:

```sql
DELETE FROM student;
```

This removes all rows but leaves the table itself in place.

| Statement | With `WHERE` | Without `WHERE` |
|---|---|---|
| `UPDATE` | Changes matching rows | Changes every row |
| `DELETE` | Removes matching rows | Removes every row |

> **Key Rule:** `UPDATE` and `DELETE` without a `WHERE` clause affect the entire table. Treat these statements as potentially destructive and verify the intended scope before execution.

## Basic `SELECT` Queries

### Selecting All Columns or Specific Columns

A **query** is a SQL statement that requests information from a database. The `SELECT` keyword specifies what to retrieve, and `FROM` names the table.

```sql
SELECT * FROM student;
```

The asterisk (`*`) means **all columns**. To return only selected columns, list them after `SELECT`:

```sql
SELECT name FROM student;
```

```sql
SELECT name, major FROM student;
```

![Chart at 01:58:12](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0036_01-58-13.jpg)

Qualify a column with its table name when useful, especially when a query involves multiple tables:

```sql
SELECT student.name, student.major
FROM student;
```

### Ordering Results

Use `ORDER BY` to sort the returned rows by a column:

```sql
SELECT name, major
FROM student
ORDER BY name;
```

Sorting is **ascending by default**. Specify `ASC` for ascending order or `DESC` for descending order:

```sql
SELECT name, major
FROM student
ORDER BY name DESC;
```

![Chart at 02:00:02](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0037_02-00-03.jpg)

Results can be ordered by a column that is not included in the output:

```sql
SELECT name, major
FROM student
ORDER BY student_id DESC;
```

Here, the results are sorted by `student_id` even though that column is not displayed.

| Clause or keyword | Purpose |
|---|---|
| `SELECT` | Chooses which columns to return |
| `*` | Selects every column |
| `FROM` | Specifies the source table |
| `ORDER BY` | Sorts the results |
| `ASC` | Sorts in ascending order; the default |
| `DESC` | Sorts in descending order |

> **Key Rule:** `ORDER BY` controls the order of returned rows; it does not change the data stored in the table.

## Sorting and Limiting Query Results

### Sorting with `ORDER BY`

`ORDER BY` sorts the rows returned by a query. By default, sorting is **ascending** (`ASC`).

```sql
SELECT *
FROM student
ORDER BY major;
```

To sort in descending order, add `DESC`:

```sql
SELECT *
FROM student
ORDER BY student_id DESC;
```

You can sort by multiple columns. SQL sorts by the first column, then uses each later column to break ties:

```sql
SELECT *
FROM student
ORDER BY major ASC, student_id DESC;
```

Here, rows are sorted by `major` first. Students with the same major are then sorted by `student_id` in descending order.

> **Key Rule:** Each `ORDER BY` column can have its own direction. If no direction is specified, the default is `ASC`.

### Limiting the Number of Rows

`LIMIT` restricts how many rows a query returns:

```sql
SELECT *
FROM student
LIMIT 2;
```

`LIMIT` can be combined with sorting to return a specific number of rows from an ordered result:

```sql
SELECT *
FROM student
ORDER BY student_id DESC
LIMIT 2;
```

> **Key Rule:** Use `ORDER BY` with `LIMIT` when you need a predictable selection of rows. Without sorting, the database is not required to return rows in a particular order.

`LIMIT` is supported by common systems such as MySQL, PostgreSQL, and SQLite. Other database systems may use different syntax.

## Filtering Rows with `WHERE`

### Basic Conditions

`WHERE` keeps only the rows that satisfy a condition:

```sql
SELECT *
FROM student
WHERE major = 'Biology';
```

To return only selected columns, list them after `SELECT`:

```sql
SELECT name, major
FROM student
WHERE major = 'Chemistry';
```

Text values are written in single quotes. Column names are not quoted in this example.

### Combining Conditions with `AND` and `OR`

- **`AND`** requires both conditions to be true.
- **`OR`** requires at least one condition to be true.

```sql
SELECT *
FROM student
WHERE major = 'Biology'
   OR major = 'Chemistry';
```

Conditions can compare different columns:

```sql
SELECT *
FROM student
WHERE major = 'Chemistry'
   OR name = 'Kate';
```

For a query using both `AND` and `OR`, use parentheses to make the intended logic explicit:

```sql
SELECT *
FROM student
WHERE (major = 'Biology' OR major = 'Chemistry')
  AND student_id > 2;
```

> **Key Rule:** Parenthesize mixed `AND`/`OR` conditions when the intended grouping matters. SQL evaluates `AND` before `OR` by default, which may not match the logic you intend.

## Comparison Operators

Comparison operators let `WHERE` test values beyond simple equality.

| Operator | Meaning | Example |
|---|---|---|
| `=` | Equal to | `major = 'Biology'` |
| `<` | Less than | `student_id < 3` |
| `>` | Greater than | `student_id > 2` |
| `<=` | Less than or equal to | `student_id <= 3` |
| `>=` | Greater than or equal to | `student_id >= 3` |
| `<>` | Not equal to (standard SQL) | `major <> 'Chemistry'` |
| `!=` | Not equal to (supported by many systems) | `major != 'Chemistry'` |

Example using multiple conditions:

```sql
SELECT *
FROM student
WHERE student_id < 3
  AND name <> 'Jack';
```

This returns only rows meeting **both** conditions.

**SQL comments** begin with two hyphens. Text after `--` on the same line is treated as a comment:

```sql
-- This is a comment
SELECT * FROM student;
```

## Matching a List of Values with `IN`

### Using `IN`

`IN` checks whether a column’s value matches any value in a specified list:

```sql
SELECT *
FROM student
WHERE name IN ('Claire', 'Kate', 'Mike');
```

This is a concise alternative to writing several equality conditions joined with `OR`:

```sql
WHERE name = 'Claire'
   OR name = 'Kate'
   OR name = 'Mike'
```

`IN` can also be combined with other conditions:

```sql
SELECT *
FROM student
WHERE major IN ('Biology', 'Chemistry')
  AND student_id > 2;
```

> **Key Rule:** Put the values tested by `IN` inside parentheses and separate them with commas.

## Building a Complete Query

A query can combine column selection, filtering, sorting, and a row limit. A common clause order is:

```sql
SELECT column_list
FROM table_name
WHERE condition
ORDER BY column_name direction
LIMIT row_count;
```

For example:

```sql
SELECT name, major
FROM student
WHERE major IN ('Biology', 'Chemistry')
ORDER BY student_id DESC
LIMIT 2;
```

This query selects names and majors, filters to two majors, sorts the matching rows by descending student ID, and returns at most two rows.

> **Key Rule:** The usual clause order is `SELECT`, `FROM`, `WHERE`, `ORDER BY`, then `LIMIT`.

## Important Syntax Clarification

To select **all columns**, use `*`:

```sql
SELECT *
FROM student;
```

In SQL, `ALL` is not a substitute for `*`; it generally concerns whether duplicate result rows are retained. Use explicit column names or `*` after `SELECT`.

## Looking Ahead: More Complex Database Queries

The examples so far use a simple student table. Queries become more involved when a database contains multiple related tables, especially when tables are connected through **foreign keys**. The next course section introduces a more complex company database that will support further study of SQL queries.

## Why a More Complex Schema Is Needed

A database with one table is useful for learning basic operations—creating a table, inserting, updating, deleting, and querying—but it cannot demonstrate many features used in real databases. More advanced SQL queries require multiple related tables.

The course introduces a company database that will be used to explore more advanced SQL. Its schema contains employees, branches, clients, suppliers, and sales relationships.

![Chart at 02:09:58](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0038_02-09-59.jpg)

## Keys and Relationships

### Primary Keys and Foreign Keys

- A **primary key (PK)** uniquely identifies a row in its table.
- A **foreign key (FK)** stores a key value from another table to represent a relationship.
- A **composite key** (also called a **compound key**) uses two or more columns together to uniquely identify a row.

> **Key Rule:** A foreign key points to a row in another table; it does not copy that row’s full information.

### Company Schema at a Glance

| Table | Purpose | Key relationships |
|---|---|---|
| `employee` | Stores employee details | References another employee as supervisor and a branch |
| `branch` | Stores branch details | References an employee as branch manager |
| `client` | Stores company clients | References the branch serving each client |
| `branch_supplier` | Records suppliers associated with branches | Uses a composite key |
| `works_with` | Records employee sales to clients | Uses a composite key |

## Employee and Branch Relationships

### `employee` Table

The employee table stores fields such as:

- `employee_id` — primary key
- `first_name`, `last_name`
- `birth_day`, `sex`, `salary`
- `super_id` — foreign key to another employee’s `employee_id`
- `branch_id` — foreign key to `branch.branch_id`

Because `super_id` references the same table, it models a **self-referential relationship**: an employee can report to another employee.

For example, if Michael Scott’s `super_id` is `100`, the employee whose ID is `100` is his supervisor. This pattern supports employee hierarchies without requiring a separate supervisor table.

![Chart at 02:11:12](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0039_02-11-13.jpg)

### `branch` Table

The branch table stores the branch ID and name, along with:

- `manager_id` — a foreign key to `employee.employee_id`
- The date the manager started in that role

Thus, employee supervision and branch management are separate relationships:

- `employee.super_id` identifies an employee’s supervisor.
- `branch.manager_id` identifies the branch manager.

> **Key Rule:** A foreign key’s meaning depends on the relationship it represents, even when multiple foreign keys reference the same table.

## Clients, Suppliers, and Sales

### `client` Table

The client table stores a client ID and name, plus `branch_id`, which identifies the branch associated with the client.

For example, a client with branch ID `2` is associated with the branch whose ID is `2`.

### `branch_supplier` Table

This table records supplier information in relation to branches. Its composite primary key consists of:

- `branch_id`
- `supplier_name`

Neither column alone uniquely identifies a row: a branch can have multiple suppliers, and a supplier may be associated with multiple branches. Together, the pair identifies a particular branch–supplier association.

![Chart at 02:14:59](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0040_02-15-00.jpg)

### `works_with` Table

This table records the sales relationship between employees and clients. It includes:

- `employee_id`
- `client_id`
- A sales amount, such as `total_sales`

Its composite key uses the employee and client IDs together. This lets the table represent which employee worked with which client and the amount sold.

This is a **junction table**: it represents a many-to-many relationship between employees and clients.

![Chart at 02:15:37](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0041_02-15-38.jpg)

## How to Read the Schema

### Trace Relationships by Following Keys

When interpreting a relational schema:

1. Identify each table’s primary key.
2. Find foreign-key columns and the tables they reference.
3. Follow each key value to its corresponding row in the referenced table.
4. Check whether a relationship is represented directly in a table or through a junction table.
5. For a composite key, consider the columns together rather than individually.

| Relationship | How it is represented |
|---|---|
| Employee → supervisor | `employee.super_id` references `employee.employee_id` |
| Employee → branch | `employee.branch_id` references `branch.branch_id` |
| Branch → manager | `branch.manager_id` references `employee.employee_id` |
| Client → branch | `client.branch_id` references `branch.branch_id` |
| Employee ↔ client sales | `works_with` links employees and clients |
| Branch ↔ supplier | `branch_supplier` links branches and suppliers |

> **Key Rule:** Before writing queries across multiple tables, understand which columns connect the tables and what each connection means.

## Next Step: Implementing the Schema

The following tutorial begins implementing the company database in MySQL. The stated tasks are to create the tables, define their relationships—including foreign keys—and populate them with data. This segment introduces the schema but does not yet provide the SQL implementation.

## Building a Relational Company Database

The example replaces a simple student table with a company database containing employees, branches, clients, sales relationships, and suppliers. The tables are connected through **primary keys** and **foreign keys**.

> **Key Rule:** Create referenced tables before adding foreign keys that point to them. If the relationships create a dependency cycle, create the tables first and add some constraints afterward.

![Chart at 02:18:38](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0042_02-18-39.jpg)

## Define the Tables and Relationships

### Employee Table

The `employee` table stores employee details:

- `emp_id`: integer primary key.
- `first_name`, `last_name`: employee names.
- `birth_day`: a `DATE` value, stored as a calendar date.
- `sex`: a one-character `VARCHAR`.
- `salary`: employee salary.
- `supervisor_id`: intended to reference another employee.
- `branch_id`: intended to reference a branch.

The two foreign-key relationships are initially left out because the referenced tables have not yet been created.

### Branch Table

The `branch` table stores branch details:

- `branch_id`: primary key.
- `branch_name`: branch name.
- `mgr_id`: foreign key referencing `employee.emp_id`.
- `mgr_start_date`: date the manager began managing the branch.

The manager relationship can be defined when the branch table is created because the employee table already exists.

```sql
FOREIGN KEY (mgr_id)
REFERENCES employee (emp_id)
ON DELETE SET NULL
```

### Add Employee Foreign Keys Later

After both `employee` and `branch` exist, add the employee relationships with `ALTER TABLE`:

```sql
ALTER TABLE employee
ADD FOREIGN KEY (branch_id)
REFERENCES branch (branch_id)
ON DELETE SET NULL;
```

```sql
ALTER TABLE employee
ADD FOREIGN KEY (supervisor_id)
REFERENCES employee (emp_id)
ON DELETE SET NULL;
```

The first relationship connects employees to branches. The second is a **self-referencing foreign key**: a supervisor is also an employee.

### Client Table

The `client` table stores client details:

- `client_id`: primary key.
- `client_name`: client name.
- `branch_id`: foreign key referencing `branch.branch_id`.

This associates each client with a branch.

## Composite Keys and Relationship Tables

### Works With Table

`works_with` records which employees work with which clients, along with `total_sales`.

- `emp_id` references `employee.emp_id`.
- `client_id` references `client.client_id`.
- The primary key is the **combination** of `emp_id` and `client_id`.

```sql
PRIMARY KEY (emp_id, client_id)
```

This is a **composite primary key**: neither column alone uniquely identifies a row, but the pair does. Both columns are also foreign keys.

### Branch Supplier Table

`branch_supplier` records the suppliers associated with each branch and the type of supply:

- `branch_id` references `branch.branch_id`.
- `supplier_name` identifies the supplier but is not itself a foreign key.
- The primary key combines `branch_id` and `supplier_name`.

```sql
PRIMARY KEY (branch_id, supplier_name)
```

### Compare the Composite-Key Tables

| Table | Composite primary key | Foreign-key columns | Purpose |
|---|---|---|---|
| `works_with` | Employee ID + client ID | Both key columns | Records employee–client work and sales |
| `branch_supplier` | Branch ID + supplier name | Branch ID only | Records suppliers serving each branch |

> **Key Rule:** A column can be both part of a primary key and a foreign key. This is common in tables that represent relationships between other tables.

## Foreign-Key Deletion Rules

| Rule | Effect when a referenced row is deleted |
|---|---|
| `ON DELETE SET NULL` | Sets the dependent foreign-key value to `NULL` |
| `ON DELETE CASCADE` | Deletes dependent rows automatically |

Use `SET NULL` only when the foreign-key column permits `NULL`. `CASCADE` is used here for relationship records such as `works_with` and `branch_supplier`, which may no longer be meaningful if their referenced employee, client, or branch is deleted.

> **Key Rule:** Choose deletion behavior based on the data’s meaning. Cascading deletion can remove multiple dependent records, so use it deliberately.

## Build Order and Safety

1. Drop the old `student` table if it is no longer needed.
2. Create `employee` without the relationships that cannot yet be resolved.
3. Create `branch`, including its manager foreign key to `employee`.
4. Alter `employee` to add its branch and supervisor foreign keys.
5. Create `client`.
6. Create the relationship tables `works_with` and `branch_supplier`.
7. Insert data only after the tables and constraints are ready.

**Common traps**

- `DROP TABLE` permanently removes the table and its data; verify that it is safe to do so.
- Creating a foreign key before its referenced table or column exists can fail.
- A `SET NULL` rule is incompatible with a non-nullable foreign-key column.
- A composite key enforces uniqueness on the *combination* of its columns, not necessarily on each column individually.
- Foreign-key constraints affect valid insertions and deletions; related rows must satisfy those constraints.

## Inserting Data into Tables with Circular Foreign Keys

### Why the Insert Order Matters

The `Employee` and `Branch` tables reference each other:

- `Employee.branch_id` refers to a branch.
- `Branch.manager_id` refers to an employee.

This creates a **circular foreign-key relationship**. For example, a branch needs a manager who already exists in `Employee`, while that manager’s employee row refers back to a branch that may not yet exist.

> **Key Rule:** When two tables depend on each other, insert records in an order that satisfies their foreign-key constraints. If a reference cannot be supplied yet, a nullable foreign-key column can temporarily be set to `NULL`, then updated after the referenced row exists.

![Chart at 02:26:00](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0043_02-26-01.jpg)

### Insert a Branch and Its Manager

For each branch, use this sequence:

1. Insert the branch manager into `Employee`, using `NULL` for `branch_id` because the branch has not been created yet.
2. Insert the branch into `Branch`, setting `manager_id` to the manager’s employee ID.
3. Update the manager’s employee row so `branch_id` points to the newly created branch.
4. Insert the branch’s remaining employees with the correct `branch_id`.

Example for the corporate branch:

```sql
INSERT INTO employee
VALUES (100, 'David', 'Wallace', ..., NULL);

INSERT INTO branch
VALUES (1, 'Corporate', 100);

UPDATE employee
SET branch_id = 1
WHERE employee_id = 100;

INSERT INTO employee
VALUES ( ... ); -- Other corporate employees, such as Jan Levinson
```

The same pattern is used for other branches: insert the manager first, create the branch with that manager’s ID, update the manager’s `branch_id`, and then add the remaining employees.

### Common Insert Constraints

- The placeholder `NULL` works only if the relevant foreign-key column allows `NULL`.
- The employee and branch IDs used in later statements must match the IDs already inserted.
- Insert dependent records only after their referenced records exist.
- After the `Employee` and `Branch` tables are populated, insert records into related tables such as `Branch_Supplier`, `Client`, and `Works_With`.

## Verifying the Data

### Check Table Contents

After inserting records, query the tables to confirm that the data was added:

```sql
SELECT * FROM employee;
SELECT * FROM works_with;
```

This is a practical validation step: inspect the returned rows and confirm that the expected records appear.

> **Key Rule:** Successful execution of an `INSERT` statement does not by itself confirm that the overall dataset is complete or correct. Query the tables to verify the results.

## Basic `SELECT` Queries

### Retrieve All Rows and Columns

Use `SELECT *` to return every column from a table:

```sql
SELECT *
FROM employee;
```

Replace the table name to retrieve records from another table:

```sql
SELECT *
FROM client;
```

`*` means **all columns**. The query returns the rows in the selected table; it does not guarantee a particular row order.

### Sort Results with `ORDER BY`

Use `ORDER BY` to sort query results by one or more columns.

#### Sort by One Column

```sql
SELECT *
FROM employee
ORDER BY salary;
```

The default sort direction is ascending. To show the highest salaries first, use `DESC`:

```sql
SELECT *
FROM employee
ORDER BY salary DESC;
```

- **Ascending:** lowest to highest (the default)
- **Descending:** highest to lowest, specified with `DESC`

![Chart at 02:32:12](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0044_02-32-13.jpg)

#### Sort by Multiple Columns

List columns in priority order. In this example, employees are sorted by `sex` first, then by first name, then by last name:

```sql
SELECT *
FROM employee
ORDER BY sex, first_name, last_name;
```

The first column determines the primary grouping. The later columns sort records within each preceding group. If a direction is omitted, that column sorts in ascending order by default.

> **Key Rule:** In a multi-column `ORDER BY`, column order matters: the first listed column has the highest sorting priority.

![Chart at 02:32:48](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0045_02-32-49.jpg)

## Limiting and Selecting Query Results

### Return Only the First Rows

Use `LIMIT` to restrict how many rows a query returns:

```sql
SELECT *
FROM employee
LIMIT 5;
```

This returns at most five rows from `employee`. **Without an `ORDER BY` clause, “first” does not guarantee a particular or repeatable ordering**; the database may return rows in any order.

![Chart at 02:33:23](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0046_02-33-24.jpg)

> **Key Rule:** Use `ORDER BY` when you need a specific, predictable set of rows—for example, the five employees with the lowest employee IDs.

```sql
SELECT *
FROM employee
ORDER BY emp_id
LIMIT 5;
```

### Select Specific Columns

Use a column list instead of `*` when only certain fields are needed:

```sql
SELECT first_name, last_name
FROM employee;
```

This returns only the requested columns, rather than every column in the table.

### Rename Columns with Aliases

The `AS` keyword assigns a temporary name, or **alias**, to a selected column:

```sql
SELECT
    first_name AS forename,
    last_name AS surname
FROM employee;
```

Aliases change the column labels in the query result; they do **not** rename columns in the underlying table.

![Chart at 02:34:36](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0047_02-34-37.jpg)

## Finding Distinct Values

### Use `DISTINCT` to Remove Duplicate Results

`DISTINCT` returns each unique value in a selected column once:

```sql
SELECT DISTINCT sex
FROM employee;
```

This can reveal the values stored in a column, such as `M` and `F`. It can also be used on other columns:

```sql
SELECT DISTINCT branch_id
FROM employee;
```

This returns the unique branch IDs represented in the employee table.

> **Key Rule:** `DISTINCT` applies to the selected result values. When selecting multiple columns, it returns unique **combinations** of those columns.

## Aggregate Functions

**Aggregate functions** calculate a summary value from multiple rows. Common examples include counting rows, calculating an average, and adding values.

| Function | Purpose | Example |
|---|---|---|
| `COUNT(...)` | Counts rows or non-`NULL` values | `COUNT(emp_id)` |
| `AVG(...)` | Calculates the average of numeric values | `AVG(salary)` |
| `SUM(...)` | Adds numeric values | `SUM(salary)` |

### Count Rows and Non-`NULL` Values

To count employees, count a column that is present for every employee, such as the primary key:

```sql
SELECT COUNT(emp_id)
FROM employee;
```

If `emp_id` is a non-`NULL` primary key, this gives the number of employees. In this example, the result is 9.

`COUNT(column)` counts only rows where that column is **not `NULL`**. For example:

```sql
SELECT COUNT(super_id)
FROM employee;
```

If one employee has no supervisor and therefore has a `NULL` `super_id`, this count is 8.

Alternatively, `COUNT(*)` counts all rows, including rows with `NULL` values in individual columns:

```sql
SELECT COUNT(*)
FROM employee;
```

> **Key Rule:** Use `COUNT(*)` to count rows. Use `COUNT(column)` to count non-`NULL` values in a particular column.

### Filter Rows Before Counting

Use `WHERE` to restrict which rows are included in an aggregate calculation. For example, to count female employees born after 1970:

```sql
SELECT COUNT(emp_id)
FROM employee
WHERE sex = 'F'
  AND birth_date >= '1971-01-01';
```

The conditions narrow the rows first; `COUNT` then counts the matching employees. In the example, the result is 2.

Dates are commonly written in `YYYY-MM-DD` format. The exact format and comparison behavior can depend on the SQL database and the column’s data type.

> **Key Rule:** A query for people born after a given year should express the intended boundary clearly. For example, using `>= '1971-01-01'` includes all dates in 1971 and later.

### Calculate an Average

Use `AVG` with a numeric column to find its average:

```sql
SELECT AVG(salary)
FROM employee;
```

To calculate the average salary for male employees only:

```sql
SELECT AVG(salary)
FROM employee
WHERE sex = 'M';
```

In the example, the overall average is approximately `$92,888`; the average for male employees is approximately `$101,333`.

![Chart at 02:39:28](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0048_02-39-29.jpg)

### Calculate a Sum

Use `SUM` to add the values in a numeric column:

```sql
SELECT SUM(salary)
FROM employee;
```

This can be used to calculate total payroll. In the example, the sum of employee salaries is `$836,000`.

![Chart at 02:40:40](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0049_02-40-41.jpg)

> **Key Rule:** `AVG` and `SUM` operate on numeric values and, like most aggregate functions, ignore `NULL` values in the target column.

## Aggregation with `GROUP BY`

**Aggregation** summarizes multiple rows into a result for each group. Aggregate functions such as `COUNT()` and `SUM()` are often combined with `GROUP BY`.

### Count employees by sex

To count employees separately for each value in the `sex` column:

```sql
SELECT sex, COUNT(sex) AS employee_count
FROM employee
GROUP BY sex;
```

`GROUP BY sex` collects rows with the same sex value into a group. `COUNT(sex)` then counts the non-`NULL` values in each group. The result has one row per sex value, such as `Female — 3` and `Male — 6`.

> **Key Rule:** When selecting a non-aggregated column alongside an aggregate, group by that column.

### Sum sales by employee or client

To calculate total sales for each employee, group the `Works_With` rows by employee ID:

```sql
SELECT employee_id, SUM(total_sales) AS sales_total
FROM works_with
GROUP BY employee_id;
```

To calculate total sales for each client, group by client ID instead:

```sql
SELECT client_id, SUM(total_sales) AS sales_total
FROM works_with
GROUP BY client_id;
```

The aggregate function stays the same; changing the grouping column changes how the totals are organized.

| Goal | Aggregate | Grouping column |
|---|---|---|
| Count employees by sex | `COUNT(sex)` | `sex` |
| Total sales by employee | `SUM(total_sales)` | `employee_id` |
| Total sales by client | `SUM(total_sales)` | `client_id` |

### Common aggregation pitfalls

- **Grouping by the wrong column:** The grouping column determines what each output row represents.
- **Selecting an ungrouped column:** A selected column should generally be grouped or used inside an aggregate function.
- **Confusing `COUNT(column)` and `COUNT(*)`:** `COUNT(column)` ignores `NULL` values in that column; `COUNT(*)` counts rows.

## Pattern Matching with `LIKE`

**`LIKE`** filters text values by whether they match a pattern. It is commonly used with wildcard characters.

### Wildcard characters

| Wildcard | Meaning | Example |
|---|---|---|
| `%` | Zero or more characters | `'%LLC'` matches text ending in `LLC` |
| `_` | Exactly one character | `'A_'` matches two-character strings beginning with `A` |

`LIKE` patterns are written inside single quotes.

### Find client names ending in `LLC`

To find client names with `LLC` at the end:

```sql
SELECT *
FROM client
WHERE client_name LIKE '%LLC';
```

The `%` allows any number of characters before `LLC`, while the pattern requires the name to end with those letters.

### Find supplier names containing `Label`

To search for `Label` anywhere in a supplier name:

```sql
SELECT *
FROM branch_supplier
WHERE supplier_name LIKE '%Label%';
```

The wildcard before and after `Label` allows any text to appear on either side.

![Chart at 02:49:19](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0050_02-49-20.jpg)

### Common `LIKE` pitfalls

- **Wildcard placement matters:** `'%LLC'` finds endings; `'LLC%'` finds beginnings; `'%LLC%'` finds occurrences anywhere.
- **`_` matches only one character:** Use `%` when the number of characters can vary.
- **A name match is not definitive classification:** A supplier name containing `Label` may suggest its business, but the name alone does not prove what it sells.
- **`LIKE` is pattern matching, not full regular-expression matching.**

## Pattern Matching with `LIKE`

`LIKE` filters text values by comparing them with a **pattern**. Wildcards let the pattern match characters that are not specified exactly.

| Wildcard | Meaning | Example |
|---|---|---|
| `%` | Zero or more characters | `'%Label%'` matches text containing `Label` |
| `_` | Exactly one character | `'____-10%'` matches a four-character prefix, a hyphen, and `10` |

> **Key Rule:** `%` can match any number of characters, including none; `_` matches exactly one character.

### Search for Text Anywhere in a Value

To find suppliers whose names contain `Label`:

```sql
SELECT *
FROM supplier
WHERE supplier_name LIKE '%Label%';
```

The `%` characters allow text both before and after `Label`. If an expected row is missing, check the stored value and the pattern for spelling differences. A plural such as `Labels` still contains the substring `Label` and should match `%Label%`.

![Chart at 02:49:57](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0051_02-49-58.jpg)

### Match a Specific Position in a Date

If dates are stored in a consistent `YYYY-MM-DD` format, the month occupies positions 6–7. October is month `10`, so a pattern for October is:

```sql
SELECT *
FROM employee
WHERE birth_date LIKE '____-10%';
```

The four underscores match the year’s four characters, the hyphen matches literally, and `10` matches October. The final `%` permits any remaining characters, such as the day.

For February, change the month portion to `02`:

```sql
SELECT *
FROM employee
WHERE birth_date LIKE '____-02%';
```

![Chart at 02:51:42](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0052_02-51-43.jpg)

### Search for a Word Within Client Names

To find client names containing `school`:

```sql
SELECT *
FROM client
WHERE client_name LIKE '%school%';
```

This pattern can match the word at the beginning, middle, or end of the value. In the demonstrated data, it returns `Dunmore Highschool`.

![Chart at 02:52:58](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0053_02-52-59.jpg)

### Practical Considerations

- Match patterns to the **actual stored format**. The date pattern relies on dates being stored consistently as text in `YYYY-MM-DD` form.
- Case sensitivity depends on the database system and its collation settings.
- Broad patterns such as `'%school%'` are useful for exploratory searches, but can return unintended matches.

## Combining Results with `UNION`

`UNION` combines the rows returned by multiple `SELECT` statements into a single result set. It stacks results vertically; it does not join tables side by side.

### Basic Example: Employee and Branch Names

```sql
SELECT first_name
FROM employee

UNION

SELECT branch_name
FROM branch;
```

The result contains employee first names and branch names in one column. Although the source columns have different names, they represent compatible text values.

![Chart at 02:55:24](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0054_02-55-25.jpg)

### Rules for `UNION`

1. **Each `SELECT` must return the same number of columns.**  
   A query returning two columns cannot be unioned with one returning only one.

2. **Corresponding columns must have compatible data types.**  
   For example, text values can generally be combined with other text values.

3. **Columns are matched by position, not by name.**  
   The first column in one query is paired with the first column in the next query, and so on.

4. **The result’s column names come from the first `SELECT`.**  
   Use an alias there if a more suitable label is needed.

### Include Additional Name Sources

Further compatible queries can be added to the same union:

```sql
SELECT first_name AS company_names
FROM employee

UNION

SELECT branch_name
FROM branch

UNION

SELECT client_name
FROM client;
```

The alias `company_names` labels the output column because it is defined in the first `SELECT`.

### `UNION` Versus `UNION ALL`

- **`UNION`** removes duplicate rows from the combined result.
- **`UNION ALL`** keeps duplicates and may be faster when duplicate removal is unnecessary.
- Neither form guarantees a particular row order. Use `ORDER BY` at the end of the full union when a specific order is required.

### Common Errors and Checks

- **Different column counts:** Make every `SELECT` return the same number of columns.
- **Incompatible types:** Ensure each position contains compatible values across the queries.
- **Misleading output label:** Set the desired column alias in the first `SELECT`.
- **Unexpected duplicates or missing duplicates:** Choose `UNION` or `UNION ALL` according to whether duplicates should be removed or preserved.

The same pattern can combine client and supplier names, provided both queries return a compatible number of columns and data types.

## Combining Results with `UNION`

**`UNION`** combines the results of two or more `SELECT` statements by stacking their rows into a single result set. It does not join columns side by side.

### Combining Names and Branch IDs

Client and supplier records can be combined when the selected columns have compatible types and appear in the same order:

```sql
SELECT client_name, client.branch_id
FROM client

UNION

SELECT supplier_name, branch_supplier.branch_id
FROM branch_supplier;
```

The result contains one column of names and one column of branch IDs. Qualifying `branch_id` with its table name makes clear which table each value comes from.

> **Key Rule:** Each `SELECT` in a `UNION` must return the same number of columns, in the same order, with compatible data types.

### Combining Different Kinds of Monetary Values

A `UNION` can also combine values that represent different business activities, provided their data types are compatible:

```sql
SELECT salary
FROM employee

UNION

SELECT total_sales
FROM works_with;
```

This produces a single list of salary and sales values. However, the result does not identify which values are salaries and which are sales. To preserve that distinction, add a label to each `SELECT`:

```sql
SELECT salary AS amount, 'salary' AS source
FROM employee

UNION

SELECT total_sales AS amount, 'sales' AS source
FROM works_with;
```

### `UNION` and `UNION ALL`

| Operator | Behavior |
|---|---|
| `UNION` | Combines rows and removes duplicate result rows |
| `UNION ALL` | Combines rows and retains duplicates |

Use `UNION ALL` when duplicates are meaningful or when duplicate removal is unnecessary.

> **Key Rule:** `UNION` stacks compatible result sets vertically; use a **JOIN** when you need related columns from different tables in the same row.

## Joining Related Tables

A **JOIN** combines columns from related tables by matching rows using a shared or corresponding key. Unlike `UNION`, a JOIN can return information from multiple tables side by side.

### Preparing the Branch Data

The example adds a fourth branch, Buffalo, with no manager assigned:

- `branch_id`: `4`
- `branch_name`: `Buffalo`
- `mgr_id`: `NULL`
- `mgr_start_date`: `NULL`

![Chart at 03:02:11](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0055_03-02-12.jpg)

### Match Branches to Their Managers

The `branch` table stores each branch’s manager ID in `mgr_id`. The `employee` table stores employee IDs in `emp_id`. These columns refer to the same kind of identifier, so they can be matched:

```sql
SELECT employee.emp_id,
       employee.first_name,
       branch.branch_name
FROM employee
JOIN branch
  ON employee.emp_id = branch.mgr_id;
```

The `ON` condition specifies which employee row matches each branch row. The selected columns return the manager’s employee ID and first name alongside the branch name.

### What the Result Means

The matching rows identify the managers of branches with a corresponding employee record—for example, David manages Corporate, Michael manages Scranton, and Josh manages Stamford.

This query uses an **INNER JOIN**: only rows with a match on both sides are returned. Buffalo has a `NULL` manager ID, so it has no matching employee and is omitted.

> **Key Rule:** A plain `JOIN` in this example is an **INNER JOIN**. Rows without a match are excluded.

### Include Branches Without Managers

If the result must include every branch, including Buffalo, use a `LEFT JOIN` with `branch` as the left-hand table:

```sql
SELECT branch.branch_name,
       employee.first_name
FROM branch
LEFT JOIN employee
  ON branch.mgr_id = employee.emp_id;
```

Buffalo appears in the result, with `NULL` for the manager’s first name.

## Choosing Between `UNION` and `JOIN`

| Need | Use |
|---|---|
| Stack rows from compatible `SELECT` results | `UNION` or `UNION ALL` |
| Combine related columns from different tables | `JOIN` |
| Keep only rows that match in both tables | `INNER JOIN` |
| Keep every row from the left table, even without a match | `LEFT JOIN` |

## Common Mistakes

- Using `UNION` when the goal is to combine related columns side by side.
- Selecting a different number or order of columns in the two `UNION` queries.
- Assuming `UNION` retains duplicates; use `UNION ALL` when duplicates must remain.
- Joining tables without an appropriate `ON` condition, which can produce unintended row combinations.
- Expecting an `INNER JOIN` to include rows with `NULL` or unmatched keys.

## SQL Joins

A **JOIN** combines related rows from two tables using a matching condition. Joins let a query retrieve information that is stored across multiple tables—for example, an employee’s name from `Employee` and the branch they manage from `Branch`.

### INNER JOIN

An **INNER JOIN** returns only rows that satisfy the join condition. In this example, an employee is included only if their `emp_id` matches a branch’s `mgr_id`.

```sql
SELECT employee.emp_id, employee.first_name, branch.branch_name
FROM employee
JOIN branch
  ON employee.emp_id = branch.mgr_id;
```

`JOIN` without a modifier generally means `INNER JOIN`.

![Chart at 03:08:26](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0056_03-08-27.jpg)

### LEFT JOIN

A **LEFT JOIN** returns:

- Every row from the table named in `FROM` (the **left table**).
- Matching rows from the table named after `LEFT JOIN` (the **right table**).
- `NULL` values for right-table columns when no match exists.

```sql
SELECT employee.emp_id, employee.first_name, branch.branch_name
FROM employee
LEFT JOIN branch
  ON employee.emp_id = branch.mgr_id;
```

Here, every employee appears, including employees who do not manage a branch.

![Chart at 03:09:01](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0057_03-09-02.jpg)

### RIGHT JOIN

A **RIGHT JOIN** returns:

- Every row from the table named after `RIGHT JOIN` (the **right table**).
- Matching rows from the left table.
- `NULL` values for left-table columns when no match exists.

Using the employee-and-branch example, a `RIGHT JOIN` includes every branch, even one without a manager.

### Comparing Join Types

| Join type | Rows preserved | Unmatched rows |
|---|---|---|
| `INNER JOIN` | Rows with a match in both tables | Excluded |
| `LEFT JOIN` | Every row from the left table | Left-side rows remain; right-side columns are `NULL` |
| `RIGHT JOIN` | Every row from the right table | Right-side rows remain; left-side columns are `NULL` |
| `FULL OUTER JOIN` | Every row from both tables | Unmatched columns are `NULL` |

> **Key Rule:** The left table is the table in the `FROM` clause; the right table is the table introduced by the `JOIN` clause.

### FULL OUTER JOIN

A **FULL OUTER JOIN** combines the behavior of left and right joins: it preserves all rows from both tables, whether or not they match. MySQL does not support a direct `FULL OUTER JOIN` keyword. A common workaround is to combine a `LEFT JOIN` and a `RIGHT JOIN` with `UNION`.

## Nested Queries

A **nested query** (or **subquery**) is a query placed inside another query. It is useful when one query identifies relevant records and another retrieves additional information about them.

In the example, the task is to find the names of employees who sold more than **$30,000 to a single client**. The `Works_With` table contains employee IDs and sales amounts, while the `Employee` table contains employee names.

### Step 1: Find qualifying employee IDs

```sql
SELECT works_with.emp_id
FROM works_with
WHERE works_with.total_sales > 30000;
```

Each `Works_With` row represents sales by one employee to one client, so the condition checks sales for an individual employee–client pair.

### Step 2: Use the IDs to retrieve employee names

Use `IN` to test whether each employee’s ID appears in the subquery’s results:

```sql
SELECT employee.first_name, employee.last_name
FROM employee
WHERE employee.emp_id IN (
    SELECT works_with.emp_id
    FROM works_with
    WHERE works_with.total_sales > 30000
);
```

The inner query produces qualifying IDs; the outer query returns the corresponding names. If an ID appears multiple times in the subquery, `IN` still treats it as a membership test, so duplicate IDs do not cause duplicate employee rows in the outer result.

![Chart at 03:15:13](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0058_03-15-14.jpg)

### Writing Nested Queries Clearly

1. **Identify where the needed information lives.** Sales amounts are in `Works_With`; names are in `Employee`.
2. **Write the inner query first.** Determine which employee IDs meet the sales condition.
3. **Use the inner result in the outer query.** Filter employees with `IN`.
4. **Qualify column names with table names** when useful, especially if tables share column names.

> **Key Rule:** A nested query can pass the result of one `SELECT` statement—such as a list of IDs—to another query that retrieves related information.

## Nested Queries (Subqueries)

A **nested query**, or **subquery**, is a query placed inside another query. The inner query supplies a value or set of values that the outer query uses to filter or retrieve rows.

> **Key Rule:** Break a nested query into its component queries first. Understand what the inner query returns, then determine how the outer query uses that result.

### Filter by a Set of Results with `IN`

Use `IN` when the subquery may return **multiple values**. The outer query keeps rows whose specified value matches any value in the subquery’s result.

**Example:** Find employees who made sales totaling more than 30,000, then return their names:

```sql
SELECT first_name, last_name
FROM employee
WHERE employee_id IN (
    SELECT employee_id
    FROM works_with
    GROUP BY employee_id
    HAVING SUM(total_sales) > 30000
);
```

- The inner query returns employee IDs for employees whose sales exceed 30,000.
- The outer query returns the names of employees whose IDs appear in that result.
- In the demonstrated database, the result includes Michael Scott and Stanley Hudson.

### Use a Scalar Subquery with `=`

When the inner query is expected to return **one value**, the outer query can compare a column with `=`.

**Example:** Find clients handled by the branch managed by Michael Scott, whose employee ID is 102:

```sql
SELECT client_name
FROM client
WHERE branch_id = (
    SELECT branch_id
    FROM branch
    WHERE mgr_id = 102
);
```

The inner query finds the branch ID for the branch whose `mgr_id` is 102. The outer query uses that branch ID to find matching clients.

### Choose Between `IN` and `=`

| Operator | Appropriate when the subquery returns | Example use |
|---|---:|---|
| `IN` | One or more values | Match an employee ID against a list of qualifying IDs |
| `=` | Exactly one value | Match a client’s branch ID to one manager’s branch |

> **Key Rule:** A scalar subquery used with `=` must return at most one value. If multiple matches are possible, use `IN` when multiple results are valid, or revise the query to identify a single result.

Adding `LIMIT 1` can restrict a result to one row, but it does not necessarily identify the *correct* row if multiple matches exist. Use it only when selecting one result is appropriate; add an `ORDER BY` when the choice should follow a defined rule.

### Understand Execution and Formatting

1. Identify the inner query and determine what it returns.
2. Check whether it returns a single value or a set of values.
3. Choose a compatible outer-query condition, such as `=` or `IN`.
4. Nest the inner query inside parentheses and remove its standalone semicolon.
5. Format and indent the subquery so the query structure is easy to read.

Conceptually, the database evaluates the inner query to obtain its result, then uses that result in the outer query.

> **Key Rule:** A nested query is one query informing another. Practice composing queries from smaller, understood parts before combining them.

## Deleting Rows with Foreign-Key Relationships

A **foreign key** links a row in one table to a row in another table. Deleting a referenced row can affect the relationship: the referencing row may otherwise contain a foreign-key value that no longer points to an existing row.

In the example, a branch’s `mgr_id` refers to an employee. If employee 102 (Michael Scott) is deleted, the branch’s `mgr_id` would refer to a missing employee unless the relationship’s delete behavior accounts for that deletion.

![Chart at 03:22:44](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0059_03-22-45.jpg)

### `ON DELETE SET NULL`

With **`ON DELETE SET NULL`**, deleting the referenced row sets the corresponding foreign-key value in the referencing row to `NULL`.

- Example: deleting the manager employee can set the branch’s `mgr_id` to `NULL`.
- The foreign-key column must permit `NULL` values.

### `ON DELETE CASCADE`

With **`ON DELETE CASCADE`**, deleting the referenced row automatically deletes rows that reference it through the foreign key.

- Example: deleting an employee could delete a branch row whose `mgr_id` references that employee.
- Cascades can remove dependent data, so they should be used only when that deletion behavior is intended.

| Delete action | Effect on referencing row | Main consideration |
|---|---|---|
| `ON DELETE SET NULL` | Keeps the row and clears its foreign-key value | The foreign-key column must allow `NULL` |
| `ON DELETE CASCADE` | Deletes the referencing row | May remove dependent data automatically |

![Chart at 03:23:58](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0060_03-23-59.jpg)

> **Key Rule:** `ON DELETE SET NULL` preserves the referencing row but removes its link; `ON DELETE CASCADE` removes the referencing row itself. Choose the action that matches the intended data-retention rules.

## Referential Actions: `ON DELETE SET NULL` and `ON DELETE CASCADE`

A **foreign key** links a row in one table to a row in another. A foreign key’s `ON DELETE` action specifies what happens to dependent rows when the referenced row is deleted.

| Action | Effect on dependent rows | Typical use |
|---|---|---|
| `ON DELETE SET NULL` | Sets the foreign-key value to `NULL` | The relationship is optional, and the foreign-key column allows `NULL` |
| `ON DELETE CASCADE` | Deletes the dependent row | The dependent row should not exist without the referenced row |

### `ON DELETE SET NULL`

In the example, the `branch.manager_id` column references `employee.emp_id`:

```sql
FOREIGN KEY (mgr_id) REFERENCES employee(emp_id)
ON DELETE SET NULL
```

When employee `102` (Michael Scott) was deleted, the database set references to that employee to `NULL`:

- The manager ID in the `branch` table became `NULL`.
- Employees whose `super_id` referenced Michael also had their supervisor IDs set to `NULL`, because that relationship was defined with `ON DELETE SET NULL`.

![Chart at 03:25:10](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0061_03-25-11.jpg)

> **Key Rule:** `ON DELETE SET NULL` requires the foreign-key column to permit `NULL` values.

### `ON DELETE CASCADE`

The `branch_supplier` table contains rows associated with a branch. Its `branch_id` foreign key was defined with `ON DELETE CASCADE`. Deleting branch `2` therefore deleted every supplier row whose `branch_id` was `2`.

![Chart at 03:27:41](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0062_03-27-42.jpg)

This action is appropriate when a dependent row has no useful meaning without its referenced row—for example, a supplier-to-branch association that should disappear when the branch is removed.

### Choosing Between the Actions

The `branch.manager_id` foreign key is not part of the branch table’s primary key, so it can be set to `NULL` if the column permits it. By contrast, `branch_supplier.branch_id` is part of that table’s primary key. A primary-key column cannot be `NULL`, so `SET NULL` is not valid for that column.

![Chart at 03:28:57](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0063_03-28-58.jpg)

> **Key Rule:** A foreign-key column that is part of a primary key cannot be set to `NULL`. Use a deletion policy compatible with the key and the relationship’s intended meaning.

Other policies—such as preventing deletion of the referenced row—may also be appropriate depending on the database design. Choose the action deliberately; cascading deletes can remove more data than intended.

## Triggers in MySQL

A **trigger** is SQL code that runs automatically when a specified database operation occurs, such as inserting, updating, or deleting a row. For example, a trigger could insert a record in another table when a row is deleted.

### Preparing to Create a Trigger

The tutorial creates a simple table for demonstration:

```sql
CREATE TABLE trigger_test (
    message VARCHAR(100)
);
```

The table is illustrative; it is not a requirement for using triggers.

The instructor prepares to define the trigger in the MySQL command-line client and selects the database with:

```sql
USE giraffe;
```

![Chart at 03:31:28](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0064_03-31-29.jpg)

### Why Change the Delimiter?

Trigger definitions can contain multiple SQL statements, each normally ending with a semicolon. MySQL’s command-line client needs a different delimiter while accepting the full trigger definition; otherwise, it may treat the first semicolon inside the trigger body as the end of the entire command.

The transcript introduces the delimiter change but ends before showing the trigger’s syntax or explaining the full definition. Further trigger details are therefore not covered here.

## MySQL Triggers

A **trigger** is a stored routine that MySQL runs automatically when a specified event occurs on a table. Triggers are useful for automating actions such as writing an audit entry whenever a row is inserted.

### Trigger Structure

A trigger specifies:

1. A **name**.
2. A **timing**: `BEFORE` or `AFTER`.
3. A **table event**: `INSERT`, `UPDATE`, or `DELETE`.
4. Whether it runs **for each row**.
5. A **body** containing the SQL statements to execute.

```sql
CREATE TRIGGER my_trigger
BEFORE INSERT ON employee
FOR EACH ROW
BEGIN
    INSERT INTO trigger_test
    VALUES ('added new employee');
END;
```

- `BEFORE INSERT ON employee` means the trigger runs before a row is inserted into `employee`.
- `FOR EACH ROW` means it runs once for every row affected by the statement.
- The statements between `BEGIN` and `END` make up the trigger body.

> **Key Rule:** A row-level trigger runs once per affected row—not just once per `INSERT`, `UPDATE`, or `DELETE` statement.

### Delimiters When Creating Triggers

MySQL normally uses a semicolon (`;`) to mark the end of a statement. A trigger body also contains semicolons, so a client may interpret the first semicolon inside the body as the end of the entire `CREATE TRIGGER` statement.

The MySQL client command `DELIMITER` temporarily changes the statement terminator. For example:

```sql
DELIMITER $$

CREATE TRIGGER my_trigger
BEFORE INSERT ON employee
FOR EACH ROW
BEGIN
    INSERT INTO trigger_test
    VALUES ('added new employee');
END$$

DELIMITER ;
```

- `$$` marks the end of the complete trigger definition.
- The semicolons inside `BEGIN ... END` still terminate statements in the trigger body.
- `DELIMITER` is a **client-side command**, not part of the trigger’s SQL definition. Some SQL editors do not support it, so the trigger may need to be created in a compatible MySQL client or terminal.

![Chart at 03:35:43](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0065_03-35-44.jpg)

### Test a Trigger

After creating the trigger, insert a row into the source table and query the table that the trigger writes to:

```sql
INSERT INTO employee (...) VALUES (...);

SELECT * FROM trigger_test;
```

If the trigger was created successfully, the insert into `employee` also creates the corresponding entry in `trigger_test`.

![Chart at 03:36:55](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0066_03-36-56.jpg)

## Using Values from the Inserted Row

Within an `INSERT` trigger, `NEW` refers to the row being inserted. Its columns can be referenced with `NEW.column_name`.

```sql
CREATE TRIGGER my_trigger1
BEFORE INSERT ON employee
FOR EACH ROW
BEGIN
    INSERT INTO trigger_test
    VALUES (NEW.first_name);
END;
```

For example, inserting an employee named Kevin causes the trigger to write the new employee’s first name to `trigger_test`.

> **Key Rule:** Use `NEW.column_name` to access values from the row being inserted. The destination table must have a compatible column count and data type for the values supplied.

## Conditional Logic in a Trigger

A trigger body can use conditional logic to choose an action based on the incoming row. The following example records a different message depending on the value of `sex`:

```sql
CREATE TRIGGER trigger2
BEFORE INSERT ON employee
FOR EACH ROW
BEGIN
    IF NEW.sex = 'male' THEN
        INSERT INTO trigger_test
        VALUES ('added male employee');
    ELSEIF NEW.sex = 'F' THEN
        INSERT INTO trigger_test
        VALUES ('added female employee');
    ELSE
        INSERT INTO trigger_test
        VALUES ('added other employee');
    END IF;
END;
```

The conditions are evaluated in order:

1. If `NEW.sex` is `'male'`, insert the male-employee message.
2. Otherwise, if it is `'F'`, insert the female-employee message.
3. Otherwise, insert the other-employee message.

When a female employee is inserted, the trigger’s conditional branch records the corresponding message.

![Chart at 03:39:26](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0067_03-39-27.jpg)

![Chart at 03:40:39](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0068_03-40-40.jpg)

> **Key Rule:** Conditional comparisons must match the values and format stored in the table. For example, `'F'` and `'female'` are different string values.

## Trigger Events and Timing

MySQL triggers can be associated with these table events:

| Event | Typical use |
|---|---|
| `INSERT` | Respond to a newly added row |
| `UPDATE` | Respond to a changed row |
| `DELETE` | Respond to a removed row |

Triggers can also run at different times:

| Timing | Meaning |
|---|---|
| `BEFORE` | Runs before the triggering row operation |
| `AFTER` | Runs after the triggering row operation |

Choose the timing according to when the automated action should occur. For example, an audit action may be designed to run after a row operation rather than before it.

## Managing Triggers

A trigger can be removed with `DROP TRIGGER`:

```sql
DROP TRIGGER my_trigger;
```

To avoid an error if the trigger does not exist, MySQL also supports:

```sql
DROP TRIGGER IF EXISTS my_trigger;
```

### Common Pitfalls

- **Using the wrong delimiter:** A semicolon inside the trigger body can prematurely end the trigger definition in a client that does not recognize a temporary delimiter.
- **Forgetting `FOR EACH ROW`:** Row-level triggers require this clause.
- **Using the wrong `NEW` value:** Refer to columns as `NEW.column_name` and ensure the column exists in the triggering table.
- **Mismatching stored values:** Conditional branches may not match if the database stores different codes or labels than expected.
- **Creating duplicate trigger names:** Use distinct names for different triggers, or remove an existing trigger before recreating it.
- **Overlooking accumulated effects:** If several triggers write to the same table, one row operation may produce multiple entries.

## ER Diagrams and Database Design

An **entity–relationship (ER) diagram** is a visual model of the data a database needs to store and the relationships among that data. It helps translate **business or storage requirements** into a planned **database schema**—the tables and attributes that will eventually be implemented.

ER diagrams commonly show:

- **Entities**: the kinds of objects being modeled
- **Attributes**: information recorded about each entity
- **Relationships**: how entities are associated
- **Participation**: whether entity instances must take part in a relationship

## Entities and Attributes

### Entities

An **entity** is an object or concept about which the database stores information. In a school database, `Student` and `Class` are examples.

In the notation used in this lesson, an entity is drawn as a **rectangle**.

![Chart at 03:44:23](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0069_03-44-24.jpg)

### Attributes

An **attribute** is a piece of information about an entity. For a `Student`, attributes might include a student ID, GPA, and name.

In this notation, attributes are drawn as **ovals** connected to their entity.

### Primary keys

A **primary key** is an attribute that uniquely identifies each record for an entity. For example, `student_id` identifies a particular student, while `class_id` identifies a particular class.

In the diagram, a primary-key attribute is shown as an attribute with its name **underlined**.

> **Key Rule:** A primary key must uniquely identify an entity instance; an attribute that may be shared by multiple instances is not sufficient.

## Special Attribute Types

### Composite attributes

A **composite attribute** can be divided into smaller attributes. For example, `name` could be represented by `first_name` and `last_name`.

The diagram connects the composite attribute to the entity, then connects its component attributes to it.

### Multivalued attributes

A **multivalued attribute** can have more than one value for a single entity instance. For example, a student may belong to several clubs.

In the notation used here, a multivalued attribute is shown with a **double oval**. By contrast, attributes such as student ID and GPA are typically single-valued for a student record.

### Derived attributes

A **derived attribute** can be calculated from other stored attributes rather than stored independently. For example, `has_honors` could be determined from a student’s GPA and the school’s honors threshold.

A derived attribute is shown as a **dashed oval**. It can be useful to include one in a diagram to document a value that can be calculated from stored data.

> **Key Rule:** A derived attribute describes information that can be computed from other attributes; it does not necessarily need to be stored as a separate value.

## Relationships Between Entities

A **relationship** describes how entities are associated. In the school example, a student **takes** a class. Relationships are often named with a verb and can be read from either entity’s perspective: a student takes a class, and a class is taken by students.

In the notation used here, a relationship is shown as a **diamond** connected to the participating entities.

![Chart at 03:48:03](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0070_03-48-04.jpg)

## Participation Constraints

**Participation** specifies whether entity instances are required to take part in a relationship.

| Diagram connection | Participation type | Meaning in the school example |
|---|---|---|
| Single line | **Partial participation** | A student may or may not take a class. |
| Double line | **Total participation** | Every class must be taken by at least one student. |

These constraints express assumptions about the modeled system. For example, total participation for `Class` rules out classes with no students enrolled.

![Chart at 03:48:39](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0071_03-48-40.jpg)

> **Key Rule:** Participation constraints describe whether involvement is optional or required. In this example, they do not specify how many classes a student may take or how many students may take a class.

## A Practical Modeling Sequence

1. Identify the **entities** the database must represent.
2. List the **attributes** needed for each entity.
3. Choose a **primary key** for each entity.
4. Mark attributes as **composite**, **multivalued**, or **derived** where appropriate.
5. Add **relationships** between entities and name them clearly.
6. Specify **participation constraints** to document which relationships are optional or mandatory.

An ER diagram organizes these decisions before the database schema is implemented, making data requirements and assumptions easier to review.

## ER Diagram Concepts

### Relationship Attributes

A **relationship attribute** describes an association between entities rather than either entity on its own.

For example, a student’s **grade** belongs to the relationship between a student and a class:

- A student can take a class and receive a grade for that class.
- The grade is not an inherent property of the student or the class.
- The grade is meaningful only for a particular student–class pairing.

![Chart at 03:50:33](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0072_03-50-34.jpg)

> **Key Rule:** Store an attribute on a relationship when its value depends on the specific association between entities.

### Participation Constraints

**Participation** indicates whether an entity must participate in a relationship:

- **Total participation:** Every instance of the entity must participate.
- **Partial participation:** Some instances may participate, while others do not.

For example, if every exam must belong to a class, exams have **total participation** in the class–exam relationship. If a class may have no exams, classes have **partial participation** in that relationship.

## Relationship Cardinality

### Meaning and Common Types

**Cardinality** describes how many instances of one entity may be associated with instances of another entity through a relationship. It helps capture business rules and informs database schema design.

| Cardinality | Meaning in a student–class example |
|---|---|
| **1:1** | Each student is associated with at most one class, and each class with at most one student. |
| **1:N** | One instance on one side may relate to many instances on the other; the reverse side is limited to one. |
| **M:N** | A student may take many classes, and a class may have many students. |

The direction of a **1:N** relationship matters. For example, “one branch has many employees” differs from “one employee works for many branches.”

> **Key Rule:** Read cardinality from both entity sides. Record the actual business constraint rather than assuming that a relationship is one-to-many or many-to-many.

Cardinality requirements affect how a conceptual model is converted into tables. For instance, a many-to-many relationship commonly requires an associative table in the relational schema.

## Weak Entities and Identifying Relationships

### Weak Entity

A **weak entity** cannot be uniquely identified by its own attributes alone and depends on another entity for identification and existence.

An **exam** can serve as an example: an exam belongs to a class and is not meaningful as a standalone record in this model.

### Identifying Relationship

An **identifying relationship** connects a weak entity to the entity on which it depends and helps identify the weak entity.

For example, an exam may be identified in the context of its class. A class identifier combined with an exam-specific identifier could distinguish one exam from another.

![Chart at 03:53:37](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0073_03-53-38.jpg)

### Participation Rule for Weak Entities

A weak entity must have **total participation** in its identifying relationship:

- Every exam must be associated with a class.
- A class does not necessarily need to have an exam.

ER notation varies. Weak entities are commonly shown with a **double rectangle**, and identifying relationships with a **double-lined relationship symbol**.

> **Key Rule:** A weak entity cannot exist independently in the model; it must be connected to its identifying owner.

## From Requirements to an ER Diagram

### Modeling Workflow

An ER diagram serves as an intermediate model between written business requirements and a database schema:

1. **Read the requirements** and identify the information the organization needs to store.
2. **Extract entities and attributes** from the described data.
3. **Identify relationships** between entities.
4. **Record constraints**, including cardinality and participation.
5. **Draw the ER diagram** as a conceptual model.
6. **Convert the diagram into a database schema.**

![Chart at 03:55:30](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0074_03-55-31.jpg)

### Example: Initial Company Requirements

The company requirements introduced in the lesson state that:

- The company is organized into **branches**.
  - Each branch has a unique number and a name.
  - Each branch has an employee who manages it.
- The company sells to **clients**.
  - Each client has a name and a unique number.
- The company has **employees**.
  - Each employee has a name, birthday, sex, salary, and a unique number.
  - An employee works for one branch at a time.

![Chart at 03:57:21](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0075_03-57-22.jpg)

| Candidate entity | Attributes stated in the requirements |
|---|---|
| **Branch** | Unique number, name |
| **Client** | Unique number, name |
| **Employee** | Unique number, name, birthday, sex, salary |

The requirements also identify relationships, including **employee works for branch**, **employee manages branch**, and **company sells to client**. Requirements should be represented as stated; where a constraint is unclear—such as whether one employee may manage multiple branches—it should be clarified rather than assumed.

## From Requirements to an ER Diagram

An **entity–relationship (ER) diagram** turns written data requirements into a conceptual model of the data a database must store. It identifies:

- **Entities**: the things the organization tracks.
- **Attributes**: facts recorded about each entity or relationship.
- **Relationships**: associations between entities.
- **Cardinality**: how many instances of one entity may be associated with another.
- **Participation**: whether an entity’s involvement in a relationship is mandatory or optional.

The ER diagram is a design step; converting it into a database schema comes afterward.

### Extracting entities and attributes

Look for important nouns in the requirements, then identify the facts recorded about each one. A **primary key** is an attribute that uniquely identifies an entity instance.

| Entity | Attributes identified in the requirements |
|---|---|
| **Branch** | Branch ID (primary key), branch name |
| **Client** | Client ID (primary key), client name |
| **Employee** | Employee ID (primary key), first name, last name, birthday, sex, salary |
| **Supplier** | Supplier name and product type are specified; a unique identifier is not specified in this excerpt |

![Chart at 03:59:46](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0076_03-59-47.jpg)

An employee’s **age** can be calculated from their birthday, so it is a **derived attribute** rather than a fact that must necessarily be stored. Storing the birthday and calculating age when needed avoids the age value becoming outdated.

> **Key Rule:** Prefer storing the underlying facts—such as a date of birth—and deriving values that can be calculated from them.

### Modeling relationships

Relationship names often come from verbs in the requirements: employees **work for** branches, employees **manage** branches, and branches **handle** clients. For each relationship, determine both its cardinality and participation constraints.

| ER concept | Meaning |
|---|---|
| **Cardinality** | The maximum number of related instances permitted, such as one employee per branch or many clients per branch |
| **Total participation** | Every instance of an entity must participate in the relationship |
| **Partial participation** | Some instances may participate, while others need not |

In the diagram conventions described, a **double line** indicates total participation and a **single line** indicates partial participation.

> **Key Rule:** Cardinality describes how many relationships are allowed; participation describes whether taking part is mandatory.

## Branch and Employee Relationships

### Employee works for a branch

The requirements say an employee can work for one branch at a time, while a branch can have multiple employees. This is a **one-to-many (1:N)** relationship from branch to employee.

- **Branch → Employees:** A branch may have many employees.
- **Employee → Branch:** An employee works for one branch at a time.
- **Participation assumption in the diagram:** The design treats both branches and employees as having total participation—every branch has employees, and every employee works for a branch.
- **Important qualification:** The requirement explicitly limits each employee to one branch, but does not explicitly state that every branch must have employees. Treating branch participation as mandatory is a design assumption that should be confirmed.

![Chart at 04:01:04](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0077_04-01-05.jpg)

### Employee manages a branch

Each branch is managed by one of the employees who work there. The requirements also call for recording the date the employee started as manager. That date belongs to the **Manages relationship**, because it describes the employee’s management of a particular branch.

| Constraint | Interpretation |
|---|---|
| Branch participation | Total: every branch must have a manager |
| Employee participation | Partial: an employee need not manage a branch |
| Cardinality | One employee manages a branch; an employee manages at most one branch, as modeled |

![Chart at 04:02:17](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0078_04-02-18.jpg)

**Modeling check:** The requirement says the manager must be an employee *who works at that branch*. A basic Manages relationship and a separate Works For relationship do not, by themselves, guarantee this constraint. The design must preserve and enforce that rule.

## Recursive Employee Relationship: Supervision

### Employees supervise other employees

**Supervision** is a **recursive relationship**: the Employee entity participates in a relationship with itself. The two roles should be distinguished—for example, **supervisor** and **supervisee**—even though both are employees.

- An employee has **at most one supervisor**.
- A supervisor may supervise **many employees**.
- “At most one” allows an employee to have no supervisor; the requirement does not say that supervision is mandatory.
- A supervisor may supervise employees at other branches as well as at their own branch.

This is a **one-to-many** relationship from supervisor to supervisee.

> **Key Rule:** In a recursive relationship, name each role clearly so the two uses of the same entity are not confused.

## Branch and Client Relationships

### Branch handles client

A branch may handle multiple clients, but a client may be handled by only one branch at a time. This is a **one-to-many (1:N)** relationship from branch to client.

| Entity | Participation described in the design |
|---|---|
| **Client** | Total: every client must be handled by a branch |
| **Branch** | Partial: a branch may handle no clients |

The distinction allows for branches—such as corporate or research locations—that do not serve clients.

## Employee and Client Relationships

### Employees work with clients

Employees can work with clients handled by their branch, and multiple employees may work with the same client. This establishes a relationship between Employee and Client that can be **many-to-many (M:N)**:

- An employee may work with multiple clients.
- A client may work with multiple employees.
- The relationship is constrained by the rule that employees work with clients controlled by their branch.

The requirements also say to track the dollar value of products each employee sells to each client. That amount is associated with the **employee–client relationship**, not solely with the employee or solely with the client: the same employee and client can have their own sales value.

> **Key Rule:** If a fact describes an association between two entities—such as how much one employee sells to one client—model it as an attribute of their relationship.

## Supplier Requirements and Modeling Checklist

### Branches and suppliers

The requirements state that many branches work with suppliers, and one supplier may supply multiple branches. This indicates a **many-to-many relationship** between Branch and Supplier. Supplier name and product type are specified as supplier-related information.

### Review the model before converting it to tables

1. **Check entity identity:** Each entity should have an attribute that uniquely identifies its instances.
2. **Check relationship limits:** Translate phrases such as “one at a time,” “at most one,” and “many” into cardinality constraints.
3. **Check optionality:** Distinguish mandatory participation from optional participation; do not infer it silently.
4. **Place attributes appropriately:** Put facts about an association—such as manager start date or employee–client sales value—on the relationship.
5. **Flag cross-relationship rules:** Ensure constraints such as “a branch manager must work at that branch” are represented or enforced.
6. **Separate conceptual design from implementation:** The ER diagram describes the required data and rules; the next step is translating it into a database schema.

## Converting an ER Diagram into a Relational Schema

An **ER diagram** captures entities, attributes, relationships, cardinalities, and participation constraints. Converting it to a **relational schema** means translating that information into tables, columns, primary keys, and foreign keys.

![Chart at 04:07:54](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0079_04-07-55.jpg)

### Mapping Rules at a Glance

| ER component | Relational mapping |
|---|---|
| Regular entity | Create a table with its simple attributes |
| Composite attribute | Store its component attributes, not the composite attribute itself |
| Weak entity | Create a table whose primary key combines its owner’s key with its partial key |
| Binary 1:1 relationship | Put one entity’s key as a foreign key in the other table; favor the side with total participation |
| Binary 1:N relationship | Put the key from the “1” side in the table on the “N” side |

> **Key Rule:** Relationship cardinality determines where foreign keys go. For a 1:N relationship, the foreign key belongs on the N side.

## 1. Map Regular Entity Types

Create one table for each **regular entity**. Include its simple attributes as columns and designate its primary key.

In this example, the regular entities are:

- **Employee** — `employee_id`, `first_name`, `last_name`, `birthdate`, `sex`, `salary`
- **Branch** — branch attributes, including `branch_id`
- **Client** — client attributes, including the client’s key

A **composite attribute** is represented by its component attributes. For example, rather than storing a single `name` column, store `first_name` and `last_name`.

![Chart at 04:09:45](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0080_04-09-46.jpg)

> **Key Rule:** Decompose composite attributes into their simple components when defining table columns.

## 2. Map Weak Entity Types

A **weak entity** depends on an owner entity for identification. Create a table containing:

1. The weak entity’s simple attributes.
2. The owner entity’s primary key as a foreign key.
3. A primary key made from the owner’s key and the weak entity’s **partial key**.

In the example, **Branch Supplier** is identified in the context of a branch:

| Branch Supplier column | Role |
|---|---|
| `branch_id` | Foreign key to `Branch`; part of the primary key |
| `supplier_name` | Partial key; part of the primary key |
| `supply_type` | Regular attribute |

The composite primary key is **(`branch_id`, `supplier_name`)**. This allows the same supplier name to appear for different branches while distinguishing each branch’s supplier record.

![Chart at 04:10:59](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0081_04-11-00.jpg)

> **Key Rule:** A weak entity’s key is generally the owner’s primary key plus the weak entity’s partial key—not every attribute in the weak entity.

## 3. Map Binary 1:1 Relationships

A **binary relationship** connects two entity types. For a 1:1 relationship, place one entity’s primary key as a foreign key in the other entity’s table. Prefer the table for the entity with **total participation** in the relationship.

In the example, each branch is managed by one employee, and each employee manages one branch. Because **Branch** has total participation in `Manages`, add the employee’s key to `Branch`:

```text
Branch.manager_id → Employee.employee_id
```

This records the manager for each branch.

### Implementation considerations

- Add a **`UNIQUE` constraint** to the foreign key if the database must enforce the 1:1 cardinality.
- If participation is total, the foreign key should generally be **`NOT NULL`**.
- If both sides have the same participation status, choose the placement that best fits the design.

> **Key Rule:** Favor the total-participation side when choosing where to store a 1:1 relationship’s foreign key.

![Chart at 04:12:15](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0082_04-12-16.jpg)

## 4. Map Binary 1:N Relationships

For a **1:N relationship**, place the primary key from the “1” side as a foreign key in the table on the “N” side.

| Relationship | “1” side | “N” side | Foreign key placement |
|---|---|---|---|
| Branch has employees | Branch | Employee | `Employee.branch_id` |
| Branch handles clients | Branch | Client | `Client.branch_id` |
| Employee supervises employees | Supervisor (Employee) | Supervised employees (Employee) | `Employee.super_id` |

The supervision relationship is a **recursive relationship**: both sides are instances of the `Employee` entity. The `super_id` column references another row in the same table.

![Chart at 04:14:11](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0083_04-14-12.jpg)

> **Key Rule:** For 1:N, store the “1” side’s key in the “N” side’s table. Do not create a separate relationship table for a basic 1:N relationship unless additional design requirements call for it.

## Relationship Attributes and Further Mapping

The ER diagram also includes **Works With**, an employee–client relationship with a relationship attribute recording the dollar value of sales. That attribute belongs to the relationship, not exclusively to either entity.

Because an employee can work with many clients and a client can work with many employees, this is a **many-to-many (M:N)** relationship. Its mapping requires a separate relationship table; the exact conversion is not covered in this segment.

## Common Mapping Errors

- **Putting a 1:N foreign key on the wrong side:** It belongs on the N side.
- **Using all weak-entity attributes as the primary key:** Use the owner’s key plus the partial key.
- **Storing a composite attribute as one indivisible column:** Store its simple components instead.
- **Assuming a foreign key alone enforces every ER constraint:** Use constraints such as `UNIQUE` and `NOT NULL` where needed to preserve cardinality and participation.

## Mapping Many-to-Many Relationships

### Create a Junction Table

A **many-to-many (M:N) relationship** exists when multiple instances of one entity can be associated with multiple instances of another. For example, a client can work with multiple employees, and an employee can work with multiple clients.

Map an M:N relationship by creating a new relation (table):

1. Include the primary key of each participating entity.
2. Use the pair of keys as the junction table’s **composite primary key**.
3. Make each key a foreign key referencing its original entity table.
4. Include any attributes that belong to the relationship itself.

| Table | Key structure | Other attributes |
|---|---|---|
| `Works_On` | `emp_id` + `client_id` as a composite primary key; both are also foreign keys | `total_sales` |

The relationship attribute `total_sales` belongs in `Works_On` because it describes the employee–client association, not either entity by itself.

> **Key Rule:** Store an M:N relationship in a separate junction table containing the participating entities’ keys and any relationship attributes.

## Foreign Keys and Relationship Arrows

### Show How Relations Connect

A schema diagram may use arrows to show which primary key each foreign key references. For example:

- `Employee.super_id` references `Employee.emp_id`, representing a supervisor relationship within the same table.
- `Employee.branch_id` references `Branch.branch_id`.
- The keys in `Works_On` reference the corresponding employee and client records.

![Chart at 04:17:18](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0084_04-17-19.jpg)

These arrows help make relationships explicit, but diagrams can become difficult to read as the number of tables grows.

## From ER Diagram to Database Schema

### Relations Become Tables

An **ER diagram** represents entities, relationships, and attributes. Mapping it into relations produces a relational schema: a set of tables, their columns, and their keys.

For example:

- An `Employee` table stores employees and may include a `super_id` foreign key for the reporting structure.
- A `Branch` table stores branch details.
- A `Client` table stores clients and can include a `branch_id` foreign key when each client is associated with a branch.
- A `Works_On` table represents the M:N relationship between employees and clients.
- Other relations, such as a supplier-related table, can represent additional parts of the design.

![Chart at 04:18:30](screenshots/sql-tutorial-full-database-course-for-beginners/frame_0085_04-18-31.jpg)

Once the schema is implemented and populated, foreign keys connect records across tables. For instance, an employee’s `branch_id` can identify the branch where that employee works.

## Using ER Diagrams in Database Design

### When They Help

An ER diagram is not mandatory for every database. A very small, straightforward design may be mapped directly. For more involved requirements, however, an ER diagram provides a structured way to move from a description of the data to a relational schema.

A typical design workflow is:

1. Identify the requirements and the data that must be stored.
2. Model entities, attributes, and relationships in an ER diagram.
3. Map the diagram into relations using the appropriate rules.
4. Implement those relations as database tables with primary and foreign keys.
5. Populate the tables with data.

### Practice and Scope

The mapping rules apply broadly, but more advanced diagrams—such as those with nonbinary relationships—require additional considerations beyond the basic cases covered here. Repeated practice helps build skill in both designing ER diagrams and translating them into schemas.
