# American Express SQL Interview Question 2025 | Calculate annual revenue and the YoY growth using SQL

Video ID: QoFSpaNCq4Y
Source: https://www.youtube.com/watch?v=QoFSpaNCq4Y

---

**[0:00]** Hello and welcome to skill techathon.

**[0:02]** This is SQL interview questions and

**[0:04]** answer series. Today we are going to

**[0:06]** look into one of the SQL interview

**[0:08]** question which was asked in Amazon

**[0:11]** Express. So we have been given an input

**[0:14]** table and the desired output table and

**[0:16]** the question is we need to calculate the

**[0:19]** total revenue and the yearon-year growth

**[0:22]** using SQL. So in the input table we have

**[0:25]** customer ID, transaction date and

**[0:27]** amount. Now in the desired output we

**[0:30]** have current year, total revenue,

**[0:33]** previous year revenue and the

**[0:35]** yearon-year growth

**[0:37]** percentage. If we look into the

**[0:39]** transaction table which is our input

**[0:41]** table, we can see that there are various

**[0:43]** dates. So 2022 10 January 2022 we have

**[0:47]** an amount 100. Then 15 March 2022 the

**[0:52]** amount is 200. Then 20 July 2022 we have

**[0:57]** 150. Then we have

**[0:59]** 2023. 12th Feb 2023 we have 300. Then

**[1:04]** 25th April 2023 400. 5th August 2023

**[1:10]** 250. Then we have 2024. 10th January

**[1:14]** 2024 500. 15th March 2024 600. Then 20th

**[1:20]** July 2024 550. Now in the desired output

**[1:24]** in the current year format is different.

**[1:26]** We only want the year. So here the dates

**[1:29]** are given. We only want the year 2022 23

**[1:33]** 24 and total revenue till 2022. What is

**[1:37]** the total revenue which is 450 and the

**[1:40]** previous year revenue is none because we

**[1:43]** have data till 2022 only and year and

**[1:46]** year growth is also null because there

**[1:48]** is no previous year to compare. Right?

**[1:51]** Now in 2023 the total revenue is 950 and

**[1:55]** the growth is

**[1:59]** 111.11%. Now in 2024 the total revenue

**[2:02]** became 1650 and the previous year

**[2:06]** revenue was 950. Then the year growth

**[2:09]** percent is

**[2:11]** 73.68. So this is what we need to

**[2:14]** calculate using SQL. So let's go to SQL

**[2:17]** and check how we can do it practically.

**[2:19]** Okay. So I have already created a table

**[2:21]** transaction table with customer ID,

**[2:23]** transaction date and amount. Then I've

**[2:25]** also inserted the values which I'll be

**[2:28]** sharing in the description of the video

**[2:30]** so that you can also create the table

**[2:32]** and solve this question practically. So

**[2:35]** now let's check our table. So we have

**[2:36]** created a transaction table. So select

**[2:39]** start from

**[2:41]** transactions. Now let's run this

**[2:45]** query. So we have created this table. So

**[2:48]** this is the same table, same input table

**[2:50]** which I have shown you in the PPT. So we

**[2:53]** have customer ID, transaction date,

**[2:55]** amount and the dates are in the same

**[2:57]** format 2022, 10 January, 15th March,

**[3:01]** 20th July and the amounts are 100, 200,

**[3:03]** 150, same for 2023 and 2024. It is the

**[3:08]** same table which I' have shown in the

**[3:09]** PPD. Now let's try to solve the

**[3:12]** question. So we have to find the total

**[3:15]** revenue and yearon-year growth

**[3:17]** percentage. So let's write our distance

**[3:20]** here. So we'll be going step by step for

**[3:22]** this. Now first what we are going to do

**[3:25]** is we are going to calculate the revenue

**[3:27]** per year. So for that we are going to

**[3:29]** use the select statement. Now we have

**[3:32]** seen in the desired output table that we

**[3:35]** want the column current year. So that

**[3:38]** will be in the year format. We only want

**[3:40]** the year right? So for that we are going

**[3:43]** to use extract function to extract the

**[3:46]** year from the transaction date. So we

**[3:48]** are going to use extract

**[3:51]** year from

**[3:55]** transaction date. So this was our

**[3:58]** transaction date column. If we can see

**[4:00]** here they see we have the dates in day,

**[4:03]** month and year format. Right? So first

**[4:06]** is year then month then day format.

**[4:08]** Right? So we only want the year that's

**[4:10]** 