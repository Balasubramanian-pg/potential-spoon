# Part 2 Most Frequently Asked SQL Interview Questions & Answers within 10 Minutes

Video ID: eybLzE2Borw
Source: https://www.youtube.com/watch?v=eybLzE2Borw

---

**[0:01]** Hello and welcome to skill techathon.

**[0:03]** This is part two of most frequently

**[0:06]** asked SQL interview questions and answer

**[0:08]** series.

**[0:10]** Question number 11. What are indexes in

**[0:12]** SQL? Indexes in SQL are data structures

**[0:16]** that improve the speed of data retrieval

**[0:19]** operations on a table by creating a

**[0:23]** quick lookup for specified columns.

**[0:26]** There are two types of SQL indexes.

**[0:28]** clustered index and non-clustered index.

**[0:33]** Clustered index sorts and stores data

**[0:35]** rows in the table based on the index

**[0:38]** key. Each table can have only one

**[0:41]** whereas non-clustered index stores

**[0:44]** pointers to the actual data allowing

**[0:47]** multiple key per table. Question number

**[0:50]** 12. What is a subquery? A subquery is a

**[0:53]** query nested inside another SQL query.

**[0:57]** It is used to perform operations that

**[1:00]** depend on the results of another query.

**[1:03]** There are various types of subqueries

**[1:06]** like correlated subquery. It depends on

**[1:09]** values from the outer query and is

**[1:11]** evaluated for each row.

**[1:15]** Then non-correlated subquery. So

**[1:18]** non-correlated subqueries are

**[1:20]** independent of the outer queries. Then

**[1:22]** there are single row subquery as well

**[1:25]** which returns a single value. For

**[1:27]** example, it is used with the equal to

**[1:29]** operator less than or greater than

**[1:31]** operator. Multiple row subquery which

**[1:34]** returns multiple rows. For examples,

**[1:36]** they're used with in, any, all operator.

**[1:40]** Then we have scalar subquery as well

**[1:43]** which returns a single value and can be

**[1:45]** used in select, where or having closes.

**[1:49]** Question number 13. What is a view? So a

**[1:53]** view is a virtual table in SQL which is

**[1:56]** based on the result of a select query.

**[1:59]** Now view doesn't store data but displays

**[2:03]** data from one or more underlying tables.

**[2:07]** Views are used for simplifying complex

**[2:10]** queries which improves security and

**[2:14]** presenting specific data to users.

**[2:17]** Question number 14. What is the

**[2:19]** difference between union and union all?

**[2:22]** So union it combines result of two

**[2:25]** queries and removes duplicate rows.

**[2:28]** However, union all combines result of

**[2:30]** two queries without removing duplicates

**[2:33]** and it returns all rows.

**[2:36]** Question number 15, what is

**[2:38]** normalization?

**[2:40]** So normalization is the process of

**[2:42]** organizing a database to reduce

**[2:45]** redundancy and improve data integrity.

**[2:49]** So there are various types like 1F 1 F

**[2:53]** stands for first normal form which

**[2:55]** eliminates duplicate columns and ensures

**[2:58]** atomic values.

**[3:00]** 2NF stands for second normal form. It

**[3:04]** removes partial dependencies and ensures

**[3:08]** each non-key column depends on the

**[3:11]** entire primary key. When 3NF which

**[3:15]** stands for third normal form, it removes

**[3:18]** transitive dependencies and non-key

**[3:21]** columns depend only on the primary key.

**[3:24]** Then we have BC and F which stands for

**[3:28]** bias code normal form. It ensures strict

**[3:32]** dependency on super case.

**[3:35]** Question number 16. What is

**[3:37]** denormalization?

**[3:39]** So denormalization is the process of

**[3:42]** combining normalized tables to improve

**[3:46]** read performance by reducing the need

**[3:48]** for joins. It involves adding redundancy

**[3:52]** or grouping data to simplify queries and

**[3:56]** it's often used in data warehousing.

**[3:59]** Number 17,

**[4:00]** how to fetch the current date in SQL. So

**[4:04]** we can use like in MySQL and posgress

**[4:07]** you can use select car date. Then in SQL

**[4:11]** server you can use select get date that

**[4:14]** function or in Oracle you can use select

**[4:17]** sys from dual. Question number 18. What

**[4:21]** is a stored proced