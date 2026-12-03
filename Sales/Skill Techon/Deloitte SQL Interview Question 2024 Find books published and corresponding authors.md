# Deloitte SQL Interview Question 2024 | Find books published and corresponding authors

Video ID: yVmCMPFlv-U
Source: https://www.youtube.com/watch?v=yVmCMPFlv-U

---

**[0:00]** hello and welcome to skill teaton this

**[0:03]** is SQL interview questions and answer

**[0:05]** Series today we are going to look into

**[0:07]** one of the SQL interview question

**[0:10]** recently asked so we have been given an

**[0:12]** author's table and a books table in

**[0:15]** author's table we have author ID author

**[0:17]** name so we have five author IDs and five

**[0:20]** author names A B CDE e then we have book

**[0:23]** ID author ID book title then the

**[0:27]** publication year

**[0:30]** in the output first we need to list all

**[0:32]** the authors and the number of books

**[0:34]** written so first will be author name and

**[0:37]** the number of books written by the de

**[0:39]** author then we need to find the books

**[0:42]** published in the last year and the

**[0:44]** corresponding

**[0:46]** authors so we need to write a query to

**[0:49]** list all the authors and number of books

**[0:51]** written and find the books published in

**[0:53]** the last year and corresponding authors

**[0:56]** so let's go to SQL and check how we can

**[0:58]** do it

**[1:00]** okay I have already written the query to

**[1:02]** create the tables and insert the values

**[1:04]** first we are creating an author's table

**[1:07]** where we have author ID and author name

**[1:09]** so let's run this now we are creating a

**[1:12]** books table where we have book ID author

**[1:15]** ID book title publication year then we

**[1:18]** have a foreign key as well so let's run

**[1:21]** this now let's insert the values into

**[1:24]** the author's

**[1:25]** table now we are going to insert the

**[1:28]** values in the books table

**[1:30]** so let's run this now let's check our

**[1:33]** table so it's very simple to check the

**[1:36]** table select star from the table name

**[1:39]** from which you want to check the records

**[1:41]** so select star from authors let's run

**[1:43]** this so we have author ID author name so

**[1:46]** we have five records with five author

**[1:48]** IDs and five author names then let's

**[1:50]** check our books table so in the books

**[1:53]** table we have 10

**[1:56]** records with book ID author ID book

**[1:58]** title and public application here so

**[2:01]** let's go to our first question so first

**[2:03]** we need to list all the authors and

**[2:05]** number of books written so for this we

**[2:09]** are going to use left join and we are

**[2:11]** going to group the tables with author

**[2:14]** name so let's write our query select so

**[2:18]** from author's table we want the author

**[2:20]** name so a

**[2:22]** do

**[2:25]** name so here I'm writing a do author

**[2:28]** name because in the subsequent steps we

**[2:31]** are going to give author author's table

**[2:34]** as an alas as a so before writing that

**[2:37]** so select let's remove this so

**[2:41]** from we are going to author's table so

**[2:45]** we'll give it as the ls a and we are

**[2:48]** going to use left join so left join

**[2:52]** books table and we are going to give it

**[2:54]** as LSS B so now it will be easier to

**[2:58]** understand so select so from 