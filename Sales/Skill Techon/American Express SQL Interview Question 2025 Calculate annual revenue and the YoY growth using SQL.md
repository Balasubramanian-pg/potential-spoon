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

**[4:10]** why we are going to use extract and we

**[4:13]** are going to give it as alias as year

**[4:16]** comma. Now we want the sum of the amount

**[4:19]** column. So this column amount we are

**[4:22]** going to sum it up as

**[4:26]** total revenue from the transactions

**[4:30]** table transactions and we are going to

**[4:33]** group it by the year. So here we are

**[4:38]** grouping it by the year that's why we

**[4:40]** are going to copy this extract year from

**[4:43]** transaction date. Let's copy this. Now

**[4:46]** let's run this

**[4:48]** query. So we are getting an error

**[4:50]** because here we missed buy, right? So we

**[4:53]** are using group by. Now let's run this

**[4:55]** query again. Okay, we are getting the

**[4:58]** output. So we have year 2024 total

**[5:02]** revenue is 1650 2023 950 2022 450. Okay.

**[5:08]** Now we are going to put all of this

**[5:10]** under a city. City is common table

**[5:14]** expression. Okay. So what we are going

**[5:16]** to do with let's name this city as

**[5:19]** yearly revenue.

**[5:22]** yearly revenue as let's put all of this

**[5:27]** inside the

**[5:31]** bracket. So now here what we did is we

**[5:34]** created a city. So yearly revenue is our

**[5:37]** city. It creates a temporary result.

**[5:41]** Then we used extract function to pull

**[5:44]** the year from each transaction. Then we

**[5:47]** used group by to group all transactions

**[5:50]** by year. So this is what we did here.

**[5:53]** Now we are going to use join with

**[5:56]** previous year. We are going to use a

**[5:58]** self join in the table. So we have only

**[6:01]** single table right transaction. So we

**[6:03]** are going to use self join to join the

**[6:06]** table with the previous year. So here

**[6:09]** select. Now before writing anything

**[6:12]** let's write the two tables which we are

**[6:14]** going to form. So we are going to join

**[6:17]** this yearly revenue table which is our

**[6:20]** city table. So we are going to join

**[6:22]** this. So yearly revenue and we are going

**[6:25]** to give it as the alias as curve. Okay.

**[6:29]** Then we are going to use a join. So what

**[6:32]** type of join we'll be using? We'll

**[6:34]** discuss it later. For the time being

**[6:36]** let's write join only. and we are going

**[6:39]** to join it on the same table yearly

**[6:42]** revenue. So we are going to use self

**[6:44]** join right that's why we are joining the

**[6:46]** same tables and let's name it previous

**[6:49]** so p now let's write the query inside

**[6:52]** the select statement right so we want so

**[6:55]** from yearly revenue table right so

**[6:58]** current table so we want current year so

**[7:03]** save dot year as current year okay now

**[7:10]** we also want the total revenue from C R

**[7:14]** table. So this yearly revenue table

**[7:16]** which is named as CR from this table we

**[7:19]** want total revenue. So C R

**[7:24]** dot revenue. Now we want the previous

**[7:27]** revenue column. So for previous revenue

**[7:30]** column what we are going to use is we

**[7:33]** are going to use this pre table. So we

**[7:35]** named it as pre right? So from pre table

**[7:38]** we are going to get the previous revenue

**[7:41]** table. So P dot total

**[7:44]** revenue as previous year revenue. Now we

**[7:48]** are going to calculate the yearon-year

**[7:50]** growth percentage. So yearon year growth

**[7:54]** percentage is current revenue minus

**[7:56]** previous revenue divided by previous re

**[8:00]** revenue into 100. So let's write this.

**[8:04]** So the current revenue is see cur dot

**[8:07]** total revenue is our current

**[8:09]** revenue

**[8:11]** minus pref dot total revenue is our

**[8:14]** previous

**[8:15]** revenue. Okay. Now let's put all of this

**[8:18]** inside a

**[8:20]** bracket. Now let's divide it by previous

**[8:25]** revenue. So prep dot total revenue. Now

**[8:29]** all of this will be multiplied by 100.

**[8:31]** So let put all of this inside a bracket

**[8:34]** again. So

**[8:36]** bracket into 100 as yearon year growth

**[8:42]** percent. So this is our year on year

**[8:45]** growth percent. Now what type of join we

**[8:49]** are going to use is we are going to use

