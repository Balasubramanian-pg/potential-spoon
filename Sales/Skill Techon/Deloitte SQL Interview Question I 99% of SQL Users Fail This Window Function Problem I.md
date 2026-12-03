# Deloitte SQL Interview Question I 99% of SQL Users Fail This Window Function Problem I

Video ID: DGrXuMa3m5o
Source: https://www.youtube.com/watch?v=DGrXuMa3m5o

---

**[0:00]** Hello and welcome to skill techathon.

**[0:02]** This is our SQL interview questions and

**[0:04]** answer series. Today we are going to

**[0:06]** look into one of the SQL question which

**[0:08]** is going to test your Windows function

**[0:11]** knowledge. Now the question is rotate

**[0:13]** students within every three adjacent

**[0:16]** seats in SQL and leave incomplete groups

**[0:19]** unchanged. So we have been given an

**[0:21]** input table where we have seat ID 1 2 3

**[0:24]** till 8. Then student A B C D till H and

**[0:30]** now we have been given an output table

**[0:32]** where we have seat id in the similar

**[0:34]** manner 1 to 8 but the students are

**[0:38]** changed. So in input table at seat one

**[0:41]** the student was A but in the output

**[0:44]** table at seat ID one the student is C.

**[0:48]** Similarly for two the student is B in

**[0:51]** the output for two the student is A and

**[0:54]** for seat ID three in input the student

**[0:56]** is C but in the output it is B. So we

**[1:00]** have been given the rules how the seat

**[1:02]** ids are changing for the students. So

**[1:04]** seat ids are ordered based on seat ID

**[1:07]** and the second rule is students should

**[1:10]** be rotated within each group of three

**[1:12]** adjacent seats. So seat one will go to

**[1:15]** the second student. Seat two will go to

**[1:18]** the third student and seat three will go

**[1:20]** to the first student. So the same

**[1:23]** pattern repeats for seats 4 5 6 7 8 9

**[1:27]** and so on. Now if the last group has

**[1:29]** fewer than three seats students in the

**[1:32]** group remains in their original seats

**[1:34]** like what happened with seat ID 7 and 8.

**[1:37]** So we have 7 8 9 is not there. So in

**[1:40]** this series of three seats we have GH

**[1:43]** only. So these two students won't be

**[1:46]** changing their seat. Same is reflected

**[1:48]** in the output as well. The fifth rule is

**[1:51]** seat numbers must remain fixed. Only the

**[1:54]** students are moving. So seat ids are

**[1:57]** same only the students are moving. Now

**[2:00]** this we can check through this table. So

**[2:03]** we have seat ID 1 2 3. So in a group we

**[2:07]** have three students 1 2 3. student ABC.

**[2:11]** Now in the output, the student C will

**[2:13]** move from seat ID 3 to 1.

**[2:17]** B will move from seat ID 2 to 3 and A

**[2:21]** will move from seat ID 1 to 2 which is

**[2:24]** reflected in the output. Same for 4 5 6

**[2:28]** but for seat ID 7 8 9 is absent. So the

**[2:32]** students will remain in their original

**[2:34]** seat ID only. So gh now let's go to SQL

**[2:39]** and check how we can do it practically

**[2:42]** okay so I have already written the query

**[2:44]** to create the table classroom seating

**[2:47]** where we have seat ID and student and I

**[2:50]** have also written the query insert the

**[2:52]** values in seat ID and students so we

**[2:54]** have seat ID till 1 till 8 and students

**[2:57]** from A to H. So this query I'll be

**[3:00]** putting it in the description as well so

**[3:02]** that you can create the table and insert

**[3:05]** the simple data and try it on your own

**[3:07]** as well. So now let's check our table.

**[3:10]** Select start from

**[3:13]** this is our table name.

**[3:16]** Now let's run this query.

**[3:19]** So this is our table seat ID 1 till 8

**[3:23]** and student A to H. Now let's check how

**[3:27]** we can solve this question. Now even

**[3:30]** though the logic sounds very simple but

**[3:33]** it's very easy to get wrong in SQL

**[3:35]** because window functions can

**[3:37]** accidentally cross group boundaries.

**[3:40]** That's why we need clear ordering

**[3:42]** correct grouping and safe rotation

**[3:45]** logic. So before writing the query let

**[3:48]** me reiterate what we want to do is we

**[3:50]** want to rotate students inside group of

**[3:53]** three seats. Seat one should take the

**[3:56]** student from seat three, seat two from

**[3:59]** seat one and seat three from seat two.

**[4:02]** And if the last group has fewer than

**[4:04]** three seats, we'll leave it unchanged.

**[4:06]** The first thing we are going to do is we

**[4:08]** are going to assign a row number ordered

**[4:12]** by seat ID. So SQL tables right

**[4:15]** generally they don't have a natural

**[4:17]** order. So what I want to do is I need

**[4:20]** this row number to control grouping and

**[4:23]** rotation. So let's write the query.

**[4:25]** Select theta ID student. Now let's use

**[4:29]** the row number function. Row row number

