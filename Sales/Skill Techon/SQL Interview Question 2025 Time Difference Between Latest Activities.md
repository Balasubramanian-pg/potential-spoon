# SQL Interview Question 2025 | Time Difference Between Latest Activities

Video ID: wWpmkluFoCY
Source: https://www.youtube.com/watch?v=wWpmkluFoCY

---

**[0:00]** hello and welcome to skill techan this

**[0:02]** is SQL interview questions and answer

**[0:04]** Series today we are going to look into

**[0:07]** one of the SQL interview question asked

**[0:09]** in an interview so we have been given an

**[0:11]** input table and the desire output table

**[0:14]** and the question is based on the user

**[0:17]** activity table so this is our user

**[0:20]** activity table which is our input table

**[0:22]** we need to write a query to retrieve the

**[0:25]** time difference between each users most

**[0:29]** recent and there second to last event

**[0:32]** and we need to sort it in ascending

**[0:34]** order by user identifier so in the input

**[0:38]** table we have user identifier event type

**[0:41]** and event date so event type we have

**[0:44]** login log out then login purchase login

**[0:48]** log out then login purchase and there

**[0:51]** are different Deads given now in the

**[0:53]** output table we have been given user

**[0:55]** identifier and days elaps so in Des

**[0:59]** elaps for user ID 1 see login date is

**[1:02]** 10th May

**[1:03]** 2023 and log out date is 12th May

**[1:07]** 2023 so the difference between login and

**[1:10]** log out is two days so we got two days

**[1:14]** now for user identifier two we have

**[1:17]** login dat as 1st June purchase is 4th

**[1:20]** June so the difference is 3 days for

**[1:23]** user identifier 3 we have login on 15th

**[1:26]** July then log out on 16th July so one

**[1:29]** days

**[1:30]** and for user identifier for we have

**[1:32]** login on 20th August log out on 25th

**[1:36]** August so the day difference is 5 days

**[1:40]** this is how our output table should be

**[1:42]** so we need to find out the difference

**[1:44]** between the most recent event and the

**[1:47]** second to the last event so let's go to

**[1:50]** SQL and check how we can do it

**[1:52]** practically okay I have already written

**[1:54]** the query to create the table insert

**[1:56]** Valu so I have created the table user

**[1:58]** activity then inserted the values as

**[2:01]** well I'll also be putting this in the

**[2:03]** description of the video so that you can

**[2:04]** create the table and do it practically

**[2:07]** along with the video so let's check our

**[2:10]** table so this is our table user

**[2:13]** identifier event type and event date now

**[2:16]** we have user identifier 1 2 3 4 then

**[2:20]** login and log out purchase then the

**[2:23]** event date this is the same table which

**[2:25]** is shown in the presentation as well so

**[2:28]** now let's write the solution for the

**[2:29]** query now what we are going to do is we

**[2:32]** are going to use leg which is a Windows

**[2:34]** function to retrieve the previous event

**[2:37]** date so right cck

**[2:40]** select so we want the user identifier so

**[2:44]** let's copy this and paste it here user

**[2:47]** identifier then we want the event date

**[2:49]** as well so event date comma now we are

**[2:53]** going to use the leg function so leg so

**[2:55]** inside leg even dat then over

**[3:00]** now Partition by we are going to

**[3:02]** partition the data by using the user

**[3:05]** identifier so let's copy this and place

**[3:08]** it here so Partition by user identifier

**[3:12]** and order by event

**[3:14]** date let's paste it here as well so we

**[3:18]** are using a Le function on the event de

**[3:20]** and we are partitioning it by user

**[3:23]** identifier and ordering it by event de

**[3:26]** and let's name it as previous event de

**[3:29]** previous

**[3:32]** eventor

**[3:33]** t or user activity T so let's copy this

**[3:37]** and past it here now let's run this and

**[3:40]** check what we get in the output so what

**[3:43]** we are getting is user identifier event

**[3:46]** date and previous event date so the L

**[3:48]** function it retrieves the previous event

**[3:51]** date so suppose for 10th of May there is

**[3:54]** no previous event date that's why we are

**[3:56]** getting null now for 12th May the

**[3:59]** previous event date is 10th May that's

**[4:01]** why we are getting 10th May in the

**[4:03]** output and as we are partitioning it by

**[4:06]** user identifier so once we go to the

**[4:09]** next user identifier two we are going to

**[4:11]** get null for the first value so 1 June

**[4:14]** there is no previous value for user

**[4:16]** identifier two so we are getting null

**[4:18]** then for 4th June the previous value is

**[4:21]** 1st June so we are getting 1 June then

**[4:24]** same for the third there is no previous

**[4:27]** Valu so null so for 16th July the

**[4:29]** previous value is 15 July for same for

**[4:31]** the fourth user identifier as well now

**[4:34]** what we are going to do is based on this

**[4:37]** table so previous event dat and event

**[4:39]** dat we are going to find the difference

**[4:42]** we are going to do a subtraction of

**[4:45]** previous event date and the event date

**[4:48]** so that we get the values in the days

**[4:50]** how many days has been passed or elapsed

**[4:53]** okay so before that what we are going to

**[4:55]** do is we are going to put this solution

**[4:58]** under a city so let name the city as

**[5:03]** eventcore rength as bracket now let's

**[5:07]** put all this inside the bracket so this

**[5:10]** is our CT event rank where we have used

**[5:14]** the window function leg to get the

**[5:16]** previous event date now select now in

**[5:19]** the output we want user identifier so

**[5:22]** user

**[5:23]** identifier comma what we are going to do

**[5:26]** is we are going to subtract previous

**[5:29]** event date

**[5:31]** from the event date and we'll name it

**[5:35]** as Dore

**[5:42]** El from this city event

**[5:47]** rank from event rent then order by so it

**[5:52]** is mentioned in the