# NULL in SQL: The Biggest Interview Trap I SQL Interview Question I

Video ID: sBZEu_egauc
Source: https://www.youtube.com/watch?v=sBZEu_egauc

---

**[0:00]** Hello and welcome to skill techathon.

**[0:03]** This is SQL interview questions and

**[0:04]** answer series. Today we are going to

**[0:06]** look into the questions and answers from

**[0:10]** the concept of null. So null is probably

**[0:13]** the most misunderstood concept in SQL.

**[0:17]** In this video I'm going to explain null

**[0:20]** in SQL from absolute basics to advanced

**[0:24]** interview scenarios with real queries

**[0:27]** and deep logic. Now even people who have

**[0:30]** written SQL for years they fail

**[0:32]** interviews because of null and write

**[0:35]** wrong wear clauses they get wrong

**[0:37]** aggregates break calculations without

**[0:40]** realizing it. Let's go to SQL and check

**[0:42]** all the scenarios on which you could be

**[0:45]** asked question in the interview related

**[0:47]** to null. Let's start with a simple

**[0:50]** question. Select null equal to null. So

**[0:55]** what could be the output of this

**[0:56]** question? Think for a few seconds. You

**[1:00]** got the answer. So now let's run and

**[1:02]** check if you got the correct answer.

**[1:05]** Okay, the output is null. Not true or

**[1:09]** false, but the output is null. Why?

**[1:12]** Because null does not mean nothing. Null

**[1:15]** means unknown. So SQL cannot decide is

**[1:19]** this unknown value is equal to another

**[1:22]** unknown value. So the result is unknown

**[1:25]** that is null which sequels shows as

**[1:29]** null. So this null is an unknown value

**[1:32]** for the SQL. This null is another

**[1:34]** unknown value and these two unknown

**[1:36]** values are not equal for the SQL. That's

**[1:39]** why it produces an output as null which

**[1:43]** is also a unknown value. So now the

**[1:46]** question is what exactly is null? Null

**[1:49]** is not. Let me comment this out. So null

**[1:53]** is not first one it's not zero it's not

**[1:56]** empty string which is double quotation

**[2:00]** or single quotation and it is not false.

**[2:04]** So first thing is what null is not? So

**[2:07]** null is not zero empty string false. Now

**[2:12]** the question is then what exactly null

**[2:15]** is? So null is missing value. So null is

**[2:19]** a missing value. It can also be an

**[2:22]** unknown value as well as it can also be

**[2:26]** not applicable value. So null is missing

**[2:30]** value or an unknown value or not

**[2:33]** applicable value. We can think of null

**[2:36]** as we don't know the value yet. So null

**[2:39]** is something but we still don't know the

**[2:41]** value. Now let's check few questions to

**[2:45]** select zero equal to null. Now let's run

**[2:49]** this query and see what's the output.

**[2:53]** It's a null value. Let's check one more

**[2:56]** scenario. So I told you right null is

**[2:58]** not zero empty string or false. Right?

**[3:02]** So select zero equal to null. I'm

**[3:05]** getting an output as null. Now let's

**[3:08]** check for the empty string. Select empty

**[3:11]** string equal null. Now let's run this

**[3:15]** query.

**[3:17]** The output of this is also null. Now

**[3:20]** select null equal

**[3:24]** null. Now let's run this query.

**[3:28]** This is also null.

**[3:31]** So all these scenarios right all these

**[3:34]** three cases returns null. Now this

**[3:37]** scenario right null equal to null. Why

**[3:40]** it is not returning true or false? We

**[3:43]** can ask this question right? Why it's

**[3:45]** not true or false? Right?

**[3:48]** Because if I write right select 3= 3 and

**[3:53]** run this query,

**[3:56]** I'll get true. Or 3 = 4 and run this

**[4:01]** query, I'll get false. But why I am

**[4:05]** getting null for this? Because SQL uses

**[4:10]** three valued logic. Now what is this

**[4:12]** three valued logic in SQL? So three

**[4:16]** valued logic. Okay. Now SQL conditions

**[4:21]** right? This is a condition. Equal to is

**[4:23]** a condition right. So SQL conditions can

**[4:26]** result in three output only. The number

**[4:29]** one is true, number two is false and the

**[4:33]** final one is unknown or we can say null.

**[4:37]** So this is the three valued logic. So

**[4:40]** SQL conditions can result i