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

**[2:58]** understand so select so from author's

**[3:01]** table a we want author name a

**[3:05]** do author

**[3:09]** name

**[3:11]** comma we

**[3:13]** want count of the books so we are going

**[3:17]** to count the book IDs we are going to

**[3:20]** use the aggregation

**[3:21]** function and we are going to apply it on

**[3:24]** B do book ID

**[3:29]** and we are going to give this count of

**[3:32]** b. book ID as a LS

**[3:36]** number

**[3:39]** books now we want from author's table

**[3:42]** left join books

**[3:45]** B now we need to give the condition on

**[3:49]** which we are going to join the two

**[3:51]** tables so we are going to join the two

**[3:53]** tables based on author ID so a do author

**[3:57]** ID should be equal to B do

**[4:02]** ID and we are to group the tables by a

**[4:07]** do name now let's run this query to

**[4:12]** check our output so we got the output so

**[4:15]** we have author C two books B two books e

**[4:21]** two books author a also has written two

**[4:23]** books and author D has also written two

**[4:26]** books so all the authors has written two

**[4:29]** books

**[4:31]** now let me explain this query to you

**[4:34]** again so first we are selecting a auor

**[4:37]** name so we are selecting the name of the

**[4:39]** author from the author's

**[4:43]** table and we have given it as a LSS a

**[4:46]** author table LSS a that's why we are

**[4:49]** writing a do author name now this count

**[4:52]** B do B ID as number of books we are

**[4:56]** counting the number of books for each

**[4:58]** author and the earliest of this count

**[5:02]** is number of

**[5:06]** books now from we are selecting author's

**[5:10]** table a so we are specifying the

**[5:13]** author's table and giving it as LSS a

**[5:16]** then we are using left

**[5:18]** join books table B giving it as LS as a

**[5:23]** B on on the condition a do author ID

**[5:27]** equal to B do author ID so we are

**[5:29]** performing a left join between author

**[5:32]** table a and the books table

**[5:35]** B on the author ID field this ensures

**[5:39]** that all the authors are included in the

**[5:41]** result even if they have not written any

**[5:45]** books now we are grouping by a author

**[5:48]** name so this groups the result by the

**[5:51]** author's names this is necessary to get

**[5:53]** the count of the books for each author

**[5:56]** so this is how we are solving the query

**[6:01]** okay now let's go to the next question

**[6:04]** next we need to find the books published

**[6:06]** in the last year and the corresponding

**[6:10]** authors for this what we are going to do

**[6:13]** is we are going to use inner join and we

**[6:16]** are going to use the where close to get

**[6:20]** the necessary

**[6:22]** output okay so first select so we will

**[6:26]** be selecting something as we are going

**[6:28]** to join to so from we are going to join

**[6:31]** table B so we are giving it as l b and

**[6:35]** we are going to use inner join so we can

**[6:37]** write join or we can write as inner join

**[6:40]** as well and we are going to join process

**[6:43]** table

**[6:44]** a now let's write what we want in the

**[6:47]** select statement so in the select

**[6:50]** statement we want book title we do

**[6:56]** book comma we want author name a do

**[7:02]** author

**[7:03]** name see find the books published in the

**[7:06]** last year and corresponding authors here

**[7:08]** from here we can understand that we want

**[7:10]** the book title and the author

**[7:15]** name now from books B we are going to

**[7:19]** join authors a on the condition now the

**[7:23]** condition is where B

**[7:27]** do should be equal to a do

**[7:33]** now we are going to use we close to

**[7:35]** filter out the data and we are going to

**[7:38]** use the function extract to extract the

**[7:41]** year so we want the records from last

**[7:44]** year so

**[7:49]** exct

**[7:51]** here B do publication

**[7:54]** here publication

**[7:57]** yeah and this year should be equal to we

**[8:02]** going to use the extract function here

**[8:03]** again

**[8:05]** extract

**[8:07]** here

**[8:09]** from

**[8:11]** underscore B then we are going to use

**[8:15]** minus

**[8:16]** one now let's run this query to check

**[8:19]** our

**[8:20]** output so we got that author book title

**[8:25]** and author name we have six records so

**[8:28]** six books will published in the last

**[8:30]** year by authors a so authors author a

**[8:34]** published two books book one book two

**[8:37]** then author B published book two author

**[8:40]** C published book one then author D

**[8:43]** published book two and author e

**[8:45]** published book one so these are the six

**[8:49]** books published in the last

**[8:51]** year now let me explain this query again

**[8:55]** so first we are using the select close

**[8:58]** to select

**[9:00]** B do book title so we are selecting the

**[9:02]** title of the book from books table which

**[9:04]** is lest as

**[9:07]** B then we are selecting the author name

**[9:10]** from the author's table and we are using

**[9:13]** a do author name because the author's

**[9:16]** table we have given it as LSS

**[9:20]** a now from Clause we are specifying the

**[9:24]** books table and we are giving it as lssb

**[9:28]** then we are join the author's table

**[9:33]** a on the B do author ID equal to a do

**[9:37]** author ID so we are performing an inner

**[9:39]** joint between the book's table and the

**[9:42]** author's table on the author ID field

**[9:45]** and this ensures that only books with

**[9:48]** corresponding authors are included in

**[9:51]** the

**[9:51]** result now we are using the work close

**[9:55]** to filter out our data so this function

**[9:58]** extract Year from B do publication year

**[10:02]** this extracts the year part from the

**[10:04]** publication year field in the books

**[10:09]** table now this extract Year from current

**[10:12]** de function so here we are extracting

**[10:15]** the year part from the current date

**[10:18]** what's the current date when we are

**[10:20]** looking into the

**[10:23]** result and this minus one is because we

**[10:26]** substracts one from the current year to

**[10:29]** get the previous year now overall this

**[10:32]** we close filters the result to include

**[10:35]** only those books that we published in

**[10:37]** the previous year so that's how we are

**[10:40]** solving this

**[10:42]** queries I hope you got an idea how to

**[10:44]** solve these two queries thank you we'll

**[10:47]** see you in the next video