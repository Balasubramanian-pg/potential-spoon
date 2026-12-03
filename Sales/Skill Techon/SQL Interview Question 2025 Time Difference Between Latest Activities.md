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

**[2:40]** select so we want the user identifier 