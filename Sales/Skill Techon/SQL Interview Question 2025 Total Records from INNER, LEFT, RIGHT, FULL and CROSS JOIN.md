# SQL Interview Question 2025 | Total Records from INNER, LEFT, RIGHT, FULL and CROSS JOIN

Video ID: b1Tw9Vm6luQ
Source: https://www.youtube.com/watch?v=b1Tw9Vm6luQ

---

**[0:00]** hello and welcome to skill Tean this is

**[0:03]** SQL interview questions and an Series

**[0:06]** today we are going to look into one of

**[0:07]** the SQL question this is one of the most

**[0:10]** asked question in the interview so we

**[0:13]** have been given two tables table one

**[0:16]** with ID then table two with ID as well

**[0:20]** and there are few records in table one

**[0:23]** as well as table two and we need to

**[0:25]** determine the total number of Records

**[0:28]** obtained from table one and table two

**[0:32]** after we are performing inner joint left

**[0:34]** joint right joint full outer joint and

**[0:38]** cross joint based on the ID column so

**[0:41]** during interview they won't ask you to

**[0:43]** write the queries to get the number of

**[0:46]** Records they will directly tell you that

**[0:49]** there is table one with ID these are the

**[0:51]** records and table two these are the

**[0:54]** records and you they'll give you this

**[0:56]** kind of a table with total number of

**[0:58]** Records we need to find out

**[1:00]** so if we perform inner join between

**[1:02]** table one and table two how many records

**[1:04]** will be there in inner join similarly

**[1:07]** for lab join as well we perform left

**[1:09]** join on table one and table two how many

**[1:11]** records will be there in the output same

**[1:13]** for right join full join and cross join

**[1:16]** however in this video first we are going

**[1:19]** to check how we can get the total number

**[1:21]** of Records just by looking into the

**[1:24]** tables then we are going to perform it

**[1:27]** using SQL as well and check to verify

**[1:30]** our answers okay so these are the two

**[1:33]** table table one with ID 1 1 1 2 2 3 4

**[1:38]** and null null values then table two with

**[1:40]** ID 1 1 1 2 2 3 and null values and we

**[1:44]** are going to find out the number of

**[1:46]** records for inner join left join right

**[1:48]** join full join and cross joint now for

**[1:51]** inner join so what inner join does is it

**[1:54]** matches only common non-null values from

**[1:58]** both the tables for the first first one

**[2:01]** this one let's make it yellow from table

**[2:04]** one for the first record one there will

**[2:07]** be three matches in table two so for

**[2:10]** this one there will be three matches in

**[2:12]** table two so we'll get three ones one

**[2:16]** one one this three ones for this yellow

**[2:21]** one we will be getting now for the

**[2:24]** second one for the second one again

**[2:27]** we'll be getting three matching records

**[2:29]** in table two so again we'll get 31 this

**[2:34]** 31 is for this red one now for the third

**[2:38]** one in table one we'll be getting again

**[2:41]** three ones from table two so one one one

**[2:47]** three ones for the third one now for two

**[2:53]** right there are two matching records in

**[2:55]** table two for the first two in table one

**[2:58]** there are two matching records

**[3:00]** in table two so this two there will be

**[3:04]** two

**[3:05]** records we'll be getting two twos

**[3:10]** then now for the second two in table

**[3:13]** number one we'll be

**[3:14]** getting two matching records in table

**[3:17]** two so two two two records now for three

**[3:23]** in table one we'll be getting one

**[3:26]** matching record three in table two so

**[3:30]** let's change the color a little this

**[3:32]** three this three so here will be 1 three

**[3:36]** now for four there is no matching values

**[3:40]** so for inner joint four won't come here

**[3:42]** then we have null values so null values

**[3:45]** also won't come here as for inner joint

**[3:48]** it matches only common non null values

**[3:52]** from both the tables okay so how many

**[3:55]** records we are getting 1 2 3 so there

**[3:59]** are three Recs here then 4 5 6 7 8 9 10

**[4:06]** 11 12 13 14 so for inner joint in the

**[4:12]** output we'll get 14 records okay I hope

**[4:16]** you got it how we got 14 records for

**[4:18]** inner joint the same thing we are going

**[4:21]** to do it in SQL as well to check if it

**[4:23]** is matches with our now let's go for

**[4:26]** left joint what left joint does is it

**[4:29]** keep skips all the rows from table one

**[4:32]** and matches with table two wherever

**[4:35]** possible then for unmatched rows table

**[4:39]** one will have null for table 2 do ID now

**[4:44]** left joint it's simply inner joint plus

**[4:48]** unmatched rows from table one now in

**[4:53]** inner joint we got 14 records so 14

**[4:57]** records and the unmatched roads so what

