# INTRO TO DAX QUERY VIEW // Write DAX queries EASY using this new view // Beginners Guide to Power BI

Video ID: MA2hekxhscU
Source: https://www.youtube.com/watch?v=MA2hekxhscU

---

**[0:00]** in this video we're going to go through

**[0:01]** the new Dax query view that came out as

**[0:04]** part of the November updates we're going

**[0:06]** to go through some basic things like how

**[0:08]** you can enable it and some of the things

**[0:10]** that you can do with this new view all

**[0:12]** of that and more so without further Ado

**[0:15]** let's get

**[0:18]** started hi my name is fernan and welcome

**[0:21]** to the solutions abroad YouTube channel

**[0:23]** where we cover tips tricks and best

**[0:25]** practices when working with powerbi I

**[0:27]** upload new videos every week so make

**[0:29]** sure hit that subscribe button and the

**[0:31]** bell icon to get notified when a new one

**[0:33]** is out so the Dax query view is a new

**[0:36]** view that is available for you in parbi

**[0:38]** desktop that lets you write edit and

**[0:41]** preview your Dax queries similar to how

**[0:44]** thirdparty tools like tabular editor

**[0:46]** works and this view is particularly

**[0:48]** convenient simply because it means that

**[0:50]** for some basic Dax editing you don't

**[0:53]** really need to go to the third party

**[0:55]** tools you can simply just stay within

**[0:57]** parb desktop to make those Chang changes

**[1:00]** so if you want to start using the new

**[1:02]** Dax query view you need to make sure

**[1:04]** that your parbi desktop is up to dat to

**[1:07]** the November 2023 version or later so

**[1:10]** that you can start using it you will

**[1:13]** find it on the left hand side here as

**[1:15]** the fourth view from one of these panes

**[1:18]** now if you are up to date and you still

**[1:20]** can't see it just need to make sure that

**[1:22]** it's enabled in the settings menu

**[1:24]** because it's still a preview feature as

**[1:26]** of today so to enable that you just need

**[1:29]** to make sure you go to settings and then

**[1:30]** go to the preview features and just make

**[1:33]** sure that this part here Dax Square view

**[1:35]** is enabled restart your parb desktop and

**[1:38]** this view should be now available to you

**[1:40]** so let's go to the actual view itself so

**[1:43]** here is the Dax Square View and how it

**[1:45]** looks like let's go through to some of

**[1:48]** the main components of this view so you

**[1:51]** have in the middle here the query editor

**[1:53]** and this is basically what you will use

**[1:55]** to write or edit your Dax queries so the

**[1:58]** syntax as you will will notice is

**[2:01]** basically the same as the one that you

**[2:02]** will see on the Dax formula bar on the

**[2:05]** right hand side here is the data pan so

**[2:08]** this is where you'll see all of your

**[2:10]** tables your columns and your measures in

**[2:13]** your model the result section here at

**[2:16]** the bottom is essentially the preview of

**[2:18]** the results of your Dax queries when you

**[2:21]** hit the Run button here on the top

**[2:23]** looking at the bottom here where you

**[2:25]** will normally find your pages you have

**[2:28]** now query Pages here in instead so that

**[2:30]** means that uh you can create multiple

**[2:32]** query tabs poking around on your data

**[2:35]** model you can rename them or organize

**[2:38]** them and they will be saved as part of

**[2:40]** your data model so that means that if

**[2:42]** you make some more queries save them

**[2:45]** close your desktop file and open it up

**[2:47]** again they should load up like you left

**[2:50]** it before we're going to go through it

**[2:52]** later with an example so I can show you

**[2:54]** so then we look at the ribbon button at

**[2:56]** the top here which has just some basic

**[2:58]** formatting options available for you

**[3:01]** when you're writing your Dax queries so

**[3:03]** what we've covered so far seems to be

**[3:05]** very familiar setup especially if you've

**[3:07]** used tools like management Studio before

**[3:11]** however if you haven't used any of those

**[3:12]** tools before don't worry we're going to

**[3:14]** go through it together because it's

**[3:17]** actually not that difficult it's very

**[3:18]** intuitive and easy to use so first of

**[3:21]** all just uh to give you some context we

**[3:23]** are using the subsets of our typical

**[3:26]** Northwind data set which is a company

**[3:28]** that sells growth Goods internationally

**[3:31]** we have some tables and some columns and

**[3:33]** some measures that we are going to use

**[3:36]** as part of the demo today it's not too

**[3:38]** important to know how they're written

**[3:40]** but just to know that that is the

**[3:43]** context of our data model so as you'll

**[3:45]** notice here in our Dax query view when

**[3:48]** we first opened it it actually created

**[3:50]** an example code here which is

**[3:53]** essentially starting with some comments

**[3:56]** as well as something to evaluate so this

**[3:58]** one is pretty simple actually so I think

**[4:01]** it just took one of my tables uh by

**[4:04]** random but what it's done is it's

**[4:05]** generated a Dax query that gets the top

**[4:09]** 100 rows from the products table so it's

**[4:13]** prefixed by the evaluate which is what

**[4:15]** you'll need to run your queries from

**[4:17]** this View and uh let's see what it does

**[4:20]** when we hit run so when I hit the Run

**[4:23]** button here you'll see that the results

**[4:25]** pain at the bottom started to show some

**[4:27]** results so what it's done is exactly

**[4:29]** that so it's given us the top 100

**[4:31]** entries from that products table so it

**[4:34]** gives you all of the columns and all of

**[4:37]** the values in those columns for those

**[4:39]** top 100 rows so pretty handy if you want

**[4:42]** to Snoop around and see you know what is

**[4:44]** in that table now as you all know

**[4:47]** because this code is basically the Dax

**[4:50]** code similar to what you're used to it

**[4:52]** means that to get the same results even

**[4:54]** before the Dax review you can do this

**[4:56]** already using calculated tables so if we

**[4:58]** just copy this for example let's go to

**[5:01]** our table view let create a new table we

**[5:05]** going to create this one and call it

**[5:06]** test I just copied the codes that was in

**[5:09]** the Dax query View and as you can see it

**[5:11]** gives us the same result the benefit of

**[5:13]** having the Dax query view is that it's a

**[5:16]** lot faster to set up without having to

**[5:18]** create these temporary tables and it's a

**[5:20]** more dedicated view to writing Dax code

**[5:24]** so now let's go back to the Dax query

**[5:26]** view here and let's have a look at what

**[5:29]** is available to us at the at the ribbon

**[5:31]** on the top here so we have a few things

**[5:34]** li