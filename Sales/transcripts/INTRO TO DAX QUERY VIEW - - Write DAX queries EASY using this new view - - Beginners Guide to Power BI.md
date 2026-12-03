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

**[5:34]** like cut copy and paste but on the

**[5:36]** editing side of things we have a few

**[5:38]** things here so we have this one format

**[5:40]** query which as you can see if I click it

**[5:42]** it simply just creates the indentations

**[5:45]** and line braks to make your code a

**[5:47]** little bit easier to read it's

**[5:49]** especially helpful in sort of the coding

**[5:51]** environment especially if you have Dax

**[5:54]** queries that are lines and lines long it

**[5:57]** just makes it a little bit easier for

**[5:58]** other developers to read your code we

**[6:01]** have comment and uncomment here so these

**[6:04]** just whatever line you have selected it

**[6:06]** will just comment or add those uh

**[6:09]** commenting lines here it just gets

**[6:10]** ignored as you know already and the

**[6:13]** uncomment does the reverse you can also

**[6:15]** highlight a few lines like this so

**[6:17]** similar to how you would expect from a

**[6:19]** coding IDE so you highlight multiple

**[6:22]** rows and then hit comment and uncomment

**[6:25]** which will just make that process a

**[6:27]** little bit faster for you and then you

**[6:29]** have your typical ones like find if

**[6:31]** you're trying to look for a specific

**[6:33]** keywords again if you have a huge code

**[6:36]** and you want to find um certain keywords

**[6:38]** or maybe you want to find and replace

**[6:40]** you can also do that so again like how

**[6:43]** you would typically code if you have

**[6:45]** some naming conventions that you want to

**[6:47]** change you can use find and replace to

**[6:49]** kind of easily do that so along with

**[6:52]** that there is also this command pet here

**[6:55]** which has a lot of other commands here

**[6:58]** more advanced commands that you can

**[7:00]** actually use to make your life a little

**[7:02]** bit more convenient if you know how to

**[7:03]** use them so but for now we're not going

**[7:05]** to go through the command pallet so

**[7:07]** let's go back to the comments here that

**[7:09]** the Dax query view has generated for us

**[7:12]** so it's telling us here that it's saying

**[7:13]** that here's a sample of the Dax query

**[7:15]** from your model click run which is what

**[7:17]** we've done and then on the third line

**[7:19]** here it says try other Dax queries by

**[7:21]** right clicking a table column or measure

**[7:24]** in the data Pane and choosing one from

**[7:26]** Quick queries so let's have a go at

**[7:28]** doing that in in one of our tables here

**[7:31]** so let's look at let's say the order

**[7:33]** details and let's from this view right

**[7:35]** click on this data pane so as you can

**[7:37]** see there is a new option for you on

**[7:40]** this rightclick menu we have the quick

**[7:42]** queries and you have a few things here

**[7:43]** so you have show top 100 show column

**[7:46]** statistics and a few things here so

**[7:48]** let's start by clicking the shop show

**[7:51]** top 100 rows here we go so as you can

**[7:54]** see what it's done is first of all it's

**[7:55]** created a second tab here a second query

**[7:58]** so that means that that your first query

**[8:00]** is saved on that first Tab and as I

**[8:03]** mentioned before you can have a lot of

**[8:04]** queries in the same data model you can

**[8:06]** rename them and you can keep them saved

**[8:09]** so that you can work on them later so

**[8:11]** from this code here as you can see it

**[8:13]** generated the right Dax query for us

**[8:17]** that generates the top 100 rows from

**[8:20]** this order details table so you have

**[8:22]** your top 100 all of the columns in that

**[8:25]** table and then it ordered it by order ID

**[8:28]** ascending and then what it's done is it

**[8:30]** also ran the query to show the results

**[8:32]** here so it's giving us already the top

**[8:34]** 100 rows from the order details table so

**[8:38]** while these are generated Dax queries

**[8:40]** that doesn't mean that you can't edit

**[8:42]** them so you can change what is being

**[8:43]** shown or even how it's sorted by just

**[8:46]** modifying and rerunning the query that

**[8:48]** is generated for you so that's probably

**[8:50]** the fastest way that you can start

**[8:52]** getting a Quon yourself with the Dax

**[8:54]** query view so for example let's say we

**[8:56]** don't want the discount to show in this