**[4:33]** over order by theta ID. And let's give

**[4:37]** this as alias as RN. So Rn is row number

**[4:43]** classroom seating table. Now let's check

**[4:46]** our output.

**[4:47]** Now if we see we have row number 1 till

**[4:50]** 8 for every seat ID. So for seat id one

**[4:54]** row number is 1 2 row number is 2 3 is

**[4:57]** three like that 8 is 8. Now what we are

**[5:01]** going to do is we are going to put this

**[5:04]** query under a city. So wait let give the

**[5:08]** city name as numbered numbered as

**[5:13]** brackets. Now let's close this bracket

**[5:16]** here. Now from here on what we are going

**[5:19]** to do is whatever logic we are going to

**[5:22]** apply for grouping it will be based on

**[5:24]** this row number RN not the seat ID.

**[5:28]** Okay. Now why we are using this row

**[5:31]** number is this row number guarantees a

**[5:34]** stable sequence and avoid bugs when seat

**[5:37]** ids are missing or unordered and it also

**[5:41]** makes the grouping logic predictable.

**[5:43]** Now let's put a comma here. Now we are

**[5:46]** going to create another city named as

**[5:50]** group. So let's give this as alias as

**[5:52]** GRP. Grp as brackets. Now select ID

**[5:59]** student

**[6:00]** RN which is our row number. Now I'll

**[6:04]** divide the rows into group of three

**[6:06]** using integer division. So rows 1 to

**[6:09]** three will go into group number zero.

**[6:12]** Rows four to six into group one. and so

**[6:15]** on. For that we are going to write RF -1

**[6:20]** / 3 as PRP ID comma. So now why we are

**[6:26]** using this integer division is so it is

**[6:29]** very simple and fast and it will

**[6:31]** automatically create the fixed size

**[6:34]** groups and no joints or subqueries are

**[6:37]** needed. Now we are going to use the row

**[6:40]** number function again. Row number over

**[6:44]** brackets. Now we are going to partition

**[6:48]** partition by and this partition by we

**[6:52]** are going to do based on our integer

**[6:54]** division. So it will be rn - 1 / 2 and

**[7:01]** order by which is our row number. And

**[7:05]** let's give this as a alias as pause. So

**[7:08]** pause will be the position of the group

**[7:11]** comma. So why we are calculating this

**[7:14]** position inside each group is what we

**[7:16]** are doing here is we are calculating

**[7:19]** inside each group the position of each

**[7:22]** row. This will tell us if a seat is the

**[7:25]** first, second or third seat in the

**[7:27]** group. And why we are using another row

**[7:30]** number function is we are using it to

**[7:33]** make the rotation based on the position.

**[7:36]** So we need to explicitly know who is

**[7:38]** first, second and third to rotate the

**[7:41]** student. Now we are going to use the

**[7:44]** count function to count rows per group

**[7:48]** to detect incomplete groups. So count of

**[7:52]** star over partition by same rn minus 1

**[7:59]** divided by 3 and we are going to give it

**[8:03]** an alias as group size group

**[8:07]** size from so now we are not going to use

**[8:12]** the classroom seating table so we are

**[8:14]** going to pull the data from the numbered

**[8:17]** city so we are going to put from

**[8:20]** numbered. So we are taking the output of

**[8:24]** this numbered city

**[8:26]** and then applying all these calculations

**[8:30]** on this numbered output. So this was the

**[8:33]** output of the numbered city seat ID

**[8:35]** student and RN row number on this output

**[8:39]** we are applying this logic. Now let's

**[8:42]** check select

**[8:45]** spar from GRP. GRP is our second city.

**[8:50]** Now let's run this query.

**[8:53]** Now we can see the output.

**[8:56]** See seat ID student row number group ID.

**[9:01]** So seat ID 1 2 3 is in group zero. Seat

**[9:06]** ID 4 5 6 is in group 1. 7 8 is in group

**[9:11]** two. position seat ID 1 2 3 that is A B

**[9:16]** C are in position 1 2 3 then 4 5 6 which

**[9:21]** is D E F is also in position 1 2 3

**[9:24]** inside the group ID 1. Now inside group

**[9:28]** ID 2 which is 7 8 and GH student the

**[9:32]** position is 1 2. Now the group size so

**[9:36]** group size is how many students are in

**[9:39]** each group. So in group zero there are

**[9:42]** three students. In group one there are

**[9:45]** three students. In group two there are

**[9:47]** two students. So based on this logic we

**[9:50]** are going to rotate the students. Now we

**[9:53]** are going to build the final output. So

**[9:56]** if a rotated student exist I'll use that

**[9:59]** otherwise I'll keep the original

**[10:02]** student. So for that

**[10:05]** we need seat ID in the output.

**[10:10]** Then we need student. So for the student

**[10:14]** we are going to use the cos function.

**[10:18]** Now why we are using this coles

**[10:20]** function? Because cos function handles

**[10:23]** null values cleanly and it also keeps

**[10:26]** the incomplete groups unchanged. So

**[10:29]** first let's name this from grp as g1.

