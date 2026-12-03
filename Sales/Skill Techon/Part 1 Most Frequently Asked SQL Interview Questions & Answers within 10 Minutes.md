# Part 1 Most Frequently Asked SQL Interview Questions & Answers within 10 Minutes

Video ID: oRNjBDjk1N0
Source: https://www.youtube.com/watch?v=oRNjBDjk1N0

---

**[0:01]** Hello and welcome to skill techathon.

**[0:04]** This is part one of most frequently

**[0:06]** asked SQL interview questions and

**[0:09]** answers. First, what is SQL? So, SQL

**[0:14]** stands for structured query language. It

**[0:17]** is a standard programming language used

**[0:20]** to manage and manipulate relational

**[0:22]** databases. It enables users to create,

**[0:26]** read, update and delete data as well as

**[0:30]** manage database structure and control

**[0:32]** access.

**[0:35]** Question number two, what are the

**[0:36]** different types of SQL commands?

**[0:39]** SQL offers different commands. There are

**[0:42]** five types of SQL commands. First one is

**[0:45]** DDL, data definition language. DDL

**[0:49]** commands helps us to define or modify

**[0:52]** the structure of a database. For

**[0:55]** example, the commands include create,

**[0:57]** alter, drop. The command create is used

**[1:00]** to create new database objects. For

**[1:03]** example, tables, views, schemas.

**[1:07]** Alter. Alter command is used to modify

**[1:10]** existing database structure. For

**[1:12]** example, add or remove columns.

**[1:17]** Drop

**[1:18]** the command drop is used to delete

**[1:21]** database objects completely. If you use

**[1:24]** drop command, it will delete the table

**[1:26]** as well as the structure of the table.

**[1:30]** Next one is DML, data manipulation

**[1:32]** language. So data manipulation language

**[1:35]** commands deal with data manipulation

**[1:37]** within tables. For example, we have

**[1:40]** insert, update, delete. Insert command

**[1:43]** adds new rows of data to a table. Update

**[1:48]** modifies existing data in a table.

**[1:51]** Whereas delete command is used to remove

**[1:54]** specific rows from a table. Next one is

**[1:58]** DQL data query language.

**[2:01]** DQL command is used specifically for

**[2:04]** quering data. For example, we use select

**[2:07]** command. So select is used to retrieve

**[2:09]** datas from table.

**[2:13]** Next one is DCL, data control language.

**[2:17]** So data control language commands helps

**[2:20]** us to manage access and permissions. For

**[2:23]** example, we have grant and revoke in

**[2:25]** DCL. Grant is used to give users

**[2:28]** permission on database objects. For

**[2:30]** example, if you use grant select on

**[2:33]** students to user one. So what this will

**[2:37]** do is this will grant select access to

**[2:40]** user one. Revoke removes permissions

**[2:44]** from the user. So so whatever access we

**[2:47]** gave to the users using grant command

**[2:51]** that can be revoked or removed using

**[2:53]** revoke command. Next one is TCL

**[2:56]** transaction control language. TCL

**[2:59]** commands are used to manage database

**[3:01]** transactions.

**[3:03]** For example, we have in TCL commit roll

**[3:05]** back save point. Commit is used to save

**[3:09]** all changes made in the current

**[3:10]** transaction permanently.

**[3:14]** Roll back roll back is used to undo the

**[3:17]** changes in the current transaction

**[3:20]** whereas save point is used to set a save

**[3:24]** point within a transaction for partial

**[3:27]** roll backs.

**[3:29]** Question number three is what is the

**[3:31]** primary key? A primary key is a unique

**[3:34]** identifier for a record in a database

**[3:37]** table. It ensures that no two rows have

**[3:41]** the same value in the specified column

**[3:43]** or columns and prevent null values.

**[3:47]** Question number four, what is a foreign

**[3:49]** key? A foreign key is a column or a set

**[3:52]** of columns in one table that stabilizes

**[3:56]** a link to the primary key in another

**[3:59]** table. It is used to maintain reference