**[8:59]** result we can just simply delete that

**[9:02]** from the result here and also maybe we

**[9:04]** don't want to order it by ID maybe we

**[9:06]** want to order it by well actually let's

**[9:09]** order it by order ID but we want to sort

**[9:12]** it the sending instead so I will just

**[9:15]** show us the latest orders from our

**[9:17]** database so if we hit run as you can see

**[9:20]** it removed the discounts column from our

**[9:22]** results and it sorted it descending

**[9:25]** order so it giving us the latest or most

**[9:28]** recent order orders from our table so

**[9:31]** looking now at this results pane here at

**[9:33]** the bottom so obviously you can see the

**[9:36]** table that is generated to us you can

**[9:38]** highlight them and you know well

**[9:41]** actually just scroll through them if you

**[9:44]** have multiple or if you have a lot of

**[9:46]** results you can you know go through and

**[9:49]** paginate through those different results

**[9:51]** and you can also copy the result that is

**[9:54]** returned from this Dax Square View and

**[9:56]** copy it somewhere else like an Excel for

**[9:58]** examp example however this is what I

**[10:00]** would typically use for testing purposes

**[10:03]** if I wanted to check the values that are

**[10:05]** being returned but not necessarily part

**[10:07]** of my process let's have a look at some

**[10:09]** of the other options that is available

**[10:11]** for you in the quick queries menu so on

**[10:14]** the same table let's click quick queries

**[10:16]** and then go show column statistics so if

**[10:19]** we click on that what it will do is it

**[10:21]** will just give us all of the columns

**[10:24]** that are available for you in that I

**[10:27]** just focus on the results here so what

**[10:28]** it does is it gives us all of the

**[10:30]** columns within this table and it gives

**[10:32]** us some statistics about these columns

**[10:34]** so how many rows of data there are how

**[10:37]** many distinct values there are so the

**[10:39]** typical things that you would get when

**[10:40]** you're trying to understand the makeup

**[10:43]** of your data now again you can get all

**[10:45]** of these stats from the data view but

**[10:47]** find that having another option which is

**[10:50]** a little bit quicker is is always good

**[10:52]** let's look at the other thing that is

**[10:54]** available for you that is not grade out

**[10:56]** which is Define all measures in this

**[10:57]** model now there is the model means

**[11:00]** everything that you have in your current

**[11:03]** project in your current report file but

**[11:05]** if you have well actually let's just go

**[11:07]** through and click that because the other

**[11:08]** one is in this table which is grayed out

**[11:11]** because we don't have any measures in

**[11:12]** that table and that's because we

**[11:13]** organize all of our measures usually in

**[11:16]** our measures table here now if we right

**[11:19]** click on that you will notice that both

**[11:22]** of these options are available which is

**[11:24]** basically the same thing so let's go and

**[11:26]** Define all the measures in this model so

**[11:29]** here we are so what it's done is it's

**[11:30]** created a Define here which just gives

**[11:32]** us all of the measures that is available

**[11:34]** to us that is in this model as well as

**[11:36]** showing us and running those measures to

**[11:39]** show what the results of those measures

**[11:41]** are so this is actually a very handy

**[11:44]** view especially if you're wanting to

**[11:46]** catalog all of the measures that you're

**[11:47]** using in your data model so now that

**[11:49]** we've gone through the options that you

**[11:51]** have on the tables let's try to

**[11:54]** rightclick one of the measures here

**[11:56]** because they have a few other different

**[11:59]** options available for you so here we

**[12:01]** have some few options here so here we

**[12:03]** have a few new options available to us

**[12:05]** you have the evaluate which if I click

**[12:07]** here it will simply just show or run the

**[12:11]** the query for us the Dex query just to

**[12:13]** show us the results of that if we go and

**[12:16]** right click and Define and evaluate what

**[12:19]** it does is it shows us the the syntax

**[12:23]** that is in that measure so what how it's

**[12:25]** written as well as you know running that

**[12:28]** that that query and you have another

**[12:29]** option here uh which is the Define with

**[12:32]** references and evaluate so this is an

**[12:35]** option that I found extremely useful

**[12:38]** especially if you have measures that are

**[12:40]** referencing other measures which are

**[12:41]** referencing other measures so if you

**[12:43]** have kind of chain measures like that

