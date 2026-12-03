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

**[2:36]** file. So text fi