**[5:00]** are the unmatched rows see 1 1 1 2 2 3

**[5:04]** these are the matching records which we

**[5:06]** get here in inner join as well left join

**[5:09]** is inner joint plus unmatched rows from

**[5:12]** table one and what are the unmatched

**[5:14]** rows four then these two null values for

**[5:18]** your understanding this null value and

**[5:21]** the second null value they are not the

**[5:23]** same both null values are different in

**[5:25]** SQL so unmissed values we are getting

**[5:30]** four null null for the left joint so

**[5:34]** what will be the total number of Records

**[5:36]** 14 then one then two then three so total

**[5:40]** will be 17 records for left joint now

**[5:44]** for right joint it's almost similar for

**[5:48]** right join we'll have inner joint plus

**[5:50]** unmatched rows from table two for left

**[5:54]** joint we got inner joint plus unmatch

**[5:57]** Row from table one for right join we get

**[6:00]** Inner joint plus unmatch rows from table

**[6:03]** two so for inner join we have 14 records

**[6:07]** then let's find out the unmatched rows

**[6:09]** from table two so there is only one

**[6:11]** record which is unmatched from table two

**[6:14]** that is the null value all this one one

**[6:16]** one 2 2 3 are matching with table one so

**[6:21]** we have only null values so only null

**[6:24]** will come so the total records is 14 + 1

**[6:27]** 15 so for right join we will have 15

**[6:30]** records okay for left join inner join

**[6:33]** plus unmatch rows from table one right

**[6:36]** join inner joint plus unmatched rows

**[6:38]** from table two now for full join for

**[6:42]** full join we'll have inner joint plus

**[6:46]** unmatched rows from table one for the

**[6:49]** left joint plus unmatched rows from

**[6:52]** table two for the right

**[6:55]** joint okay let me write it here so this

**[6:58]** will be the output for full joint inner

**[7:01]** joint plus unmatch rows from table one

**[7:05]** for left joint plus unmatch rows from

**[7:08]** table two for right join this will be

**[7:11]** the total record for full joint so for

**[7:14]** inner joint we have 14 unmatched rows

**[7:17]** from table one for left join is four

**[7:20]** null null so we will have four null n

**[7:23]** then for right join unmatch R is null

**[7:27]** let's past it here so we'll have

**[7:30]** 14 then 1 2 3 4 so 4 14 + 4 18 records

**[7:37]** in full join okay I didn't write it here

**[7:39]** the right for right join we got 15

**[7:41]** records earlier right okay now for cross

**[7:45]** join so in Cross join what happens is

**[7:49]** every Row in table one joins with every

**[7:52]** Row in table two it's a cartisian

**[7:56]** product of table one and table two so

**[8:00]** total records in table one is 1 2 3 4 5

**[8:04]** 6 7 8 9 okay nine records so for cross J

**[8:10]** we'll have nine into in table two number

**[8:14]** of Records one 2 3 4 5 6 7 so 9 into 7

**[8:21]** we have 63 records so in Cross join

**[8:26]** we'll have 63 records I hope you got the

**[8:30]** idea how you found the total number of

**[8:33]** records for inner join right left join

**[8:36]** right join full join and cross join

**[8:38]** let's go to SQL and check if we are

**[8:41]** getting the same result or not so for

**[8:43]** inner join we got 14 left joint 17 right

**[8:47]** join 15 full joint 18 cross joint 63 so

**[8:53]** manually we found that inner join has 14

**[8:55]** records left join has 17 records right

**[8:58]** join has 15 full join 18 cross joint

**[9:01]** 63 I have already written the query to

**[9:04]** create the table table one and table two

**[9:07]** and insert the values into table one and

**[9:10]** table two I'll also be adding this

**[9:12]** queries into the description so that you

**[9:14]** can create the table and verify it

**[9:16]** yourself the number of Records we'll be

**[9:18]** getting okay let's check our table for

**[9:21]** select start from table one to check

**[9:24]** table one so in table one we have ID we

**[9:27]** have nine records we have one 1 1 then 2

**[9:31]** 2 3 4 then null n this is our table one

**[9:37]** now let's check our table two so for

**[9:40]** table two we have seven records 1 1 1

**[9:43]** then 2 2 3 null these are the same table

**[9:48]** which were there in the question as well

**[9:50]** okay now let's check for inner join how

**[9:54]** many records we are getting it's very

**[9:56]** simple select start

**[9:59]** from table

**[10:01]** one for inner join you can simply write

**[10:05]** join or we can write inner join as well

**[10:08]** it depends upon us if we write inner

**[10:11]** join here that's also correct or we can

**[10:14]** simply write

**[10:16]** join table

**[10:19]** two on table

**[10:23]** one do ID equal to table 2 do ID