**[4:03]** and integrating between two tables.

**[4:06]** Question number five, what is the

**[4:08]** difference between where and having?

**[4:12]** So where close is used to filter rows

**[4:15]** before any grouping occurs and it is

**[4:18]** used with individual rows whereas having

**[4:22]** filters group of rows after grouping is

**[4:25]** done. It is used with an aggregate

**[4:28]** functions.

**[4:29]** Question number six, what is the

**[4:31]** difference between delete and truncate?

**[4:35]** So delete remove rows one by one and it

**[4:39]** can be specified with a wear clause and

**[4:42]** it is reversible with roll back. So

**[4:46]** whenever we are using delete we use a

**[4:48]** wear clause to tell the system to remove

**[4:51]** the rows which met some conditions in

**[4:53]** the wear clause.

**[4:55]** truncate whereas it removes all rows and

**[4:58]** it is very much faster than delete and

**[5:00]** but it is irreversible.

**[5:03]** You can't reverse it using roll back.

**[5:07]** Now one more thing delete is almost

**[5:10]** similar to truncate if you don't use

**[5:12]** where close. So if you don't use a wear

**[5:16]** close in delete it will remove all the

**[5:18]** rows in the table. One common thing

**[5:20]** between delete and truncate is they're

**[5:22]** removing rows from the table.

**[5:25]** It doesn't delete the or remove the

**[5:28]** structure of the table. Question number

**[5:31]** seven, what is a join in SQL? A join in

**[5:35]** SQL is used to combine rows from two or

**[5:38]** more tables based on a related column.

**[5:41]** It helps retrieve data that spans

**[5:44]** multiple table. There are various types

**[5:47]** of joins. Inner join, left join, right

**[5:50]** join, full outer join, cross join. We'll

**[5:53]** be looking into all these types of

**[5:55]** joints later in our videos.

**[5:59]** Question number eight. What is the

**[6:00]** difference between care and verare? Care

**[6:03]** is a fixed length data type that stores

**[6:07]** a predefined number of characters.

**[6:10]** Unused space is padded with blanks. For

**[6:14]** example, if you write care five inside

**[6:17]** the bracket, it always stores five

**[6:19]** characters even for shorter inputs.

**[6:23]** Whereas verare is a variable length data

**[6:26]** type that stores only the actual input

**[6:29]** length up to a defined limit. For

**[6:33]** example, verare in the bracket five if

**[6:36]** you write it stores exactly what is

**[6:38]** input up to five characters without

**[6:41]** padding. Question number nine. What is

**[6:44]** the use of like operator? The like

**[6:46]** operator in SQL is used to search for a

**[6:49]** specified pattern in a column. It is

**[6:53]** often used with wildcard characters like

**[6:56]** percentile symbol. So percentile symbol

**[6:59]** represents zero, one or multiple

**[7:01]** characters

**[7:03]** like here in this example we used select

**[7:05]** star from employees where name like J

**[7:08]** percentile. So in the name column all

**[7:11]** the employees whose name starts with J

**[7:15]** will be taken for the output. Underscore

**[7:19]** represents

**[7:20]** a single character. So it will match

**[7:23]** with a single character only. So if we

**[7:26]** write select star from employees where

**[7:28]** name like underscore

**[7:31]** J percentile

**[7:33]** it will mean that they want the names

**[7:36]** with J as the second character. Question

**[7:41]** number 10. What is the default sorting

**[7:43]** order in SQL? So the default sorting

**[7:46]** order in SQL is ascending.

**[7:49]** So if you use order by close if you

**[7:52]** don't mention anything by default SQL

**[7:55]** will take it in a ascending order. If

**[7:58]** you want in descending order you need to

**[8:00]** use dc in order by close then only it

**[8:04]** will sort the output in descending order

**[8:07]** based on the column you mentioned. Thank

**[8:10]** you. We'll see you in the next video

**[8:12]** with some more most frequently asked SQL

**[8:15]** interview questions and answers.