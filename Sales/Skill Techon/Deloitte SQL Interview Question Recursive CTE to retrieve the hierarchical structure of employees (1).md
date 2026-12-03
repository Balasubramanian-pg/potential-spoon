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

**[3:07]** terminates when it has returned all the

**[3:09]** results.

**[3:12]** Now for this query

**[3:14]** let's write the solution step by step.

**[3:17]** So first we are going to find out the

**[3:19]** employees who have null manager ids. So

**[3:23]** in order to find out the top level

**[3:27]** employees.

**[3:29]** So for that we'll write select. We want

**[3:32]** employee ID, manager ID and employee

**[3:34]** name. So let's copy this and paste it

**[3:36]** here.

**[3:38]** So we want employee ID, manager ID,

**[3:41]** employee name, comm, one as level. So

**[3:46]** one is level because the employees who

**[3:50]** will have null manager ids, they will

**[3:53]** have the highest level. So we want to

**[3:56]** select from employees table

**[4:02]** where

**[4:05]** manager ID is null. So manager ID

**[4:10]** let's paste it here is null. Now let's

**[4:14]** run this query and check.

**[4:18]** So here we are getting Alice who has

**[4:20]** null manager ID and the level is now

**[4:23]** one. So this is our top level employee.

**[4:27]** The employee which is at the top of the

**[4:30]** hierarchy.

**[4:32]** Now this whole query will put it under a

**[4:35]** city. So which will be a recursive city.

**[4:39]** So

**[4:41]** recursive.

**[4:43]** Let's give the table name as employees

**[4:48]** city

**[4:50]** as. Let's put the bracket.

**[4:54]** So this whole thing will be inside the

**[4:56]** bracket. So this is our recursive CTE.

**[5:00]** Now let's write the query for the

**[5:03]** employees who have a valid manager ids

**[5:06]** who or we can say that who doesn't have

**[5:08]** a null manager ID.

**[5:11]** So for that we are going to write

**[5:16]** select. So here we are going to use two

**[5:20]** tables. We are going to use inner join

**[5:23]** for the employees table and we are going

**[5:25]** to join the table on this table which we

**[5:28]** have created employees city. So let's

**[5:30]** write storm

**[5:33]** employees

**[5:35]** as

**[5:37]** P

**[5:39]** energy

**[5:43]** this employee city table

**[5:47]** as

**[5:50]** C.

**[5:52]** Now let's write our select statement. So

**[5:55]** we want E dot employee ID

**[6:01]** comma

**[6:03]** we want all this actually. So let's copy

**[6:05]** this.

**[6:07]** Let's copy. Let's paste it here. So we

**[6:11]** want E dot employee ID, E dot manager

**[6:14]** ID, E dot employee name

**[6:18]** and C dot level. So let's remove this C

**[6:23]** do.

**[6:25]** plus 1 from employee S. Then we'll be

**[6:31]** inner joining the tables with employees

**[6:33]** city SC

**[6:36]** on. Now we'll be writing the condition

**[6:38]** on which we want to inner join the two

**[6:41]** tables. So we want to join them on E dot

**[6:46]** manager ID.

**[6:50]** Let's paste it here. equal to

**[6:53]** P dot employee id.

**[6:57]** Now employee id. So here we need to put

**[7:00]** a bracket.

**[7:02]** Now we are going to write the select

**[7:03]** statement. Select

**[7:05]** start from

**[7:08]** the employees city table. Let's copy

**[7:10]** this here. Now let's run our query.

**[7:15]** Okay. Now we got our output. So we have

**[7:18]** employee ID, manager ID, employee name

**[7:21]** and level. So for Ellis the level is one

**[7:24]** because the manager ID is null. For Bob

**[7:28]** the level is two because the manager ID

**[7:30]** is one. For Charlie also level is two

**[7:33]** because one is the manager ID. So for

**[7:35]** Bob and Charlie the manager is Alice. So

**[7:40]** in the same way all these outputs are

**[7:42]** there. So this is how we can do it using

**[7:45]** recursive city. So now let's understand

**[7:50]** this query one by one. So this whole

**[7:52]** query with recursive employee city. So

**[7:55]** this is the initial city or we can say

**[7:58]** best case. So this first part of the

**[8:01]** city it's also known as the base case.

**[8:05]** It selects all employees who have null

**[8:08]** as their manager ID. meaning they are

**[8:11]** the top level employees. In this case,

**[8:14]** Lis it assigns a level value of one to

**[8:18]** this employees representing the top

**[8:20]** level of the hierarchy.

**[8:23]** So the result of the basis only Ellis is

**[8:26]** selected with level equal to one. Now

**[8:30]** the next part so this second part of the

**[8:33]** query is the recursive test. It uses the

**[8:37]** result of the previous city starting

**[8:39]** with lis in the best case and joins it

**[8:43]** with the employees table. Again the join

**[8:46]** condition on E dot manager ID equal to C

**[8:49]** dot employee ID ensures that it selects

**[8:52]** all employees who report to the

**[8:54]** employees already retrieved.

**[8:57]** Example employees whose manager ID

**[9:00]** matches the employee ID of those already

**[9:03]** processed.

**[9:04]** It increments the level by one each time

**[9:07]** the recursion goes one step deeper into

**[9:10]** the hierarchy. The first recursive call

**[9:12]** find employees who report to Alice, Bob

**[9:15]** and Charlie level two. Second recursive

**[9:17]** call find employees who report to Bob,

**[9:20]** David and Eve, level three. And

**[9:22]** employees who report to Charlie, Frank

**[9:25]** level three. Third recursive call find

**[9:28]** employees who report to David.

**[9:30]** Grace level equal to four. The recursion

**[9:34]** stops when there are no more employees

**[9:37]** to process.

**[9:38]** Now this part it selects all the rows

**[9:41]** returned by the recursive city. It shows

**[9:44]** the entire hierarchy of employees along

**[9:47]** with their level in the hierarchy. So

**[9:49]** this is how we have find out the

**[9:53]** solution for this query using the

**[9:55]** recursive city. I hope you got an idea

**[9:58]** of how to use recursive CT. If you have

**[10:01]** any questions regarding this or any

**[10:04]** other SQL question which you want to

**[10:06]** solve us, you can put it in the comment

**[10:08]** section. We'll look into it and answer

**[10:10]** it accordingly. Thank you for watching.

**[10:13]** We'll see you in the next