**[12:45]** where it can be very difficult to track

**[12:48]** you know what the actual logic is

**[12:50]** because it's always depending on on

**[12:52]** others this actually lets you see that

**[12:55]** whole Chain by defining all of the

**[12:57]** references that are being being made in

**[12:59]** those measures so that you can see them

**[13:01]** all in one page so just for an example

**[13:04]** here I've created a measure here which

**[13:07]** is basically Target Delta which if I

**[13:10]** just simply Define and evaluate it

**[13:12]** calculates using the sales it's

**[13:14]** referencing the sales measure as part of

**[13:16]** its calculation but is in the sales

**[13:19]** measure we don't really know unless we

**[13:21]** go into the sales and then if there are

**[13:23]** any other references in the sales then

**[13:25]** we have to go deeper and deeper now with

**[13:27]** this new Option quick queries

**[13:29]** Define with references and evaluate in

**[13:31]** this same view now you can see the

**[13:34]** definition of the target Delta as well

**[13:36]** as any other references to other

**[13:38]** measures so the sales as well is over

**[13:40]** here perfect now let's have a look at

**[13:43]** this pretty cool KN thing that I found

**[13:45]** that you can do from this view so let's

**[13:47]** say we want to update some of our

**[13:50]** measures like let's say we want to

**[13:52]** change this target Delta and change its

**[13:55]** calculation maybe we want it doesn't

**[13:56]** make any sense at the moment but uh

**[13:58]** let's just pretend we want to change

**[13:59]** something in this expression so let's

**[14:01]** say we want to change it into let's say

**[14:04]** 9,000 as you can see as I've written

**[14:06]** that you can see this new Option here

**[14:08]** that pops up update model overwrite

**[14:11]** measure so what it will do is it will

**[14:13]** save the changes that I made to this

**[14:16]** measure save it to the model without me

**[14:18]** having to do that directly into the

**[14:20]** model itself so if I click that update

**[14:23]** model now if we go to the Target Delta

**[14:27]** which is uh let's just go back to this

**[14:29]** view here let's go to the Target Delta

**[14:31]** as you can see there we go the changes

**[14:33]** have been overwritten through the Dax

**[14:36]** query view so it's really handy for that

**[14:40]** another thing that you probably would

**[14:42]** have noticed in this view is the

**[14:43]** intelligence so as I was writing you

**[14:46]** know some values for example you will

**[14:47]** notice that the intelligence work in the

**[14:50]** same way that it works in the formula

**[14:52]** bar which is really really handy it's a

**[14:54]** lot of it's one of the I guess drawbacks

**[14:57]** of using third party tools is that it

**[14:59]** doesn't really support intelligence the

**[15:01]** same way that native Dax editing in

**[15:04]** powerb desktop does but another thing

**[15:07]** that is really cool here is that for

**[15:08]** example we were talking about references

**[15:10]** earlier and when you hover over measures

**[15:12]** like this for example as you can see it

**[15:14]** gives you the definition of those

**[15:16]** measures as well so it means that for

**[15:19]** simple references that don't go too deep

**[15:21]** this gives you a really quick Insight on

**[15:24]** what those measures actually do without

**[15:26]** having to switch your views so that's

**[15:28]** pretty cool and I think that pretty much

**[15:30]** covers the basic things that you can do

**[15:33]** with the new da queare revew now I'm

**[15:35]** sure I have missed something because

**[15:38]** I've just covered kind of the the kind

**[15:40]** of basic elements of what you can do

**[15:42]** with it however if you want to read more

**[15:45]** and are you know pretty interested about

**[15:46]** using this and finding out more about

**[15:48]** the other things that you can do with it

**[15:49]** I'll leave the link to the full blog

**[15:51]** post in the description box below thanks

**[15:53]** for watching as usual give this video a

**[15:55]** like if you found it useful give it a

**[15:57]** dislike if you didn't so not to do

**[15:58]** better for next time ask you questions

**[16:00]** in the comment section box below so I

**[16:02]** can help you and you can help others if

**[16:04]** you like this video we have a patron

**[16:06]** page where you can support the channel

**[16:07]** and get exclusive perks like Early

**[16:09]** Access demo files and credits at the end

**[16:12]** of these videos thanks again for

**[16:13]** watching and see you in the next one

**[16:14]** bye-bye