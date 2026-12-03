# Deloitte SQL Interview Question 2024 | Classify employees into different performance levels

Video ID: 3WmkDb1eUE0
Source: https://www.youtube.com/watch?v=3WmkDb1eUE0

---

**[0:00]** hello and welcome to skill teaton this

**[0:03]** is SQL interview questions and answer

**[0:05]** Series today we are going to look into

**[0:08]** one of the SQL interview questions so we

**[0:11]** have been given an input table with

**[0:13]** employee ID name performance rating and

**[0:17]** salary in the output we want to find out

**[0:20]** the performance level employee ID name

**[0:23]** salary and performance level and in

**[0:26]** performance level we have three

**[0:27]** categories top performer good per

**[0:30]** performer and others so what we need to

**[0:33]** find out is we need to classify the

**[0:35]** employees into different performance

**[0:38]** levels based on both performance rating

**[0:42]** and salary so we have to classify the

**[0:45]** employees both of this column

**[0:47]** performance rating column and

**[0:50]** salary now top performer will have

**[0:54]** excellent rating and salary greater than

**[0:57]** 7,000 good performer will have good

**[1:00]** rating and salary greater than

**[1:03]** 5,000 and others will be the rest of the

**[1:06]** combinations so let's go to SQL and

**[1:09]** check how we can do it okay I have

**[1:12]** already written the query to create the

**[1:14]** table inside the values I'll be giving

**[1:17]** this value in the descriptions as well

**[1:19]** so that you can create the table insert

**[1:21]** the values so let me run this so I'm

**[1:24]** creating a table employees with employee

**[1:27]** ID name performance rating and salary

**[1:31]** now let us insert the

**[1:33]** values now let us check our values so to

**[1:36]** check the table select star from

**[1:38]** employees now let's run this so the

**[1:42]** table has been created so we have

**[1:43]** employee ID name performance rating and

**[1:46]** salary we have 10 records and we have to

**[1:50]** create a new column performance levels

**[1:53]** best on performance rating and salary

**[1:56]** column so to solve this we are going to

**[1:59]** use cash

**[2:02]** statement now let's write the query to

**[2:05]** select we want employee ID so employee

**[2:09]** underscore

**[2:11]** ID comma

**[2:14]** name comma performance rating comma

**[2:19]** salary now after salary we'll put one

**[2:22]** more comma then we'll be writing our Cas

**[2:24]** statement

**[2:25]** Cas so this is the Syntax for Cas you

**[2:28]** need to use the word cas Cas after case

**[2:32]** we need to write when now we want

**[2:34]** performance rating so let's copy this

**[2:38]** performance rating equal to excellent so

**[2:43]** now excellent we need to write under

**[2:45]** single codes so

**[2:48]** excellent and

**[2:51]** salary greater than

**[2:53]** 7,000 so when performance rating is

**[2:57]** excellent and salary is greater than

**[3:00]** 7,000 then we need to classify it as top

**[3:05]** performer so this is for top performer

**[3:08]** now we're writing for good performer so

**[3:11]** we'll copy this and paste it here so

**[3:14]** when performance rating is good and

**[3:18]** salary is greater than 5,000 then we

**[3:21]** need to classify it as a good performer

**[3:25]** else we are going to classify it as

**[3:28]** other

**[3:30]** now to end the case statement we need to

**[3:33]** use the keyword

**[3:35]** end and we will be giving it as a LS the

**[3:39]** whole case statement from here case till

**[3:42]** end we'll be giving it as a LS as

**[3:46]** performance unde