**[10:30]** so this is the query to perform iner

**[10:32]** joint select start from table one join

**[10:35]** table two on table 1. ID equal table 2.

**[10:39]** ID now let's run this query now let's

**[10:42]** check our output see we are getting 14

**[10:45]** records in the output so manually also

**[10:48]** we got 14 records now what we can do is

**[10:51]** instead of star we can write select

**[10:54]** count of star let's run this query see

**[10:58]** we are getting 4 records when we are

**[11:00]** performing inner joint so for inner

**[11:03]** joint we are getting 14 records and it

**[11:06]** matches with our previous calculation

**[11:09]** now let's perform left joint let's copy

**[11:12]** this query and paste it here first let's

**[11:15]** check the records for we check the count

**[11:17]** select start from table one here before

**[11:20]** join we need to write left so left join

**[11:23]** table two on table 1. ID equal table 2.

**[11:27]** ID now let's run this query now in the

**[11:31]** output we are getting 17 records see 17

**[11:35]** records and manually also we got 17

**[11:38]** records now let's count this query as

**[11:42]** well so select count of

**[11:45]** start from table one left join table two

**[11:49]** on table 1. ID equal table 2. ID so we

**[11:53]** are getting 17 records 17 records for

**[11:56]** Live join now if we check see we we got

**[11:59]** 17 when we performed it manually as well

**[12:02]** now for right join let's copy this and

**[12:06]** paste it here let's make it right we

**[12:10]** just need to make it right wherever we

**[12:12]** have left okay select start from table

**[12:15]** one right join table two on table 1. ID

**[12:18]** equal table 2. ID now run this

**[12:22]** query see we are getting 15 records for

**[12:27]** right join

**[12:29]** now if we run this query count query as

**[12:32]** well to count the number of Records

**[12:35]** let's run this we are getting 15 so for

**[12:41]** right join we are getting 15 records now

**[12:44]** let's perform full joint full joint so

**[12:48]** here instead of right we can write full

**[12:51]** and we'll be getting the output for the

**[12:54]** full joint select start from table one

**[12:56]** full joint table two on table 1. ID

**[13:01]** equal table 2. ID let's run this query

**[13:04]** and check how many records we are

**[13:07]** getting so we are getting 18 records for

**[13:10]** full

**[13:12]** join now if we perform count as well

**[13:16]** select count star from table one full

**[13:19]** join table two on table 1. ID well table

**[13:22]** 2. ID and if we run

**[13:24]** this we are getting 18 as the output so

**[13:28]** full R joint we are getting 18 and

**[13:32]** manually also we got 18 as the output

**[13:35]** now let's perform cross joint cross

**[13:38]** join select start from table

**[13:44]** one cross

**[13:46]** join table

**[13:49]** two now in cross joint we don't have to

**[13:52]** mention the condition on which we are

**[13:55]** joining like we did in full join left

**[13:57]** join inner join

**[13:59]** okay we simply need to write cross joint

**[14:02]** and mention the table with which we want

**[14:04]** the cross joint now let's run this

**[14:06]** query so how many records we are getting

**[14:09]** we are getting 63 records for cross

**[14:12]** joint manually also we got 63 records

**[14:17]** okay now let's count the values as well

**[14:21]** select count to start from table one

**[14:25]** cross join table two now we are getting

**[14:28]** 63 records here as well for frost joint

**[14:32]** so here it is

**[14:34]** 63 now manually also we got

**[14:38]** 63 so this is how we can do it to sum up

**[14:43]** for inner joint we want all the matching

**[14:46]** records and this should be non null

**[14:51]** values okay for inner joint we want all

**[14:54]** the matching records which should be non

**[14:57]** null values for left left joint the

**[15:00]** number of Records will be inner joint

**[15:02]** plus unmatched rows from table one for

**[15:05]** right joint it will be inner joint plus

**[15:09]** unmatch rows from table two for full

**[15:13]** joint it will be inner joint plus

**[15:15]** unmatch rows from table one for left

**[15:18]** joint plus unmatch rows from table two

**[15:21]** for right joint now for cross joint it

**[15:24]** will be a cartisian product of the

**[15:27]** number of Records in table one into

**[15:30]** table two so table one we have nine

**[15:33]** records so nine in table two we have

**[15:36]** seven records so 9 * by 7 we are getting

**[15:39]** 63 this is how we can manually get the

**[15:43]** number of Records in inner join left

**[15:45]** join right join full joint and cross

**[15:48]** joint I hope you got the idea how we can

**[15:50]** perform it if you have any queries you

**[15:53]** can write it in the comment section

**[15:55]** we'll look into it and answer it

**[15:58]** accordingly thank you we'll see you in

**[16:00]** the next video