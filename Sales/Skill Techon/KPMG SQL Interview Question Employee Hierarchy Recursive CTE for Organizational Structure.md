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

**[4:17]** recursive city what we have is we have

**[4:20]** two parts actually one is base case

**[4:23]** second one is recursive case. So let's

**[4:25]** write our base case first. Select we

**[4:29]** want ID then name then manager ID. Now

**[4:33]** here we are going to mention one as

**[4:36]** label from employees

**[4:40]** and then we are going to use a square

**[4:42]** close where manager ID

**[4:46]** is null.

**[4:48]** Let's run this query.

**[4:52]** So we are getting Ellis manager ID null

**[4:55]** level as one. So this is the topmost

**[4:58]** employee which is the CEO. So here we

**[5:02]** have written one as level right because

**[5:04]** our hierarchy is beginning at one. So we

**[5:07]** are beginning the organizational

**[5:09]** hierarchy at level one. So whoever

**[5:12]** doesn't have a manager ID. So this work

**[5:14]** close what it does is whoever it is who

**[5:17]** doesn't have a manager ID will be

**[5:19]** positioned at level one. So the highest

**[5:23]** hierarchy. Now let's put all of this

**[5:26]** under a recursive statement. So with

**[5:28]** recursive Now let's name this recursive

**[5:31]** as employee

**[5:34]** hierarchy as let's put a bracket. Now

**[5:37]** all of this we are going to put inside a

**[5:40]** bracket. Now inside the bracket what we

**[5:43]** are going to do is we are going to use

**[5:46]** union all. So union all this is going to

**[5:51]** combine this part of the query the base

**[5:54]** part of the query with the recursive

**[5:57]** part of the query. So this is the let me

**[6:00]** write it here base yes and it starts

**[6:05]** from the top level manager which is the

**[6:09]** CEO. Now we are going to write the

**[6:12]** recursive test. So here we are going to

**[6:15]** file all the employees reporting to the

**[6:19]** previous level. Okay. And here we need

**[6:23]** to write select. Let put it down.

**[6:26]** Select. Now before we write anything let

**[6:29]** me write from as well. So from employees

**[6:33]** table and we are going to give it as the

**[6:36]** alias as E. So here we are going to

**[6:39]** write E do ID. We want ID from the

**[6:41]** employees table.

**[6:43]** Then E dot name then we want the

**[6:46]** designation as well. So E dot

**[6:48]** designation then we want the manager ID

**[6:51]** as well. E dot manager id okay.

**[6:57]** Now from this recursive city right what

**[7:00]** we want is the level right here we have

**[7:04]** mentioned the level. So we want the

**[7:06]** level as well. So what we are going to

**[7:09]** do is we are going to write it as

**[7:13]** eh dot level plus one. Now this plus is

**[7:20]** because each new employee that we are

**[7:22]** going to find is a one level deeper that

**[7:26]** is 1 + 1 two. So first one is level one

**[7:29]** is CEO. So we are going to find out the

**[7:32]** level two. Then once level two is found

**[7:35]** we are going to find the level three.

**[7:37]** That's why every time it will get + one.

**[7:41]** Okay. Now from employee Z we are going

**[7:44]** to inner join the employee hierarchy

**[7:47]** table. So inner join employee hierarchy

**[7:51]** and we are going to join on E dot id

**[7:56]** equal to. So this employee hierarchy

**[7:59]** this table we are going to give it as as

**[8:01]** alias as eh. So this eh we use the here

**[8:04]** as well right e dot label. So e dot id.

**[8:09]** Okay sorry here e dot p1 manager id. So

**[8:13]** on e dot manager id equal to e dot id.

**[8:17]** Okay. This is the recursive case per

**[8:20]** done. So what we have done is we have

**[8:23]** written the base case. Then we have

**[8:26]** written the recursive case. Now let's

**[8:29]** write the query to get the items from

**[8:32]** this recursive city. So select star from

**[8:37]** employee hierarchy city. So employee

**[8:39]** hierarchy and we want it to be ordered

**[8:42]** by level and also we want it to be

**[8:45]** ordered by manager ID.

**[8:49]** Okay. Now let's run this query. Okay. We

**[8:51]** have we got an error. Each union query

**[8:55]** must have the same number of columns. So

**[8:57]** we have okay in recursive we have ID,

**[9:00]** name, designation, manager ID and label.

