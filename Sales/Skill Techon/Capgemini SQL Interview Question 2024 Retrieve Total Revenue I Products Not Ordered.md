# Capgemini SQL Interview Question 2024 | Retrieve Total Revenue I Products Not Ordered

Video ID: osxYW3MIt84
Source: https://www.youtube.com/watch?v=osxYW3MIt84

---

**[0:00]** hello and welcome to skill teaton this

**[0:03]** is SQL interview questions and answer

**[0:05]** Series today we are going to look into

**[0:07]** one of the SQL interview question so we

**[0:10]** have been given a product table so we

**[0:12]** have product ID product name and product

**[0:15]** price then we have an orders table where

**[0:18]** we have order ID product ID quantity and

**[0:21]** Order date so we have been given two

**[0:24]** questions we need to retrieve the total

**[0:26]** revenue generated from each product

**[0:30]** then we need to find the products that

**[0:32]** have not been ordered at all so these

**[0:35]** are the two questions we need to find

**[0:37]** the solutions for so let's go to SQL and

**[0:40]** check how we can do

**[0:42]** it okay I've already written the query

**[0:45]** to create the table so let's run this

**[0:48]** query so first we are creating a product

**[0:50]** table with product ID product name and

**[0:52]** product price let's run this then we are

**[0:55]** creating a ORD table which order ID

**[0:59]** product ID quantity order dat so let's

**[1:02]** run this as

**[1:04]** well now let's insert our values in the

**[1:06]** products

**[1:08]** table let's run this now let's check our

**[1:12]** products table so our product table has

**[1:15]** been generated so we have product ID

**[1:18]** product name and product price and we

**[1:20]** have 10 records in the products table

**[1:24]** now let's insert the values in the

**[1:27]** orders table so let's insert these

**[1:29]** values

**[1:31]** let's run this now let's check our

**[1:33]** orders table it's very simple select

**[1:36]** start from orders the table name so

**[1:40]** let's run this so the orders table is

**[1:42]** also generated we have order ID product

**[1:45]** ID quantity and Order date here also we

**[1:48]** have 10 reords now let's solve our

**[1:51]** queries first we need to find the total

**[1:55]** revenue generated from each product so

**[1:59]** to find the total revenue generated from

**[2:01]** each product what we need to do is we

**[2:04]** need to join the orders and products

**[2:05]** table and calculate the revenue for each

**[2:09]** product now let's write the query so

**[2:12]** select so we'll be giving the product

**[2:16]** table the alas name as P so we'll be

**[2:18]** using p dot product

**[2:22]** name

**[2:25]** comma we are going to use the sum

**[2:27]** aggregation function sum to calculate

**[2:30]** the revenue so from order table we want

**[2:34]** the quantity so o do

**[2:40]** quantity

**[2:41]** plus we want the product Price p do

**[2:49]** product and this will give the ls M

**[2:53]** total

**[2:58]** seven from the want the orders orders

**[3:03]** o now we are going to use join so this

**[3:07]** join means the inner joint so we are

**[3:10]** going to use the inner join so we are

**[3:12]** going to join

**[3:13]** products p on now we are going to give

**[3:18]** the condition where so on we want to

**[3:21]** join the orders table and products table

**[3:25]** on o do product

**[3:28]** ID equ Al to P do product

**[3:34]** ID and we group the item we are going to

**[3:38]** use Group by P do

**[3:43]** name now let's run

**[3:49]** this so we got our result so we have

**[3:52]** product name and total revenue so for

**[3:55]** for product J we have total revenue 57

**[3:59]** for product V we have total revenue 35

**[4:02]** for product H 48 e32 a25 f36 c25 and

**[4:10]** i51 so we used join and the aggregation

**[4:14]** function sum to get the total

**[4:17]** revenue so here join we used inner join

**[4:21]** to combine records from orders and

**[4:24]** products table based on the matching

**[4:27]** product ID

**[4:30]** then we selected here we selected the

**[4:32]** product name from the products table and

**[4:35]** we calculated the total revenue using

**[4:38]** the aggregation function okay I think

**[4:41]** here we made a mistake so this won't be

**[4:44]** plus sign actually it will be a

**[4:45]** multiplication sign because quantity

**[4:49]** into product price and the summation of

**[4:52]** all the quantity into product price will

**[4:54]** be the total revenue not the plus sign

**[4:56]** so let's run this again

**[4:59]** so now we'll get the correct total

**[5:02]** revenue from each product So Pro from

**[5:05]** product J we have 110 B 75 H 135 like

**[5:09]** that for i50 so we need to use the

**[5:14]** multiplication multiplied quantity into

**[5:17]** price then we sum up all these values to

**[5:20]** get the total revenue then we used Group

**[5:23]** by close to group the results by product

**[5:26]** name to get the total revenue for each

**[5:29]** product

**[5:31]** now let's go to the next

**[5:33]** query we need to find the products which

**[5:36]** are not ordered at all so to find the

**[5:39]** products that have not been ordered we

**[5:41]** will use a left joint and check for null

**[5:44]** values in the orders table we are going

**[5:47]** to write

**[5:48]** select P do

**[5:52]** name

**[5:56]** table P we'll give it as a list p

**[6:00]** now we are going to use left

**[6:05]** join left orders table or on the

**[6:10]** condition to join the table sir P do

**[6:16]** product ID should be equal to O do

**[6:19]** product

**[6:22]** ID and we are going to use where close

**[6:26]** to filter out the items so where

**[6:30]** o do ID is

**[6:35]** null now let's run this

**[6:39]** query uh let's check our

**[6:41]** output so we have product D and G so

**[6:46]** from these two products product D and G

**[6:50]** there is not a single order from them

**[6:52]** that's why we are getting

**[6:55]** this so here we are going using left

**[6:58]** joint so we use use a left joint to

**[7:00]** include all the records from products

**[7:02]** table and the matching records from the

**[7:05]** orders

**[7:07]** table if there is no match the result is

**[7:10]** null on the side of the orders table

**[7:13]** then we are using the work Clause we

**[7:16]** filter the results where the order ID is

**[7:18]** null which means those products have not

**[7:20]** been

**[7:23]** ordered I hope it's clear to you thank

**[7:27]** you we'll see you in the next video