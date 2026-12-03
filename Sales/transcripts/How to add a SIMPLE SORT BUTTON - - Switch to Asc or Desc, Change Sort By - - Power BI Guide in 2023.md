# How to add a SIMPLE SORT BUTTON // Switch to Asc or Desc, Change Sort By // Power BI Guide in 2023

Video ID: aFSNZFdWk5A
Source: https://www.youtube.com/watch?v=aFSNZFdWk5A

---

**[0:00]** in this video I'm going to show you how

**[0:01]** you can create a simple slicer that lets

**[0:04]** you sort your tables ascending or

**[0:06]** descending I'm going to show you how you

**[0:08]** can set up that button to sort as well

**[0:10]** as give you the ability to change how or

**[0:13]** which columns you're sorting it by all

**[0:15]** of that and more so without further Ado

**[0:17]** let's get

**[0:21]** started hi my name is fernan and welcome

**[0:24]** to the solutions abroad YouTube channel

**[0:26]** where we cover tips tricks and best

**[0:29]** practices when working with powerbi

**[0:31]** upload new videos every week so make

**[0:33]** sure you hit that subscribe button and

**[0:34]** the bell icon to get notified when a new

**[0:36]** one is out so sorting your tables based

**[0:39]** on certain columns is actually one of

**[0:41]** the kind of more basic features that is

**[0:44]** already available for you by default if

**[0:46]** we look at this report that I built for

**[0:49]** this demo for today I've just created a

**[0:51]** table here with a few different measures

**[0:53]** as its columns now let's say you wanted

**[0:56]** to see which categories had the highest

**[0:58]** sales well all you'll need need to do is

**[1:00]** to click on the column header and as you

**[1:03]** can see it will sort by descending or

**[1:06]** ascending you can choose other columns

**[1:09]** to sort by as well so you might want to

**[1:10]** sort by unit price or maybe you want to

**[1:12]** use a combination of of you know

**[1:15]** multiple column so you hold control or

**[1:18]** hold shift and that will let you sort

**[1:21]** accordingly however this kind of

**[1:23]** functionality isn't really that obvious

**[1:25]** especially if you're not really familiar

**[1:28]** with working with harb a cords So today

**[1:30]** we're going to go through how you can

**[1:32]** transfer or make this sorting a little

**[1:35]** bit more obvious by moving it into

**[1:38]** buttons so before we start I just want

**[1:39]** to show you quickly how the end product

**[1:42]** looks like which is something like this

**[1:44]** so as you can see you are able to sort

**[1:47]** by descending or ascending as you can

**[1:49]** see here and it also gives you which

**[1:52]** we're going to go through a little bit

**[1:54]** later how you can change which column

**[1:56]** you want to sort it by so at the moment

**[1:58]** it's sorting descending based on on the

**[2:00]** average unit price here but you can

**[2:01]** choose other dimensions here like sales

**[2:04]** or maybe the quantity which is the

**[2:06]** orders so let's go back to this mty

**[2:09]** report here and as you can see like we

**[2:12]** have just set up some simple measures

**[2:14]** from our data model which is the

**[2:17]** Northwind data set the back end is not

**[2:20]** too important but the important thing to

**[2:22]** understand is that in this table there

**[2:24]** is the column name category name and

**[2:26]** everything else are in measures so the

**[2:29]** meas measures we store in the

**[2:31]** calculations measure folder here and

**[2:33]** that's what we use for you know

**[2:35]** calculating all of these different

**[2:36]** values the first thing that we'll need

**[2:38]** to do is we'll need to create table that

**[2:40]** has the ascending or descending logo so

**[2:43]** that our users can make the selection

**[2:45]** from that table so let's start by

**[2:47]** creating that table what I'm going to do

**[2:49]** is I'm going to just enter click and

**[2:51]** enter a new data here I'm just going to

**[2:54]** name this one a

**[2:57]** sort and uh I'm going to create a column

**[3:01]** called label and then in this one we're

**[3:04]** going to add the icons so the icons you

**[3:06]** can use the emoji board if you hit

**[3:08]** Windows dots it will bring up this

**[3:11]** little popup so you can just choose the

**[3:13]** ones that you want to use from here so

**[3:15]** to make this ascending and descending

**[3:18]** button look like those kind of buttons

**[3:19]** we're going to use the the kind of

**[3:21]** symbols here now if you want and we're

**[3:24]** going to going to create another column

**[3:27]** here just to reference the the labels

**[3:29]** instead referring to the actual icon so

**[3:32]** for this