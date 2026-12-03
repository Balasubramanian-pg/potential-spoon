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

**[4:40]** SQL conditions can result in three types

**[4:44]** of output only true, false and unknown.

**[4:47]** [clears throat] We can check it out.

**[4:49]** Select five, greater than null. The

**[4:52]** output will be let's run this query.

**[4:54]** null. Now let's change this to less

**[4:58]** than. So select five less than null. Now

**[5:02]** let's run this query. The output is

**[5:05]** again null. Now let's check for one more

**[5:08]** condition. Select five equal to null.

**[5:12]** Now let's run this query. The output is

**[5:14]** again null. So five is neither greater

**[5:17]** than null nor less than null or equal to

**[5:21]** null. It's an unknown. So any comparison

**[5:26]** with null. The output is unknown which

**[5:29]** is null. Now let's look into the

**[5:32]** employees table and solve questions

**[5:34]** related to that. So I have already

**[5:36]** written the query to create the table

**[5:39]** employees table where we have employee

**[5:40]** ID, name, salary, bonus and manager ID

**[5:44]** and we have four values. I'll be putting

**[5:46]** this query in the description as well so

**[5:48]** that you can create this table and

**[5:51]** practice the questions on your own as

**[5:52]** well. So selects from employees. Now

**[5:56]** let's check this table. So we have four

**[5:59]** values. Okay. Employee ID, name, salary,

**[6:02]** bonus, manager ID. Now for employee ID 1

**[6:05]** AIT 50,000 bonus is 5,000 and manager ID

**[6:09]** is null. For NA salary is 60,000 bonus

**[6:12]** is null manager ID is one. For Raj

**[6:16]** salary is null bonus is 3,000 manager ID

**[6:20]** is 1. Now fourth employee puja salary is

**[6:24]** 45,000 bonus is null and manager ID is

**[6:27]** two. Now the first question is we need

**[6:30]** to find out the employees where bonus is

**[6:33]** null. Okay. So now let's write the

**[6:36]** query. So the question is find employees

**[6:39]** where bonus equal to null. Now select

**[6:44]** star from employees where the bonus

**[6:48]** column this column bonus equal to null.

**[6:52]** Now let's run this query. So I'm not

**[6:55]** getting any output here. So it's zero

**[6:57]** rows right because when we are using

**[7:00]** where close right so most of the time

**[7:03]** what people do is to check the null

**[7:05]** values right in the wear close they put

**[7:07]** equal to value equal condition so this

**[7:10]** condition is incorrect so bonus equal to

**[7:13]** null it will be an unknown value however

**[7:16]** what close does is it only keeps rows

**[7:19]** where condition is true so unknown rows

**[7:22]** are discarded that's why we are getting

**[7:25]** zero rows in the output. Now what is the

**[7:28]** correct way to write it? What we can do

**[7:30]** is let me copy this and write the

**[7:32]** correct way. So select start from

**[7:35]** employees where bonus we need to use is

**[7:40]** now if we run this query we'll get the

**[7:42]** correct output. Let's see na bonus is

**[7:46]** null puja bonus is null. Now suppose we

**[7:50]** want to check where the bonus is not

**[7:54]** null. Right? So we can directly put is

**[7:56]** not. It's simple English statement where

**[7:59]** bonus is not null. Now let's run this

**[8:02]** query. So Amit is getting a bonus of

**[8:06]** 5,000. Raj is getting bonus of 3,000.

**[8:09]** Now the golden rule is never use equal

**[8:13]** or any conditional statements with null

**[8:17]** in where clause. Always use is is not.

**[8:22]** Okay. Now let's move to the next part.

**[8:26]** Now the next question is we want to find

**[8:28]** the total income which is sum of salary

**[8:33]** plus bonus. Now let's write this query.

**[8:35]** Select star,

**[8:38]** salary plus bonus as total income from

**[8:44]** employees table. Now let's run this

**[8:47]** query. Now if we see the output is total

**[8:50]** income for Amit salary is 50,000 bonus

**[8:54]** is 5,000 so total income is 55,000

**[8:57]** for NHA salary is 60,000 bonus is null

**[9:02]** but total income here is coming as null

**[9:04]** only now for Raz salary is null bonus is

**[9:08]** 3,000 but total income is null which

**[9:10]** should be 3,000 for puja salary is

**[9:14]** 45,000

**[9:16]** bonus is null but total toal income here