**[10:33]** Okay.

**[10:35]** T1

**[10:37]** dot student

**[10:40]** let me put G1 here as well. V1 seat id

**[10:45]** now before I complete the cos right

**[10:48]** statement completed so it's not complete

**[10:51]** we are also going to use the self join

**[10:53]** function to rotate students safely so

**[10:56]** let's write left join the file table grp

**[11:00]** let's name it as g2 so now we are going

**[11:04]** to join the table itself so each seat

**[11:08]** can pull a student from another position

**[11:11]** in the same group and what we are going

**[11:14]** to do is we are also going to restrict

**[11:16]** rotation to groups that have exactly

**[11:19]** three rows. So the condition will be on

**[11:22]** T1 dot GRP id

**[11:27]** equal to T2 dot GRP

**[11:31]** ID

**[11:33]** and the condition is G1 dot

**[11:37]** GRP dot size which is group size equal

**[11:41]** to three. So wherever the group size is

**[11:44]** three on that group only we are changing

**[11:47]** the students that is we are rotating the

**[11:50]** students. So now call as G1 dot student

**[11:54]** comm

**[11:57]** and we are going to name it as student.

**[12:01]** Okay. And one more condition G1 dot was

**[12:06]** equal to 1 and G2 dot was equal to 3 or

**[12:12]** G1 dot was

**[12:15]** = 2 and P2 dot was = 1 or P1 dot pause =

**[12:29]** P2 dot was equal to two. Now this whole

**[12:35]** logic right three conditions right this

**[12:37]** will all be under this end statement. So

**[12:41]** let's put the brackets. Now here this is

**[12:44]** the actual rotation logic. So here the

**[12:47]** first seat takes from the third second

**[12:51]** seat from the first and the third seat

**[12:54]** takes the values from the second. And

**[12:56]** writing it this way makes the logic very

**[12:59]** clear and easy to debug. And why we are

**[13:02]** giving this explicit condition is it's

**[13:04]** easy to read less error pro and it's

**[13:08]** very interview friendly logic. Now we

**[13:11]** are going to order by id. Now let's run

**[13:15]** this whole query once. Now let's check

**[13:18]** our out. Okay, we did something wrong.

**[13:21]** Let's check.

**[13:24]** Okay. So what we did wrong is let's look

**[13:27]** into the query.

**[13:29]** Okay. So here in college okay it will be

**[13:32]** G2. It will be G1. So call is G2.

**[13:35]** Student comm G1 student as a student. So

**[13:40]** let's run this query again.

**[13:43]** I think it will work.

**[13:46]** So let's

**[13:48]** run this query. Now let's check our

**[13:50]** output.

**[13:52]** So seat ID 1 is student C, seat ID 2 is

**[13:55]** student A, seat ID three student B. So

**[13:59]** four is F, five is D, six is E, 7 G, 8

**[14:03]** H. So we have rotated the students in

**[14:06]** each group. So in the last group 7 8 one

**[14:10]** was missing, the ninth one is missing.

**[14:12]** So it's remain unchanged.

**[14:15]** So this is how we can solve this query.

**[14:18]** So this approach avoids tricky lag and

**[14:21]** lead bugs. So we can also use lag and

**[14:24]** lead function here. But it's tricky

**[14:27]** using lead and lag functions. So using

**[14:30]** row number only we can solve it easily.

**[14:33]** So by using row numbers grouping and a

**[14:36]** self join the logic stays clear and

**[14:40]** safe. So this is the kind of solution

**[14:42]** that works reliably in interviews and

**[14:45]** real projects. Now let's quickly recap

**[14:48]** what we did. First we created a clear

**[14:52]** row order using row number because SQL

**[14:55]** tables don't have a natural order. So

**[14:58]** the row number we created is Rn.

**[15:01]** Then we grouped rows into blocks of

**[15:03]** three and identified each seats position

**[15:06]** inside its group. So we created a group

**[15:09]** ID then identified the position then

**[15:12]** created a group size column as well.

**[15:14]** Then we rotated the students only when

**[15:17]** the group had exactly three seats and we

**[15:20]** left incomplete groups unchanged. So

**[15:23]** instead of relying on tricky leg and

**[15:26]** lead offsets, we used a simple self

**[15:28]** choice to make the rotation logic

**[15:31]** explicit and safe. So the key takeaway

**[15:34]** from this is when window functions

**[15:37]** starts getting confusing, switch to

**[15:40]** clear row matrix. It's very simple and

**[15:42]** readable logic always. We should always

**[15:45]** remember that simple and readable logic

**[15:47]** always wins especially in interviews. I

**[15:51]** hope you got an idea how to solve this

**[15:53]** query. If you have any questions, you

**[15:55]** can put it in in the comment section and

**[15:58]** we'll reply on that. And if you have any

**[16:00]** interview questions which you need us to

**[16:02]** solve, you can also put that in the

**[16:04]** comment section. We'll look into it.

**[16:06]** Thank you for watching. We'll see you in

**[16:08]** the next video. Happy learning.