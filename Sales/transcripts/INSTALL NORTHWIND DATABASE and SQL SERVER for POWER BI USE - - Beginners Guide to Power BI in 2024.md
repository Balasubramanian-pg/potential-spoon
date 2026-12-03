# INSTALL NORTHWIND DATABASE and SQL SERVER for POWER BI USE // Beginners Guide to Power BI in 2024

Video ID: X3MEEPu1HF8
Source: https://www.youtube.com/watch?v=X3MEEPu1HF8

---

**[0:00]** in this video I'm going to show you how

**[0:01]** you can install and configure the

**[0:03]** Northwind database so that you can use

**[0:05]** it for your powerb reports we're going

**[0:08]** to go through it from scratch from the

**[0:10]** very beginning so installing the SQL

**[0:12]** server and then eventually creating the

**[0:15]** database for the Northwind database and

**[0:18]** how you connect to it from your locally

**[0:20]** hosted server all of that and more so

**[0:22]** without further Ado let's get

**[0:26]** started hi my name is fernan and welcome

**[0:29]** to the Solutions abroad YouTube channel

**[0:31]** we recover tips tricks and best

**[0:33]** practices when working with RBI upload

**[0:36]** new videos every week so make sure you

**[0:37]** hit that subscribe button and the bell

**[0:39]** icon to get notified when a new one is

**[0:41]** out so if you've been around with the

**[0:42]** channel long enough you must have seen

**[0:45]** me using the N database for a lot of my

**[0:48]** demos and the sample data set is

**[0:50]** essentially something that the Microsoft

**[0:52]** team has provided and it's very useful

**[0:54]** because of its structure which sort of

**[0:56]** mimics a kind of live database which you

**[0:59]** can then use to test out your measures

**[1:01]** or tricks or just maybe just make simple

**[1:04]** reports from it so since I am recording

**[1:07]** from my new laptop from my machine and

**[1:10]** it doesn't have any SQL server or the

**[1:12]** Northwind database installed I figured

**[1:14]** I'd go through the process of what you

**[1:17]** would take step by step from the very

**[1:19]** beginning to getting this installed into

**[1:21]** your laptop so that you can start

**[1:23]** working with the Northwind database in

**[1:26]** your reports the first thing that you

**[1:27]** need to do is you need to make sure that

**[1:29]** you you download and install the SQL

**[1:32]** Server Developer Edition so this is

**[1:34]** basically an Express installation that

**[1:36]** installs the majority of the packages

**[1:38]** that you will need and I've already

**[1:40]** opened the website where you will be

**[1:43]** able to download and install it I'll

**[1:45]** leave a link to all of these website

**[1:48]** pages in the description box below for

**[1:50]** you so what you'll need to do is from

**[1:52]** this website you'll just need to go down

**[1:54]** here and install the developer version

**[1:57]** or download the developer version of

**[1:58]** this we're going to go and install it

**[2:00]** well let's download the installer in our

**[2:02]** desktop for now and let's go ahead and

**[2:05]** install that so it's just giving me an

**[2:07]** option here and we're just going to go

**[2:09]** with the basic one we'll hit accept here

**[2:12]** and I'm just going to change where that

**[2:13]** is being stored I mean you just you can

**[2:15]** just keep it to your C drive as you

**[2:17]** normally would but I prefer to keep it

**[2:19]** in a different area here just going to

**[2:22]** create a folder

**[2:26]** Here

**[2:28]** YouTube and I'm going to hit

**[2:31]** install so we'll just give it a few

**[2:33]** minutes until it's

**[2:39]** done fantastic so now the installation

**[2:42]** is complete so you notice that it

**[2:44]** downloaded and installed the majority of

**[2:46]** the packages that we'll need and it's

**[2:47]** even created a local host server for us

**[2:51]** to start working with now in order to

**[2:54]** start working with uh servers in

**[2:56]** databases you need to be using the SQL

**[2:58]** Server management Studio Studio which is

**[3:00]** the one that I typically use and it

**[3:02]** doesn't come as part of this

**[3:04]** installation so you'll need to install

**[3:05]** that separately in order to kind of

**[3:07]** manage that so you'll need to follow

**[3:10]** this link install SS SMS which will take

**[3:13]** you to this screen which is right here

**[3:15]** I'll also leave a link uh below the link

**[3:19]** for this specific page it will just take

**[3:21]** you to this uh Microsoft page here which

**[3:24]** will allow you to get this link to

**[3:27]** download the SMS so let's download it

**[3:30]** and let's try to install it so let's

**[3:32]** just give it a few minutes to download

**[3:35]** okay so now that that's downloaded let's

**[3:37]** just install SS SMS here so I'm just

**[3:39]** going to open it and it's going to ask

**[3:41]** me where to install it so like before

**[3:44]** you can either leave it to your C drive

**[3:47]** which is where everyone typically keeps

**[3:49]** it but I'm going to keep my my one

**[3:51]** somewhere else I'm going to keep it in

**[3:52]** my D

**[3:58]** drive so we'll just keep give it a few

**[4:00]** minutes to

**[4:05]** install okay so now we have installed

**[4:09]** the ssms let's try now and let's open up

**[4:14]** the SQL Server management studio so let

**[4:16]** me just open it up here so I'm just

**[4:18]** going to type SQL Server management

**[4:20]** Studio to open it up and what it's doing

**[4:23]** is it's asking me to connect to a server

**[4:26]** which in this case we're just going to

**[4:27]** use Local Host because that is what the

**[4:29]** SQL server that we installed earlier

**[4:31]** created for us so when I hit connect it

**[4:33]** will just open up this screen so this

**[4:35]** means that we are pretty much ready to

**[4:37]** work with a server to install our

**[4:40]** databases so the last thing that we need

**[4:42]** to do is to install and create those

**[4:44]** different tables and columns around

**[4:46]** Northwind database now I'm going to open

**[4:49]** up the screen here which is the last

**[4:52]** place that we need to download The

**[4:53]** Promise we're almost finished so here is

**[4:55]** the GitHub link where the SQL command is

**[4:58]** for installing the Northwind database so

**[5:02]** here we there are a few things here the

**[5:04]** one that you need is the second one this

**[5:06]** one install Northwind dsql so if you

**[5:09]** click on that it will open up a SQL

**[5:12]** script here which you can then use so

**[5:14]** you can use this button at the top here

**[5:16]** to copy RW file and these are basically

**[5:19]** just the list of scripts that you that

**[5:21]** will create the Northwind data database

**[5:23]** for you we're going to go back to the

**[5:25]** SQL Server management Studio we're first

**[5:28]** going to create the database because the

**[5:30]** script doesn't create the database for

**[5:32]** you you have to create it yourself so

**[5:33]** we're just going to name this one

**[5:37]** Northwind and to hit okay and then we're

**[5:40]** going to right click here and just new

**[5:43]** query