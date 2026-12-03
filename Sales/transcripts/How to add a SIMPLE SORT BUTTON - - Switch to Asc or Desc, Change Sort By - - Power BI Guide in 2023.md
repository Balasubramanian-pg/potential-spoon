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

**[3:32]** for this one we're going to say

**[3:35]** ascending and then for this one we're

**[3:38]** going to say the sending and uh now

**[3:41]** we're going to load

**[3:44]** it once it's finished loading we're just

**[3:47]** going to Simply bring in the label into

**[3:50]** our report here change it into a

**[3:53]** slicer and uh we're going to just

**[3:55]** convert this into a

**[3:58]** tile

**[4:01]** just make it a little bit smaller remove

**[4:04]** the

**[4:05]** header and that's your first step done

**[4:07]** so now you have a slicer selection panel

**[4:11]** that lets you select from ascending or

**[4:12]** descending it's not really linked to

**[4:14]** anything yet but we're going to go

**[4:15]** through it now the next thing is that

**[4:17]** we'll need to use the rank function in

**[4:19]** order to rank the categories based on

**[4:22]** what is selected here in the slicer if

**[4:24]** it should be ranked ascending or

**[4:26]** descending so we're going to start by

**[4:28]** creating a simple measure for that and

**[4:30]** then we're going to expand on it a

**[4:31]** little bit more later for the more

**[4:33]** advanced features so I'm going to create

**[4:35]** a new measure

**[4:37]** here I'm going to name this one

**[4:41]** rank and from here we're going to just

**[4:44]** use I'm we're going to start by writing

**[4:47]** the rank X function which is the one

**[4:49]** that will control how your table is

**[4:51]** ranked so I'm going to start with rank X

**[4:54]** here and we're going to say rank x uh

**[4:57]** use the table categories and the

**[4:59]** expression that we want to use is the

**[5:00]** sales so we're going to focus on just

**[5:02]** one measure for now to sort and the

**[5:05]** value will leave it empty and then for

**[5:08]** the order we're going to use

**[5:10]** ascending so if I just hit enter

**[5:14]** here and put this into my table

**[5:19]** here oh I missed out something here

**[5:22]** which is just the wrapping it why all

**[5:26]** selected here we go so as you can see

**[5:29]** now if I sort this in certain order like

**[5:32]** an ascending order you'll see that the

**[5:35]** rank or how this measure ranks the

**[5:37]** category is similar to how the sales is

**[5:40]** ranked in ascending order so if I click

**[5:43]** the sales column here you will see that

**[5:45]** the ranking is the same way so we're

**[5:47]** basically doing the same thing except

**[5:50]** that we are using a separate column for

**[5:53]** it and the reason why we're doing that

**[5:55]** is because we want to make sure that the

**[5:58]** table is always sorting based on the

**[6:00]** rank here in this column so that way as

**[6:03]** you can see at the moment it's ranking

**[6:05]** ascending now if I wanted that to be

**[6:07]** ranked by sales descending all I have to

**[6:10]** do is change the Dax or use different

**[6:14]** parameter and as you can see it's

**[6:16]** still come on as you can see now it's

**[6:20]** still ranked 1 to8 however the order has

**[6:23]** shifted it's now starting from the

**[6:26]** highest sales to the lowest and this is

**[6:28]** the kind of function it that we're going

**[6:30]** to take advantage of so what we're going

**[6:31]** to do is we're going to just copy that

**[6:34]** measure that we've just written we're

**[6:35]** going to write an if statement and we're

**[6:38]** going to say if the selected

**[6:43]** value in the

**[6:45]** sort is equals to

**[6:50]** ascending so this is now where we tying

**[6:53]** the this slicer that we have created

**[6:55]** here so it's if whatever is selected is

**[6:57]** ascending then we're using the ascending

**[6:59]** ordering for the sales otherwise we'll

**[7:01]** use the descending so pretty simple so

**[7:03]** now as you can see it's now descending

**[7:05]** if I click that slicer there we go it's

**[7:07]** sorting by sales ascending order so now

**[7:10]** that you are able to sort the last thing

**[7:13]** that I typically do is just to hide the

**[7:15]** ranking column because we want the or

**[7:17]** rather like what is what the values are

**[7:20]** in this column is not too important to

**[7:22]** the users the important thing is that

**[7:23]** they're seeing the tables in the right

**[7:24]** order that they want so from here I'm

**[7:27]** just going to Simply do some you know

**[7:29]** quick formatting so I'm going to go to

**[7:31]** the rank here apply it on all of these

**[7:35]** just make them all white just so that

**[7:38]** they're hidden so as