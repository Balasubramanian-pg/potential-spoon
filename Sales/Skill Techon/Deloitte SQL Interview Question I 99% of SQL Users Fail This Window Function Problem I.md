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

**[4:46]** our out