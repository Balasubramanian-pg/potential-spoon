# SQL Interview Question | Common Questions Asked on Recursive CTE

Video ID: hQMy6ZlKDhQ
Source: https://www.youtube.com/watch?v=hQMy6ZlKDhQ

---

**[0:00]** hello and welcome to skill teaton so

**[0:03]** we'll be solving three questions first

**[0:04]** one is generating a sequence of numbers

**[0:07]** so we are going to generate a sequence

**[0:09]** of numbers between 1 and 10 using

**[0:11]** recursive CT we'll also look into how to

**[0:14]** generate a sequence of even numbers and

**[0:17]** odd numbers as well second we are going

**[0:19]** to look into generate a series of De so

**[0:22]** we are going to generate a list of Dees

**[0:24]** between two given

**[0:26]** dates and also we are going to look into

**[0:28]** how to calculate factorial using

**[0:31]** recursive C so let's go to SQL and check

**[0:35]** how we can do it okay let's now solve

**[0:37]** the first question so first question is

**[0:40]** generate a sequence of numbers and the

**[0:42]** question is we need to generate a

**[0:44]** sequence of numbers from 1 to 10 so

**[0:48]** first we need to write the recursive

**[0:50]** Clause so let me show you the syntax

**[0:53]** once again the syntax is with recursive

**[0:56]** then we need to provide the CT name

**[0:59]** columns it's

**[1:02]** optional then we need to write s then

**[1:05]** the first anchor query we need to write

**[1:07]** then Union all after that we need to

**[1:10]** write the recursive query with a where

**[1:12]** Clause then from the CT we are going to

**[1:15]** extract the values so let's start with

**[1:18]** this syntax let's start so first we need

**[1:20]** to write with

**[1:24]** recursive let's name this recursive

**[1:27]** query as

**[1:28]** number as

**[1:31]** yes okay now let's write the anchor

**[1:34]** query let me name it as anchor

**[1:37]** query

**[1:40]** Anor so it will be understandable more

**[1:43]** better way anchor query

**[1:46]** select one as

**[1:52]** num Union

**[1:55]** all okay we need to write U here Union

**[1:58]** all now

**[2:00]** we need to increment the values by one

**[2:02]** so we are selecting one as the first

**[2:04]** value in Anchor query now in recursive

**[2:06]** query we'll increase it by plus one

**[2:09]** again and again in the repetitive Loop

**[2:12]** so next one is recursive part right

**[2:18]** so

**[2:22]** varable

**[2:24]** num plus 1 from so as I explained

**[2:29]** earlier so this recursive query will

**[2:31]** take values from this city this anchor

**[2:34]** query part right so we name this city as

**[2:38]** numbers so from we going to write

**[2:42]** numbers where now we need to write the

**[2:45]** termination condition on which point our

**[2:48]** recursive query should stop the

**[2:51]** iteration so where num less than

**[2:57]** 10 so this is our 10 termination

**[3:00]** condition now let's get this values

**[3:04]** select start from

**[3:07]** numbers now let's run this

**[3:12]** query okay there is an error okay this

**[3:16]** there is an spelling mistake here okay

**[3:19]** it's done now let's run this again okay

**[3:23]** see we got the values from 1 till

**[3:27]** 10 now let me explain this whole query

**[3:30]** part by part so what happening here is

**[3:34]** the with recursive Clause allows the

**[3:36]** definition of a recursive Common Table

**[3:39]** expression now a recursive city has two

**[3:42]** parts anchor query and recursive query

**[3:46]** now the in this Anor query we are

**[3:49]** providing the Bas case which provides

**[3:52]** the initial value for the

**[3:54]** recursion now in the recursive

**[3:56]** query that is the iterative step that

**[3:59]** Builds on the result of the previous

**[4:01]** iteration and references the city

**[4:05]** cell together the anchor query and the

**[4:08]** recursive query generates a sequence of

**[4:11]** rows by repeatedly applying the

**[4:14]** recursive logic until a termination

**[4:17]** condition is met which is written in the

**[4:19]** where

**[4:20]** Clause now this anchor query part select

**[4:24]** one as num this is the best case of the

**[4:27]** recursion it produces the first first

**[4:29]** row in the sequence with the value one

**[4:32]** in the column named num now at this

**[4:35]** stage the numberers C contains is one

**[4:39]** then comes the recursive query part so

**[4:42]** the recursive query references the

**[4:45]** number itself in the city so it takes

**[4:48]** the most recent value from numbers which

**[4:50]** is one then adds one to it this

**[4:54]** generates the next number in the

**[4:56]** sequence now this iteration continues

**[5:00]** until the value of num is less than

**[5:04]** 10 the where num less than 10 Close

**[5:07]** ensures the recursion stops when the

**[5:10]** number reaches 10 without this condition

**[5:14]** the recursion would continue

**[5:16]** indefinitely causing an error so we need

**[5:19]** to make sure whatever the condition we

**[5:22]** are putting in the work

**[5:25]** Clause it Mets at one time and gets

**[5:28]** stopped

**[5:30]** now this Union all what it does is it

**[5:33]** combines the result of the anchor query

**[5:36]** and the recursive

**[5:38]** query and Union all retains all rows

**[5:41]** including duplicates if any this is

**[5:44]** necessary for generating sequential

**[5:46]** numbers the recursive query is

**[5:49]** repeatedly applied to the output of th