**[8:51]** a left join.

**[8:54]** So left join we are doing because it

**[8:56]** ensures that we include all current

**[8:58]** years even if there is no previous years

**[9:01]** to compare with that's why we are going

**[9:04]** to use the left join and we are going to

**[9:07]** join it on current year that is current

**[9:10]** do year equal to dot year plus 1. So

**[9:18]** previous year plus one because current

**[9:19]** year is 2023 then previous year will be

**[9:23]** 2022 right. So 22 + 1 23 it will be

**[9:27]** there that's why + one and we are going

**[9:29]** to order

**[9:32]** by card dot year. Now let's put a

**[9:35]** semicolon here. So we have done with our

**[9:37]** query. Now let's run this query and

**[9:40]** check if it is working or

**[9:43]** not. Okay it's working. So what we got?

**[9:47]** So we got the current year correct

**[9:49]** format which we wanted 2022 23 24 total

**[9:53]** revenue 450 950 for 2023 1650 for 24

**[9:59]** previous year revenue for 2022 is null

**[10:02]** 2023 is 450 correct 2024 950 which is

**[10:06]** also correct. Now year on year growth

**[10:09]** percent for current year it is null 2022

**[10:13]** so it is for 2023 it's

**[10:16]** 11.11111. So in 2024 also

**[10:21]** 73.6842. So what we can do is to get

**[10:25]** this year growth percentage in a correct

**[10:27]** format right in a format which looks

**[10:29]** better we are going to round it up. So

**[10:33]** we are going to use a round function

**[10:35]** here.

**[10:36]** So here we are going to write it as

**[10:39]** round. Let's put a bracket here. Then

**[10:42]** after 100 let's put a comma. Then two.

**[10:45]** So we are going to round it up till two

**[10:48]** digit. Okay, it looks fine. Now let's

**[10:52]** run this

**[10:54]** query. Now let's check our output. Okay,

**[10:57]** it looks good.

**[10:59]** 111.11 is the yearon-year growth percent

**[11:02]** for 2023. for 2024 it is

**[11:06]** 73.68. Okay. Now let's check our PPT

**[11:11]** again so that we can find out if it is

**[11:13]** correct or not. Same output right?

**[11:16]** 111.11 73.68 and here null we got null

**[11:20]** 450 950 450 950 650. So this is the same

**[11:24]** output we got using our SQL query as

**[11:27]** well. Now let's look into this query

**[11:30]** again. So we created a CTE then

**[11:33]** extracted year from the transaction date

**[11:35]** column. Then we sum the amount value to

**[11:38]** get the total revenue and we group it by

**[11:41]** the extracted year. Then we selected

**[11:44]** current year have two table where we

**[11:46]** have used lab joint. So one table we

**[11:49]** named it as cur which is current year.

**[11:51]** Then we have pre as the previous year

**[11:54]** table. So the same table we you named it

**[11:58]** differently curve and pref and we have

**[12:01]** used the left joint to join the border

**[12:04]** table. So it's a self join actually as

**[12:06]** we are using the same table to join.

**[12:09]** Then we got the current year from this

**[12:11]** cur table then total revenue from this

**[12:14]** cur table then previous revenue from

**[12:18]** prep table. Then we wrote the formula to

**[12:22]** get the year and year growth percentage.

**[12:24]** The formula is current year total

**[12:27]** revenue minus previous year total

**[12:29]** revenue divided by previous year total

**[12:32]** revenue into 100. So here we have used a

**[12:35]** round function to round it up the values

**[12:38]** up to two digit. Then we have joined

**[12:41]** both the tables based on year. So for

**[12:45]** current table which is the current year

**[12:46]** table we have used year and for previous

**[12:49]** table year table so prep.ear year table

**[12:52]** we have used + one to join both the

**[12:54]** tables on the same values as for career

**[12:58]** we'll be getting the current year for

**[13:00]** preier we'll be getting the current year

**[13:02]** minus one right that's why we used plus

**[13:05]** one year and we we have ordered the

**[13:07]** table by curl I hope you have got an

**[13:10]** idea how we have solved this

**[13:13]** query if you have any questions or any

**[13:16]** queries which you want us to solve you

**[13:18]** can write in the comment section and

**[13:20]** we'll look into it and get it back to

**[13:22]** you in the next video. Thank you for

**[13:24]** watching. We'll see you in the next

**[13:26]** video.