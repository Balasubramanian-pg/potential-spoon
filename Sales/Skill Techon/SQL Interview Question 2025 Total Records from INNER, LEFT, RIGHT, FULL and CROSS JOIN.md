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

**[5:04]** these are the matching 