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

**[5:27]** words okay now we are checking the array

**[5:33]** length of this array of words so this

**[5:37]** array of wordss what will happen string

**[5:39]** to array it will convert into array of

**[5:41]** words so John do will have two words

**[5:44]** John and do then Emily Ros Patrick

**[5:47]** you'll have three words Emily Ros

**[5:49]** Patrick like that then it is going to

**[5:53]** count the length of the are so for joho

**[5:55]** the length will be two for Emma Watson

**[5:58]** it will be two for em r a trick the

**[6:01]** length will be

**[6:02]** three now this one here we have written

**[6:06]** it's because of the one dimensional

**[6:08]** array that we are going converting it

**[6:10]** into so this method what it does is it

**[6:14]** ensures that the last name is correctly

**[6:16]** assigned even if there are multiple

**[6:19]** middle names this is how we are

**[6:22]** extracting the first name and last name

**[6:25]** irrespective of the full name having

**[6:27]** middle name or not I hope you got it so

**[6:32]** if you want to understand it more better

**[6:34]** way let's do one thing let's copy this

**[6:39]** then let's paste it here what we can do

**[6:43]** is let's remove

**[6:45]** this

**[6:47]** okay

**[6:50]** now

**[6:52]** let's remove this as

**[6:55]** well copy this now let's remove this so

**[6:59]** will get an idea what's happening

**[7:03]** here okay now let's run

**[7:06]** this see this is how it's working so for

**[7:09]** joho we are getting ARR L array length

**[7:12]** two Emma Watson error length 2 Emy Emily

**[7:16]** Ros Patrick we are getting the array

**[7:18]** length three so this is how it's getting

**[7:21]** the array length now in this split part

**[7:26]** right let me show you

**[7:29]** how it is

**[7:30]** working

**[7:33]** okay so once we are getting the arror

**[7:36]** length here it will

**[7:38]** be for the First full name joho it will

**[7:42]** be two for Emma Watson it will be two so

**[7:46]** we are getting the second part of the

**[7:48]** full name then for Emily Ros Patrick

**[7:51]** this will be three so it will be three

**[7:55]** so we'll be getting the petrick this is

**[7:58]** how it's working I hope you got the idea

**[8:01]** how we are using split part for the

**[8:03]** first name then split part along with

**[8:06]** array length and string to array to

**[8:09]** extract the last

**[8:13]** name thank you we'll see you in the next

**[8:15]** video