# PWC SQL Interview Question 2024 | Time Series Data I Find the Average Temperature for Each Day

Video ID: MJlzqAgKVok
Source: https://www.youtube.com/watch?v=MJlzqAgKVok

---

**[0:01]** hello and welcome to skill teaton this

**[0:04]** is SQL interview questions and answer

**[0:06]** Series today we are going to look into

**[0:08]** one of the SQL interview question so we

**[0:10]** have been given an input table where we

**[0:13]** have reading ID sensor ID reading time

**[0:16]** and temperature this is a Time series

**[0:18]** data and in the output we need to find

**[0:21]** out the reading date and average

**[0:23]** temperature so from this reading undor

**[0:26]** time column we only want the reading

**[0:28]** date and Among The Debs we need to find

**[0:31]** out the average temperature based on

**[0:34]** Debs so let's go to SQL and check how we

**[0:38]** can do

**[0:39]** it okay I have already created the table

**[0:43]** so the table name is temperature

**[0:44]** underscore readings we have reading ID

**[0:47]** sensor ID reading underscore time then

**[0:49]** temperature let's create the

**[0:52]** table now let's insert the values into

**[0:55]** the

**[0:58]** table now let us check our table so the

**[1:02]** table has been created with reading ID

**[1:05]** sensor ID reading _ time and temperature

**[1:09]** we have 10 records and this is a Time

**[1:11]** series data we need to find out the

**[1:14]** average temperature based on the dates

**[1:16]** so if we look there are three dates 1

**[1:19]** July there are three readings of the

**[1:21]** temperature then on 2nd July there are

**[1:24]** also three readings then on third July

**[1:26]** there are three readings and on the

**[1:28]** fourth July there is only only one

**[1:30]** reading so let's check how we can find

**[1:32]** this

**[1:33]** solution for this question we are going

**[1:36]** to use the date function to extract the

**[1:39]** date from the reading uncore time column

**[1:41]** so here we have date as well as the time

**[1:44]** and we want only the date in the output

**[1:47]** column so we will extract the date using

**[1:49]** the date function so what we are going

**[1:51]** to do is we are going to

**[1:53]** select date inside date we are going to

**[1:57]** pass the reading underscore time

**[2:02]** column now we'll give it as a alas as

**[2:05]** reading underscore time only so let's

**[2:08]** give it as L reading underscore

**[2:10]** time now what this function does is that

**[2:13]** in the bracket reading underscore time

**[2:16]** as reading time so this converts the

**[2:18]** reading time column which is type of

**[2:21]** time stem into a date type effectively

**[2:24]** removing the time part and keeping only

**[2:27]** the date and the result table is we are

**[2:30]** labeling it as reading underscore time

**[2:33]** now we'll write it for average so AGG

**[2:36]** it's very simple we can use the

**[2:38]** aggregation function average so AVG

**[2:41]** inside AVG we are going to pass the

**[2:43]** temperature

**[2:46]** column and we'll give it as L as average

**[2:51]** underscore temperature so AJ

**[2:54]** underscore

**[2:56]** temperature okay now what this function

**[2:59]** does is

**[3:00]** this calculates the average temperature

**[3:03]** for each readings actually each group of

**[3:07]** readings and the result is loaded into

**[3:09]** average underscore temperature column

**[3:12]** which we have given as a alas now we

**[3:15]** need

**[3:17]** from the table temperature underscore

**[3:21]** readings okay let me remove this GI okay

**[3:25]** now we are going to group our data so

**[3:29]** we'll be grouping by the reading

**[3:32]** underscore time so let's copy this

**[3:35]** reading underscore time

**[3:38]** here then we'll order by reading s so

**[3:43]** first we are grouping this data based on

**[3:45]** this date so we can actually name it as

**[3:48]** reading undor date instead of time

**[3:51]** because we are extracting the date Here

**[3:53]** Also let's write date now Group by also

**[3:58]** reading undor date so we are first what

**[4:01]** will happen in this query is we'll group

**[4:03]** the data based on date then we'll find

**[4:06]** the average on the groupings now let's

**[4:09]** run this query and check our

**[4:11]** output okay so we got this so we are

**[4:14]** getting on first of July and we have

**[4:17]** average temperature of 27.4 66666 7 then

**[4:22]** on 2 July 2

**[4:25]** 6.36 on 3rd July we have 25.36 on 4th

**[4:29]** July 22.9 but the decimal points right

**[4:33]** there are many decimal points let us

**[4:35]** convert this into only two decimal

**[4:37]** points for that what we can do is we can

**[4:40]** simply write before a

**[4:42]** round let's skip the bracket after

**[4:45]** average temperature comma then put two

**[4:48]** so we want till two decimal points now

**[4:52]** let's run

**[4:54]** this now the answers are in two decimal

**[4:58]** point so on 1 July it is 27.4 7 on 2nd

**[5:01]** July

**[5:03]** 26.371 25.3 7 on 4th July

**[5:08]** 22.9 so in this way we can solve this

**[5:11]** question we can use the date function

**[5:14]** then the average function if you want to

**[5:16]** round it up you can use the round

**[5:17]** function then group the data by date

**[5:21]** then order the data by date I hope you

**[5:24]** got the idea hope we solved it thank you

**[5:27]** we'll see you in the next video