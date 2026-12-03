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

**[5:49]** repeatedly applied to the output of the

**[5:51]** previous iteration until the termination

**[5:54]** condition is met now in the final query

**[5:56]** we wrote select star from numbers this

**[5:58]** retrieves all rows generated by the

**[6:01]** recursive City by the end of recursion

**[6:04]** the number City contains a sequence of

**[6:07]** numbers from 1 to 10 this is how it's

**[6:11]** working okay now

**[6:13]** suppose you want only the even values

**[6:19]** suppose even values from 1 to 10 what we

**[6:22]** can do is we can modify this query a

**[6:25]** little and we'll get the output okay

**[6:28]** let's try this this okay suppose

**[6:31]** generate a sequence

**[6:33]** of even numbers from 1 to

**[6:36]** 10 okay now what we are going to do is

**[6:40]** let's copy this query we'll make a

**[6:42]** slight change in the query

**[6:45]** so so let's start with two so two is the

**[6:49]** first even number so here also we are

**[6:51]** going to write num + 2 so 2 will be the

**[6:54]** first value then 2 + 2 4 will be the

**[6:57]** first value then until the number number

**[6:59]** is less than 10 it will repeat okay now

**[7:04]** let's run the

**[7:06]** square see we got all the values even

**[7:09]** numbers from 1 to 10 2 4 6 8

**[7:13]** 10 in the same way we can get the OD

**[7:18]** values as

**[7:19]** well this is very simple suppose we want

**[7:23]** odd values let's write it odd here so

**[7:26]** the first odd value is one

**[7:30]** okay so this num + 2 let it remain as it

**[7:33]** is because 1 + 2 is 3 then 3 + 2 will be

**[7:37]** 5 5 + 2 will be 7 7 + 2 will be 9 like

**[7:41]** that it will work okay let's run this

**[7:46]** query now let's check our output see we

**[7:49]** got 1 3 5 7 9 and

**[7:54]** 11 this is how it works okay now let's

**[7:58]** look into the next question so the next

**[8:01]** question

**[8:02]** is we need to generate a series of debts

**[8:06]** between two given Debs which is 15th

**[8:09]** December 2024 and 10th January

**[8:14]** 2025 so we need to generate all the

**[8:17]** dates between 15 December 2024 till 10th

**[8:21]** January

**[8:22]** 2025 using recursive City okay so let's

**[8:27]** start with

**[8:32]** recursive let's name our city as deore

**[8:37]** series as

**[8:40]** bracket first we are going to write our

**[8:43]** anchor query let me write here anchor

**[8:47]** query so our anchor query will be

**[8:52]** select so our given date is 15th

**[8:57]** December 2024 right select this one so

**[9:02]** now we are going to convert this into

**[9:05]** date data type okay this is a string we

**[9:09]** going to convert it into dat and name it

**[9:12]** as

**[9:14]** deore Val

**[9:17]** okay then Union

**[9:21]** all now we are going to write

**[9:24]** our recursive query

**[9:27]** part recursive

**[9:30]** query so now in recursive query we are

**[9:33]** going to increment the date by one so

**[9:36]** select so we are going to use this dead

**[9:39]** value to increment so select dead Value

**[9:42]** Plus

**[9:45]** inter one day from the city de series

**[9:50]** let's copy this where this dead value is

**[9:55]** less than this 10th January 2025 five

**[10:00]** okay let's make this as date data type

**[10:03]** as well Cate col

**[10:07]** colum so this is our termination

**[10:10]** condition now let's quy the select date

**[10:16]** value date

**[10:18]** series okay now let's run this

**[10:24]** quy okay we are getting an error here so

**[10:27]** the error is

**[10:29]** recursive query date series column one

**[10:32]** has the type date in non- recursive ter

**[10:35]** but the type time stamp without the time

**[10:38]** zone overall okay so we are getting an

**[10:41]** error here because of this part okay so

**[10:45]** here we have directly mentioned it as a

**[10:48]** de data type in the where Clause as well

**[10:51]** however here it is calculating as a time

**[10:54]** zone data type so we need to convert

**[10:56]** this into Data as well so let's do that

**[11:00]** okay select let's put all of this

**[11:05]** sorry this part let's put all of this

**[11:08]** inside a

**[11:09]** bracket and convert this into de type

**[11:14]** okay now let's run this this should

**[11:18]** work okay it's

**[11:21]** working so we got a series of

**[11:26]** Deb okay there are too many values

**[11:30]** okay see from 15 December we got 16 17

**[11:34]** 18 19 till 10th January

**[11:39]** 2025 so this is how you can generate a

**[11:41]** sequence of date using recursive query

**[11:46]** you can also use order by close here

**[11:48]** order by date

**[11:51]** value so this is an ascending order

**[11:54]** let's make it

**[11:55]** descending let's run this query

**[11:59]** see we got this in descending order the

**[12:04]** output from 10 January it's starting and

**[12:07]** ending at 15

**[12:10]** December so this is how we can do

**[12:12]** that now how this is working is so this

**[12:16]** is the recursive close part so where we

**[12:19]** are naming a city as de Series in the

**[12:22]** anchor query we are selecting the date

**[12:25]** first date from which our iteration

**[12:27]** should start so this is 15 December and

**[12:30]** we are converting this into date data

**[12:32]** type and naming it as dator value so in

**[12:36]** the recursive query part we are

**[12:37]** increasing this dead value by one day so

**[12:42]** the interval is one day then we are