**[9:18]** it's showing null whereas it should be

**[9:22]** 45,000.

**[9:24]** Now this is also one of the mistakes

**[9:27]** people do. You can't do any type of

**[9:30]** calculations

**[9:32]** using plus minus or multiplication sign

**[9:36]** with the columns where we have null

**[9:38]** values. Now how to write this in a

**[9:40]** correct way? For this case we can use

**[9:43]** col. So select star comma col bracket

**[9:48]** salary comma 0 plus col bracket bonus

**[9:55]** comma zero as total

**[10:00]** income

**[10:02]** employees type. Now let's run this

**[10:04]** query.

**[10:05]** Now if we say ait salary 50,000 bonus

**[10:09]** 5,000 total income 55,000. Okay. Nha

**[10:13]** salary 60,000

**[10:15]** bonus null total income 60,000 Raj

**[10:20]** salary null bonus 3,000 total income

**[10:24]** 3,000 puja salary 45,000 bonus null

**[10:29]** total income 45,000. So whenever we are

**[10:33]** doing calculations and we have columns

**[10:35]** which have null values we should always

**[10:39]** use this callish function always. Now

**[10:43]** one of the tricky question is count and

**[10:46]** null.

**[10:48]** If we are using count function right

**[10:50]** with null columns it becomes a little

**[10:52]** tricky. Now the question is we want to

**[10:57]** find out the number of rows in the

**[10:59]** table. Okay. So what we can do is select

**[11:03]** count of star as total

**[11:08]** rows

**[11:10]** from employees table.

**[11:13]** Now if we run this the output will be

**[11:16]** four because there are four rows in the

**[11:19]** table. However let me pull the original

**[11:23]** table again. Employees. Now suppose the

**[11:26]** question is we want to find the number

**[11:29]** of rows in the salary column and we only

**[11:33]** want to calculate the non-null rows. So

**[11:36]** in this case what we can do is let's put

**[11:38]** a comma here then count of column name

**[11:41]** salary as salary

**[11:45]** row count. Now let's run this query.

**[11:49]** What will be the output? In salary there

**[11:51]** is one null column. So the output will

**[11:53]** be 1 2 3. So there are four employees

**[11:56]** and three people are getting paid in

**[11:59]** salary. Same we can do for bonus as

**[12:01]** well. So let me copy this

**[12:04]** and paste it here and change the column

**[12:07]** name to bonus. Let's write bonus here.

**[12:11]** Now if we run this query. So there are

**[12:13]** four employees. Three are salaried

**[12:15]** employee and two of them are getting

**[12:18]** bonus. There is one more tricky thing.

**[12:21]** Suppose there is a fifth row and all the

**[12:24]** values are null then also the count of

**[12:27]** star right it will give the output as

**[12:29]** four only because count function never

**[12:32]** counts the null values ever it will

**[12:35]** never count the null values that's why

**[12:38]** okay let's me go back to the original

**[12:40]** table now the question is we want the

**[12:43]** sum of the salary column sum of the

**[12:47]** bonus column from the employee table

**[12:49]** it's very simple select sum in the

**[12:52]** bracket salary comma sum again in the

**[12:58]** bracket bonus from employees. Now let's

**[13:02]** run this query. So the sum is 1 lakh

**[13:05]** 55,000. Okay, let me write it here as a

**[13:07]** num sum salary as sum bonus because we

**[13:14]** are not able to get it right. What is

**[13:15]** this sum about to what is this sum

**[13:17]** about? So it's better to give an alias.

**[13:20]** [clears throat]

**[13:21]** So the salary sum is 1 lakh 55,000.

**[13:25]** Bonus sum is 8,000. Now if we are using

**[13:29]** sum right for a column, the null values

**[13:32]** are ignored. But if all the values, let

**[13:35]** me go back to the original table.

**[13:38]** Suppose if the bonus column, right, if

**[13:40]** all the values were null, then the

**[13:43]** result will also be null only. It won't

**[13:46]** be zero or anything else. Okay, I hope

**[13:49]** you got an idea about how to solve

**[13:51]** questions related to null and how to

**[13:54]** answer questions related to null in an

**[13:56]** interview. If you want us to solve any

**[13:58]** questions, you can put it in the comment

**[14:00]** section. We'll look into it and solve it

**[14:02]** in the next videos. Thank you for

**[14:04]** watching. We'll see you in the next

**[14:06]** video. Happy learnings.