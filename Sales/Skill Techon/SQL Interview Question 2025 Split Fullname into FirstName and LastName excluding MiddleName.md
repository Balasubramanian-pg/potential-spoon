# SQL Interview Question 2025 | Split Fullname into FirstName and LastName excluding MiddleName

Video ID: JnZeVcS__Bw
Source: https://www.youtube.com/watch?v=JnZeVcS__Bw

---

**[0:00]** hello and welcome to skill tathan this

**[0:03]** is SQL interview questions and answer

**[0:05]** Series today we are going to look into

**[0:08]** one of the SQL question asked in an

**[0:10]** interview so the question is to write a

**[0:13]** SQL query to split a full name column

**[0:17]** into first name and last name and we

**[0:20]** need to assume that the names are

**[0:22]** separated by single

**[0:24]** space we have been given an input table

**[0:27]** where we have ID and full name then the

**[0:29]** output table where we have ID full name

**[0:32]** first name and last name if we look into

**[0:35]** the input

**[0:37]** table all these names except Emily Rose

**[0:41]** Patrick has two words in it the first

**[0:44]** name and the last name however the

**[0:47]** ID3 has first name middle name and last

**[0:50]** name and the in the output we only want

**[0:54]** first name and the last name not the

**[0:55]** middle name so for all this Pros we only

**[0:59]** want the first name and the last name so

**[1:02]** let's go to SQL and check how we can do

**[1:04]** it practically okay I have already

**[1:07]** written the query to create the table

**[1:09]** and insert the values so let me run

**[1:12]** this okay we have created the table now

**[1:15]** let's insert the values okay now let us

**[1:19]** check the table so this is our table ID

**[1:22]** full name which was given in the input

**[1:24]** table okay now let's write the query for

**[1:28]** the solution

**[1:31]** okay to solve this what we are going to

**[1:33]** do is we are going to use one method

**[1:35]** called split part so let's write this

**[1:38]** select so we want the full

**[1:41]** name column so let's write it full name

**[1:45]** comma now we are going to write the

**[1:50]** splitcore part so this is a method where

**[1:54]** we can split the words using a space or

**[1:59]** Comm so split part so in Split part we

**[2:02]** are going to split the column full name

**[2:05]** so let's write it here full name comma

**[2:07]** and we are going to split it based on

**[2:10]** the space in the names so if you see

**[2:12]** John do here we have a space between

**[2:15]** these two names first name and last name

**[2:17]** John space do so we are going to sp