**[12:44]** converting this into dead data type as

**[12:46]** well now in the workf CLA we gave the

**[12:50]** condition that this dead value should be

**[12:52]** less than 10th January

**[12:54]** 2025 until then this condition should

**[12:57]** met and the recursive queries should

**[12:59]** iterate then we use the select Clause so

**[13:03]** de value from the city de series then we

**[13:06]** ordered it by descending order we can

**[13:08]** order it by ascending as

**[13:11]** well now if you want you can get the

**[13:15]** alternate days as well just increase it

**[13:18]** by two you'll get alternate days so

**[13:22]** suppose we want the alternate days

**[13:24]** between 15 December 2024 till 10 January

**[13:28]** so we change the the interval to 2 day

**[13:31]** now let's run this

**[13:33]** query see we got the alternate disc 10th

**[13:37]** January 8th January 6th January like

**[13:40]** that so we can do like that as well so

**[13:43]** we can do many modifications based on

**[13:46]** our need however this is the query to

**[13:49]** get

**[13:50]** the list of dates between two given

**[13:54]** dates okay now let's move to the next

**[13:57]** question so the third question is

**[14:01]** compute the factorial of a number five

**[14:03]** using a recursive CT okay let's write

**[14:07]** this so first we need to write the

**[14:09]** recursive close with

**[14:13]** recursive let's name it as

**[14:16]** factorial

**[14:18]** as the first we are going to write our

**[14:21]** anchor

**[14:22]** query select one as n Comm

**[14:29]** one as

**[14:31]** factorial okay then Union

**[14:35]** all then we are going to write our

**[14:38]** recursive

**[14:40]** quy

**[14:42]** select n + one comma

**[14:48]** factorial so we are going to multiply it

**[14:52]** with n + one okay there might be an

**[14:57]** issue because we are naming it as one of

**[14:59]** as factorial as well e as factorial as

**[15:01]** well so let's change it to factorial

**[15:04]** uncore C so it will be better

**[15:09]** understandable we want the city

**[15:11]** factorial

**[15:14]** city where the condition is n less than

**[15:18]** 5 because we want the factorial of a

**[15:20]** number

**[15:22]** five

**[15:25]** okay now select

**[15:29]** n

**[15:31]** comma

**[15:35]** factorial

**[15:37]** from factorial underscore

**[15:42]** City now let's run this

**[15:48]** query now we got the factorial of five

**[15:51]** is

**[15:53]** 120 okay so how factorial is calculated

**[15:56]** suppose the factorial of five will be 5

**[15:59]** into 4 into 3 into 2 into

**[16:01]** 1 right so 5 into 4 into 3 into 2 into 1

**[16:06]** will be 120 or otherwise 1 into 2 into 3

**[16:09]** into 4 to 5 so here we are getting see

**[16:14]** factorial of 1 is 1 factorial of 2 is 2

**[16:17]** factorial of 3 is 6 because 3 into 2

**[16:20]** into 1 it's 6 factorial of 4 is 24 4

**[16:23]** into 3 into 2 into 1 then factorial of 5

**[16:27]** is 120

**[16:31]** okay now let's understand this query so

**[16:35]** this anchor query it provides the

**[16:37]** initial value so the base for the

**[16:39]** recursion which starts with one for n

**[16:44]** then one for factorial as well okay now

**[16:47]** in the recursive query part it

**[16:49]** references the factorial City to

**[16:52]** calculate the factorial for the next

**[16:54]** value of n

**[16:56]** iteratively now here we are increasing

**[16:59]** the value of n by + one also we are

**[17:02]** multiplying the

**[17:05]** number factorial number with n +1 value

**[17:08]** to compute the factorial of the next n

**[17:12]** now this where close it stops whenever

**[17:16]** the value of n reaches five now this

**[17:19]** anchor query select one of N and one is

**[17:23]** factorial this is the best case it

**[17:25]** initializes the factorial computation

**[17:28]** for n equal to 1 the first number in the

**[17:30]** sequence and factorial equal to 1 for

**[17:33]** the factorial of 1 is 1 as we know the

**[17:37]** factorial of one is 1 after this in the

**[17:39]** recursive query what happens is we are

**[17:42]** writing select n + 1 n factorial into n

**[17:46]** + 1 from the factorial City so n + 1 it

**[17:50]** increments n by 1 to compute the

**[17:52]** factorial for the next

**[17:54]** number and factorial into n + 1 it

**[17:58]** multipli the current factorial value by

**[18:00]** n +1 to compute the factorial for the

**[18:03]** next number and the recursion stops when

**[18:07]** n equal to 5 because of the we Clause

**[18:10]** where we have written n less than 5 so

**[18:14]** this iteratively calculates the

**[18:16]** factorial for each n until n is equal to

**[18:20]** 5 now Union all it combines the results

**[18:24]** of the anchor query and recursive query

**[18:26]** and it returns all rows along ing each

**[18:29]** step of the recursion to contribute to

**[18:32]** the result

**[18:33]** set now in this final query we are

**[18:36]** retrieving all rows generated by the

**[18:39]** recursive City and the final output

**[18:42]** shows the factorial for each value of n

**[18:45]** from 1 to

**[18:48]** 5 okay this is how it's working thank

**[18:51]** you this is all for today thank you for

**[18:54]** watching we are going to look into few

**[18:56]** more questions which we can solve using

**[18:58]** cive City in the next video thank you

**[19:01]** we'll see you in the next video