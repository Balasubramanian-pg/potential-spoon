# Deloitte SQL Interview Question | Recursive CTE to retrieve the hierarchical structure of employees

Video ID: y972b2GHcOA
Source: https://www.youtube.com/watch?v=y972b2GHcOA

---

**[0:00]** Hello and welcome to skill techathon.

**[0:02]** This is SQL interview questions and

**[0:04]** answer series. Today we are going to

**[0:07]** look into one of the interview questions

**[0:09]** where we have been given an input table

**[0:11]** and the expected table

**[0:14]** and the query is to write an SQL query

**[0:17]** using a recursive city to retrieve the

**[0:20]** hierarchal structure of employees. So we

**[0:24]** have been given an employee ID, manager

**[0:26]** ID, employee name in the input table and

**[0:31]** in the expected output we want employee

**[0:33]** ID, manager ID, employee name with the

**[0:36]** level. So the levels are the hierarchal

**[0:39]** level of the employee with the top level

**[0:42]** employees. Example, the CEO is at level

**[0:45]** one and employees further down the

**[0:47]** hierarchy at higher levels.

**[0:51]** So we need to sort the output by level

**[0:54]** as well within each level by employee

**[0:56]** ID. So let's go to SQL and check how we

**[1:00]** can do it. Okay, I have already written

**[1:03]** the query to create the table and insert

**[1:05]** the value. So we are creating a table

**[1:07]** employees with employee ID as the

**[1:09]** primary key then manager ID then

**[1:12]** employee name. Let's run this query.

**[1:18]** Now let's insert the values into the

**[1:21]** table.

**[1:23]** Now let's check our table.

**[1:26]** So we have created this table with seven

**[1:29]** employees, seven employee ids with

**[1:32]** different manager ids and the employee

**[1:34]** names.

**[1:36]** Now let's try to write the solution for

**[1:39]** this query. Before writing the solution,

**[1:44]** let's look into the data so that it will

**[1:46]** be clear to us how we could go forward

**[1:49]** with the solution. So here in Alice, the

**[1:53]** manager ID is null, which means Ellis is

**[1:55]** the CEO and the top level employee with

**[1:59]** no manager ID. For Bob, the manager ID

**[2:02]** is one, which means Bob reports to

**[2:04]** Ellis. For Charlie as well, it's one. So

**[2:08]** Charlie also reports to Alice. Now for

**[2:12]** David the manager ID is two which means

**[2:17]** David reports to Bob with the manager ID

**[2:20]** two with the employee ID two. Now for if

**[2:26]** the manager ID is two which means Eve

**[2:28]** also reports to Bob. For Frank the

**[2:32]** manager ID is three which means Frank

**[2:35]** reports to Charlie. Now for grace the

**[2:38]** manager ID is four which means grace

**[2:42]** reports to David. Now let's write our

**[2:46]** solution using recursive city as it is

**[2:49]** mentioned in the query. So before

**[2:52]** writing it so what's a recursive city?

**[2:55]** So a recursive city references itself

**[2:58]** during the execution.

**[3:01]** It runs a subset of the result. then it

**[3:04]** recursively references itself and

**[3