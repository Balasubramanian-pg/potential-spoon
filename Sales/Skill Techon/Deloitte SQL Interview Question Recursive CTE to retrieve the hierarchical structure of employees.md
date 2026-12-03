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