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

**[2:17]** John space do so we are going to split

**[2:19]** it based on a

**[2:22]** space now comma we are going to write it

**[2:25]** as

**[2:26]** one now this we are going to give it as

**[2:30]** as a LS called

**[2:32]** first underscore

**[2:34]** name comma now for the next

**[2:38]** part let's copy this now paste it now

**[2:43]** here instead of one we going to write it

**[2:45]** as two and this will be as last

**[2:53]** name from the person St

**[2:58]** persons now let's let's run this

**[3:04]** query so if we look into the output

**[3:06]** table we got it full name first name and

**[3:08]** last name now John do we are getting

**[3:11]** John do Emma Watson Emma Watson but for

**[3:16]** Emma Rose Patrick we are getting Emma

**[3:19]** Rose so what's happening is in this part

**[3:23]** split part full name space one as first

**[3:27]** name it extracts the first part of the

**[3:31]** full name now here here it extracts the

**[3:36]** second part of the full

**[3:38]** name that's why from Emily Rose Patrick

**[3:41]** we're getting Rose now if we write it as

**[3:44]** three then run

**[3:48]** it see for Emily Rose Patrick they're

**[3:50]** getting the third part Patrick but as

**[3:53]** joho and all other names doesn't have a

**[3:56]** third part we're not getting the third

**[3:58]** part here

**[4:00]** so what we can do is let's remove this

**[4:03]** so there is one more method we can use

**[4:07]** here what we can do is along with split

**[4:11]** part we need to use array length and

**[4:15]** string to array methods so how we can

**[4:18]** write it is okay let's split full name

**[4:26]** comma this space will be there

**[4:30]** after that we need to write array

**[4:32]** underscore

**[4:34]** length in the

**[4:36]** bracket we need to write string

**[4:41]** underscore

**[4:42]** 2core

**[4:45]** array in the bracket we'll have full

**[4:48]** name column full

**[4:52]** name

**[4:53]** comma

**[4:55]** space after this we need to write it as

**[4:58]** one

**[4:59]** now let's run this

**[5:03]** query okay so JN do JN do J is first

**[5:07]** name do for Emily R Patrick Emily then

**[5:11]** Patrick is the last name this is how we

**[5:13]** can get the first name and last name

**[5:15]** excluding the middle name from here so

**[5:18]** how it's working is this string to array

**[5:20]** full name comma space what it does it it

**[5:24]** converts the full into an array of

**[5:27]** words okay now we are ch