# KPMG SQL Interview Question | Employee Hierarchy | Recursive CTE for Organizational Structure"

Video ID: acymS4qU5J8
Source: https://www.youtube.com/watch?v=acymS4qU5J8

---

**[0:01]** Hello and welcome to skill techathon.

**[0:03]** This is SQL interview questions and

**[0:05]** answer series. Today we are going to

**[0:07]** look into one of the SQL interview

**[0:09]** question. So the question is we need to

**[0:12]** write a SQL query to display the entire

**[0:16]** employee reporting hierarchy using a

**[0:19]** recursive city and showing each

**[0:21]** employees level in the hierarchy. So we

**[0:24]** have been given an input table. We have

**[0:27]** id, name, designation and manager ID.

**[0:31]** Now wherever the manager ID is null,

**[0:33]** right? So for CEO manager ID is null. It

**[0:37]** means that Ellis is at the highest level

**[0:41]** one in the organization. In the expected

**[0:43]** output, we have ID, name, designation,

**[0:46]** manager ID and level. As I explained,

**[0:49]** Ellis is at the highest level one as she

**[0:52]** has no manager ID. Then Bob is the CTO

**[0:56]** with manager ID 1. So manager ID 1 means

**[0:59]** Ellis. So Ellis has ID 1. So Bob is at

**[1:04]** level two. Then Charlie CFO also has

**[1:08]** manager ID 1. So the ID 1 is Ellis. So

**[1:13]** the level of Charlie is two. Then we

**[1:16]** have David, engineering manager. Manager

**[1:18]** ID 2 means Bob is the manager of David.

**[1:22]** So David is at level three. In the same

**[1:25]** way, all the other employees have been

**[1:28]** defined level based on the manager ID.

**[1:30]** So let's go to SQL and check how we can

**[1:33]** do it practically. I've already written

**[1:35]** the query to create the table, insert

**[1:37]** the values. So we are creating an

**[1:39]** employee table then inserting data into

**[1:42]** it. Let's check our table. Select start

**[1:46]** from employees. Let's run this.

**[1:50]** So this is our table input table. We

**[1:53]** have ID, name, designation and manager.

**[1:56]** As I explained in the presentation, we

**[1:58]** have Ellis whose ID is one doesn't have

**[2:02]** a manager ID. So it's null. It means

**[2:05]** that Ellis is at level one. Then Bob

**[2:09]** CTO, he he has manager ID 1. It means he

**[2:13]** is at level two. He's just below level

**[2:17]** one. Then Charlie CFO also has manager

**[2:21]** ID 1 means he's also at level two. Then

**[2:26]** David engineering manager has manager ID

**[2:29]** 2 means Bob is the manager. So David is

**[2:32]** at level three. Then Eve, finance

**[2:36]** manager, manager ID three. So both Bob

**[2:40]** and Charlie were at level two. Right? So

**[2:43]** Eve will also be at level three. like

**[2:45]** that we'll get for Frank, Grace and

**[2:47]** Hana.

**[2:49]** Now before we go to look into the

**[2:51]** solution, let me explain this part to

**[2:54]** you in creating the table. So we have id

**[2:58]** serial primary key. This will generate

**[3:01]** ID column automatically in the

**[3:03]** incremental order. That's why while

**[3:05]** inserting the values right into

**[3:07]** employees we didn't mention ID column

**[3:09]** here because we already created a serial

**[3:12]** primary key and this manager ID int

**[3:15]** references employee ID on delete set

**[3:19]** null. This is because manager ID refers

**[3:22]** to the another employee ID and it

**[3:26]** creates a self referential relationship

**[3:28]** in the table. And if a manager is

**[3:30]** deleted, what this will do is on delete

**[3:33]** set null, it will set the manager ID to

**[3:36]** null. Meaning the employee now has no

**[3:39]** manager. That's how it's working. So if

**[3:42]** you look into here, see

**[3:44]** while inserting the values, we didn't

**[3:46]** mention ID, but we have serial ID

**[3:48]** generated.

**[3:50]** Okay, let's write our solution. To get

**[3:54]** the solution, what we are going to do is

**[3:56]** we are going to use a recursive CT. So

**[3:59]** hierarchal data right such as an

**[4:01]** employee manager relationship can be

**[4:03]** managed using a self- refferential table

**[4:06]** where an employee refers to their

**[4:08]** manager using parent child relationship

**[4:11]** which we have done in the creating the

**[4:13]** table. Right now what we are going to

**[4:15]** write our recursive CT solution. So in

*