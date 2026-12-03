# PySpark Interview Question | Count the number of words in each line

Video ID: mh1dyRK8qqM
Source: https://www.youtube.com/watch?v=mh1dyRK8qqM

---

**[0:00]** This is pi spark interview questions and

**[0:02]** answer series. Today we are going to

**[0:04]** look into one of the pi spark interview

**[0:07]** question which was asked in persistent.

**[0:10]** So the question was write a pispark

**[0:13]** program to count the number of words in

**[0:16]** each line of a text file. So we have a

**[0:18]** text file there. We have some text and

**[0:22]** we need to count the words in each line

**[0:24]** of the text. So for this purpose I have

**[0:27]** created a text file. Let's look into the

**[0:29]** text file. Then we'll look into pispark.

**[0:32]** How can we can do it. So this is the

**[0:35]** text file I have created. I have saved

**[0:37]** it as text file one. So now let's go to

**[0:41]** Azure datab bricks and check how we can

**[0:43]** do it. So in that Azure datab bricks you

**[0:46]** don't need to initiate the spark

**[0:48]** session. You can directly do the coding.

**[0:51]** However, if you are using any other

**[0:53]** platform, you need to initiate the spark

**[0:57]** session from pispark.sql

**[1:02]** pi sparksql

**[1:07]** import spark session. Spark session. Now

**[1:12]** let's run this.

**[1:14]** Once you have imported spark session,

**[1:16]** let's create the spark session. Spark

**[1:20]** let's name it as spark equal to let's

**[1:23]** copy this spark session dot builder

**[1:28]** dot app name inside app name you can

**[1:33]** give any app name of your choice let's

**[1:36]** give it as the name world

**[1:41]** of file

**[1:43]** okay

**[1:45]** after that dot get or create. Now let's

**[1:50]** run this.

**[1:51]** Once it is done, you can read the text

**[1:54]** file. So let's read the text file. Let's

**[1:56]** name it as RDD equal to spark dot spark

**[2:03]** context

**[2:06]** dot text file

**[2:09]** as we are reading a text file. Now

**[2:11]** inside bracket you need to provide the

**[2:14]** path of the file. Now for that you need

**[2:17]** to go to catalog. Once you go to catalog

**[2:20]** go to DBFS.

**[2:23]** Inside DBFS you can upload the file.

**[2:25]** Let's upload the file and create a table

**[2:28]** name as well. Text file

**[2:32]** to count. Okay. Now let's upload the

**[2:36]** file. So text file 1.xt.

**[2:40]** Done.

**[2:42]** Okay. So this is the file. text file

**[2:45]** 1.txt. Click on the drop-down. Copy

**[2:48]** path. Copy. Close. Now let's go back to

**[2:52]** the notebook. In the notebook, let's

**[2:54]** paste it here. The file

**[2:57]** path.

**[2:59]** Now let's run this.

**[3:02]** Okay. Now we have read the text file.

**[3:05]** There is one other way

**[3:08]** in which you can read the text file

**[3:10]** which is spark read.format.load.

**[3:13]** load. So let's read the df equal to arc

**[3:19]** dot read

**[3:21]** dot format.

**[3:23]** So inside format you need to type text

**[3:27]** because we are reading a text file text

**[3:32]** dot load. Now inside load you need to

**[3:36]** provide the path of the file.

**[3:39]** Let's copy this. Now paste. Now let's

**[3:43]** run.

**[3:45]** So these are the two ways you can read

**[3:47]** the text file. Now if you want to check

**[3:50]** the contents of the text file, you can

**[3:53]** use TF docolct.

**[3:57]** So collect is a method through which you

**[3:59]** can read a RDD file.

**[4:03]** So this is the file we have imported.

**[4:07]** Now we are going to write a function to

**[4:09]** count the words in a line. Let's define

**[4:13]** our function as count

**[4:18]** words

**[4:21]** return

**[4:23]** length of

**[4:25]** line dotsplit.

**[4:28]** Now what this function does is this

**[4:30]** function will take a line of text. it

**[4:33]** will split it into words using spaces

**[4:36]** and returns the number of words. Let's

**[4:39]** run this. Okay, we need to pass the

**[4:42]** value as well, right? So, we'll write

**[4:43]** line. Now, let's run this.

**[4:47]** So, this function will take line as an

**[4:49]** input. It will split it, then count the

**[4:52]** number of words in the line. Next, we

**[4:54]** are going to write

**[4:57]** the code so that we can apply the

**[5:00]** function to each line. Let's name it as

**[5:03]** word

**[5:05]** comments equal to. So we need to give

**[5:08]** the name of the file. So we have saved

**[5:10]** the file in df as well as rd. So right.

**[5:14]** So any one we can use. Let's use df or

**[5:18]** let's use dd dot.

**[5:21]** So we are going to use the map function.

**[5:24]** So map.

**[5:25]** Now we are going to write a lambda

**[5:27]** function as well. lambda

**[5:30]** and lambda line

**[5:33]** we are going to pass it line comma

**[5:38]** underscore word words

**[5:41]** count words

**[5:44]** inside this line will be passed.

**[5:47]** Now let's run this. Now what this

**[5:51]** function does is the map transformation

**[5:54]** will apply the count of words function

**[5:56]** to each line and creates a new RDD with

**[6:00]** tpples containing original line and the

**[6:03]** word count. So this is what this

**[6:06]** function will do. Now we are going to

**[6:08]** collect the results which we are getting

**[6:10]** through the functions. So for that

**[6:13]** result

**[6:16]** for counts let copy this dot collect.

**[6:23]** So collect is the function through which

**[6:26]** we can get the results in RDD as we are

**[6:29]** dealing with a RDD data type. So let's

**[6:32]** run this. Now we are going to write a

**[6:34]** for loop to get the results and prints

**[6:39]** each line along with its word counts or

**[6:42]** line comma

**[6:50]** in results.

**[7:01]** line

**[7:06]** contents

**[7:08]** count.

**[7:15]** So now let's run this.

**[7:18]** So now if we check see so in the first

**[7:21]** line there are 12 words. In the second

**[7:24]** line there are 13 words. In the third

**[7:27]** line also there are 13 words. In the

**[7:30]** fourth line there are 18 words. In the

**[7:33]** fifth line there are 27 words. Then in

**[7:36]** the sixth line we have 29 words. And in

**[7:39]** the seventh line we have 19 words. After

**[7:42]** seventh eighth there is no words in the

**[7:44]** line. So zero words. So this is how we

**[7:47]** can print the result. I hope you get it.

**[7:50]** So first what we did we created the

**[7:53]** spark session. Then we read the text

**[7:55]** file using spark.spark context.ext file

**[7:59]** and we provided the path of the file. We

**[8:01]** can also do it by spark read.format

**[8:04]** text.load provide the path. Then we

**[8:07]** check the file df.colct.

**[8:10]** Then we count the words. We wrote a

**[8:12]** function to count the words in the

**[8:15]** single line. Then we applied the

**[8:18]** function to every line

**[8:21]** in the file. Then we collected the

**[8:23]** results. Then we wrote a for loop to

**[8:26]** print the result for each line. This is

**[8:30]** how we can do it.

**[8:32]** I hope this is clear. We'll see you in

**[8:35]** the next video. Thank you.