**[9:03]** However, in the best case we have ID,

**[9:05]** name, manager ID and label only. We

**[9:08]** don't have designation here. So we want

**[9:10]** designation here as well. Designation.

**[9:15]** Now let's run this query. It should

**[9:17]** work.

**[9:19]** Okay, it's working. We got the output.

**[9:22]** So we got ID, name, designation, manager

**[9:25]** ID, then level.

**[9:28]** And if you look into this Ellis, she is

**[9:31]** the CEO, manager ID is null. So her

**[9:34]** level is one. Then Bob, CTO, manager ID

**[9:39]** 1, her level is two because Bob's

**[9:42]** manager is Ellis who is at level one.

**[9:46]** Then Charlie CFO manager ID is null.

**[9:49]** Then level is two because above Charlie

**[9:52]** is only Ellis who is the CEO. Then we

**[9:55]** have David engineering manager manager

**[9:57]** ID two level is three because above

**[10:01]** David we have Bob who is at level two.

**[10:06]** Then if finance manager manager ID3 that

**[10:10]** is Charlie and her level is also level

**[10:13]** three because Charlie's level is two.

**[10:16]** Then we have Frank software engineer

**[10:19]** manager ID is four. His level is also

**[10:22]** four because Frank's manager is David

**[10:26]** who is at level three. Then Grace

**[10:29]** software engineer manager ID four level

**[10:33]** four because David is the manager who is

**[10:35]** at level three. Then Hannah accountant

**[10:39]** manager ID five. So five is if Eve is at

**[10:43]** level three. So accountant is at level

**[10:46]** four. So this is how we are getting the

**[10:49]** output. Let me explain the query the

**[10:53]** overall query once again so that it will

**[10:55]** be better understandable. First what we

**[10:57]** are doing is we are using with recursive

**[10:59]** employee hierarchy as so this defines a

**[11:02]** recursive city. City means comment table

**[11:06]** expression. Recursive comment table

**[11:07]** expression. And this city allows us to

**[11:11]** traverse hierarchal relationship.

**[11:15]** Okay. After that we have the base case

**[11:18]** for the top level employee. So here we

**[11:21]** are using select ID name designation

**[11:25]** manager ID one as level from employees

**[11:29]** where manager ID is null. One as level

**[11:31]** is because this finds the topmost

**[11:34]** employee. the level is equal to one

**[11:36]** because it is the highest in the

**[11:37]** hierarchy.

**[11:40]** Then we have recursive case where we

**[11:43]** find all the employees reporting to the

**[11:45]** previous level. So first we are going to

**[11:47]** find the employees who are at level two

**[11:50]** and is reporting to level one. Then we

**[11:53]** are going to find the employees who is

**[11:55]** at level three and reporting to level

**[11:58]** two. like that. This step what it does

**[12:01]** is it joins employees with their

**[12:04]** managers. Each new employee found is one

**[12:08]** level deeper that is level + one and it

**[12:12]** continues until no more subordinates are

**[12:15]** formed and this union all is because we

**[12:18]** are combining the values which we are

**[12:20]** getting at level one. So this base case

**[12:23]** and this recursive case whatever values

**[12:26]** we are getting we are combining both the

**[12:28]** tables that's why we are using union all

**[12:31]** and in some cases there might be

**[12:33]** duplicate values we will be getting

**[12:35]** that's why we are using union all so

**[12:37]** that we get the duplicate values as it

**[12:40]** is as well and if we use union so the

**[12:43]** duplicate values are removed that's why

**[12:45]** we are using union all here now then

**[12:48]** after that we are getting the values

**[12:50]** select star from employee hierarchy the

**[12:52]** city then we are ordering it by label

**[12:55]** and manager ID to ensure that the

**[12:58]** hierarchy is displayed correctly and

**[13:01]** employees appear in the order of their

**[13:03]** level in the company. This is how this

**[13:06]** whole query is working. I hope you got

**[13:09]** the idea how we can solve the hierarchy

**[13:11]** employee hierarchy or any kind of

**[13:13]** organizational hierarchy question using

**[13:15]** recursive city in SQL. If you have any

**[13:18]** questions regarding this or any other

**[13:21]** SQL question which you want to solve us,

**[13:24]** you can put it in the comment section.

**[13:26]** We'll look into it and answer it

**[13:28]** accordingly. Thank you for watching.

**[13:30]** We'll see you in the next