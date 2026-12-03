# Build Reports FAST // TOP THINGS TO INCLUDE IN PBIX TEMPLATE // Beginners Guide to Power BI

Video ID: jVC4D1WLhhs
Source: https://www.youtube.com/watch?v=jVC4D1WLhhs

---

**[0:00]** in this video we're going to cover some

**[0:01]** of the things that I incorporate in my

**[0:04]** parb templates to make my development

**[0:06]** life a lot easier we're going to go

**[0:08]** through each one of them and why I use

**[0:10]** them in the first place all of that and

**[0:12]** more so without further Ado let's get

**[0:17]** started hi my name is fernan and welcome

**[0:20]** to the solutions abroad YouTube channel

**[0:22]** where we over tips tricks and best

**[0:25]** practices when working with powerbi I

**[0:27]** upload new videos every week so make

**[0:29]** sure you hit that subscribe button and

**[0:30]** the bell icon to get notified when a new

**[0:32]** one is out so creating a template in the

**[0:35]** form of a parb report can save you a lot

**[0:37]** of time especially if you create a lot

**[0:40]** of reports with a lot of sort of

**[0:42]** repeating features that you typically

**[0:44]** add in them a someone who creates a lot

**[0:47]** of parb a reports on a regular basis I

**[0:50]** have a lot of typical things that I add

**[0:53]** in usually a lot of my reports so things

**[0:55]** like measures backgrounds things like

**[0:58]** this and having a parba template already

**[1:01]** pre-created for you with all of these

**[1:03]** various things preloaded just saves you

**[1:06]** a lot of time kind of customizing the

**[1:08]** look and feel of your ports it's

**[1:11]** actually so important that I covered it

**[1:12]** already in one of my videos last year

**[1:16]** however since then my workflow have

**[1:18]** slightly changed due to just maturing my

**[1:21]** workflow but also because of some of the

**[1:23]** new features that came out so today I'm

**[1:25]** going to recover the new workflow that I

**[1:28]** use as well as some of the old old

**[1:30]** things that I still Implement to make my

**[1:32]** life easier so the first thing that I

**[1:35]** make sure that my templates have set up

**[1:37]** already are the option settings menu so

**[1:40]** by default when you install parb desktop

**[1:42]** for the first time the settings that

**[1:44]** will be applied will be those settings

**[1:46]** that are for beginners however as you

**[1:49]** work with parbi more and more you'll

**[1:51]** find that you might want to implement

**[1:53]** some more complex or Advanced features

**[1:55]** or maybe you want to disable some

**[1:57]** features so that you can do some more

**[1:59]** best practice practice elements

**[2:00]** something like the auto dates time

**[2:02]** tables so we're just going to go through

**[2:04]** quickly some of the settings that I

**[2:06]** enable or disable so here I am in my

**[2:09]** templates uh demo report here we're just

**[2:11]** going to go to file options and settings

**[2:14]** and

**[2:16]** options so the first thing that you or

**[2:19]** at least I do is just make sure to

**[2:21]** disable this autod date time for new

**[2:24]** files and that's because we want to use

**[2:26]** a kind of a unified calendar table which

**[2:29]** I'm I'm going to go through as a

**[2:30]** separate section on this video the next

**[2:33]** thing that I just make sure uh that I

**[2:35]** enable or disable are the preview

**[2:37]** features so these are basically Early

**[2:40]** Access features that the parbi team

**[2:42]** releases every month they are or at

**[2:44]** least from my perspective they've never

**[2:46]** had any sort of report breaking bugs so

**[2:50]** maybe they might have some features

**[2:51]** missing but typically they either sort

**[2:54]** of give me new ways to visualize my data

**[2:57]** so something like the new card visual or

**[2:59]** or just improve the way that I work with

**[3:02]** you know the the report development so

**[3:04]** maybe the model Explorer which lets me

**[3:06]** kind of customize some of the kind of

**[3:08]** deeper elements of my metadata so let's

**[3:11]** go through some of the other settings

**[3:13]** that I typically just make sure I enable

**[3:15]** or disable so again as I mentioned the

**[3:18]** autod date time I disable that typically

**[3:20]** you also want to make sure you disable

**[3:22]** autod detect new relationships it's not

**[3:25]** really necessary it's an optional thing

**[3:27]** but I prefer to have better control of

**[3:29]** my relationships especially when I bring

**[3:31]** in new tables I want to I don't want

**[3:33]** powerbi to kind of deciding that for me

**[3:35]** just so that I have full control over

**[3:38]** that and then under query reduction here

**[3:41]** just also typically disable cross

**[3:43]** highlighting or filtering by default

**[3:46]** again it's another optional feature but

**[3:48]** because I like to have control over all

**[3:51]** of those elements I typically just

**[3:53]** disable this so this might not apply for

**[3:56]** you because you might want to be able to

**[3:57]** cross filter or cross highlight your

**[3:59]** visuals and then if you don't like this

**[4:02]** option um you can keep that disabled

**[4:05]** there's another option here which I like

**[4:07]** enabling so this one change default

**[4:10]** visual interaction from cross-

**[4:11]** highlighting to cross filtering I just

**[4:13]** find that cross- highlighting especially

**[4:15]** in most cases doesn't really work

**[4:18]** especially if you have a lot of data

**[4:20]** points so I prefer to always be using

**[4:23]** cross filtering anyway so this basically

**[4:25]** changes those default settings when you

**[4:28]** create filters from visuals to always be

**[4:31]** cross filtering now that's pretty much

**[4:33]** the settings that I just make sure that

**[4:34]** I do so that pretty much covers the

**[4:36]** settings section so I'm going to hit

**[4:38]** okay and let's move on to the data model

**[4:40]** so let's go through some of the things

**[4:42]** that I typically set up that helps me

**[4:44]** out to make my life easier when it comes

**[4:46]** to data modeling so as you can see here

**[4:48]** on the right hand side we already have a

**[4:50]** few things set up let's start with the

**[4:52]** first one which is our calculations uh

**[4:55]** measure table if you've been around the

**[4:57]** channel for a long time you'll know that

**[4:59]** I always set up a measures table here

**[5:01]** typically the calculations measure table

**[5:03]** and it's basically just a way for me to

**[5:06]** organize my measures all in one place

**[5:08]** you can put them into folders but this

**[5:11]** way I'm able to kind of easily sort them

**[5:13]** and manage them and not be stuck in

**[5:15]** their individual tables as you can see

**[5:18]** in this measure table I've already

**[5:20]** created a few things that you can

**[5:22]** potentially use and you might have

**[5:24]** different measures here that you might

**[5:26]** be using but these are some of the ones

**[5:28]** that just pop in my head

**[5:30]** so you have your Alpha for example so

**[5:32]** this is the hex code for a transparent

**[5:35]** color which is not available when you or

**[5:38]** at least in most cases when you change

**[5:40]** different settings in your report so

**[5:43]** typically when there is conditional

**[5:45]** formatting and I want to hide certain

**[5:47]** elements I can change that into an alpha

**[5:49]** or refer to this measure and it will

**[5:52]** just hide that element it could be the

**[5:53]** label it could be a bar and it gives you

**[5:55]** a lot of ways to kind of customize the

**[5:58]** look and feel of your report

**[6:00]** the next thing is the timestamp which

**[6:02]** basically is what it is so it just gives

**[6:04]** me the current Tim stamp as of now so

**[6:08]** it's useful if you are you know sending

**[6:10]** or sharing reports around it just either

**[6:12]** add it as part of your subtitle or part

**[6:14]** of your title and it's a good way to

**[6:16]** just Tim stamp your reports so that

**[6:18]** people know how fresh or when that

**[6:20]** report was last run next let's move on

**[6:23]** to the calendar table now again the

**[6:26]** calendar table is one of the kind of

**[6:28]** best practices that I always tell people

**[6:31]** to make sure that they have because it

**[6:33]** gives you a lot of ways and dimensions

**[6:36]** to play around with your dates or your

**[6:38]** time intelligence calculations by just

**[6:41]** having and setting up a calendar table

**[6:43]** now I already created a bunch of videos

**[6:46]** about how to create calendar tables in a

**[6:48]** number of different ways so we're not

**[6:49]** going to go through that today but the

**[6:51]** important thing is that to have the

**[6:53]** calendar table already set up the

**[6:56]** calendar table will always stay the same

**[6:58]** they will be static and it will always

**[7:00]** have all of those different dimensions

**[7:02]** so why have to recreate it every time

**[7:05]** you have to create a new report just

**[7:07]** simply create one ready for you so that

**[7:09]** you can simply start working on your

**[7:11]** time intelligence stuff straight away

**[7:13]** the next thing here that is available is

**[7:15]** the calculation groups I named this

**[7:17]** onetime intelligence now calculation

**[7:19]** groups it's not really a new feature but

**[7:21]** it's a new feature that became more

**[7:24]** visible in the front end as part of the

**[7:26]** October 2023 updates and it's basically

**[7:29]** a feature that lets you reuse measures

**[7:31]** so instead of recreating measures a

**[7:33]** billion different times you can simply

**[7:35]** create a Time calculation group for it

**[7:38]** so that your other measures can be used

**[7:40]** in context with that calculation group

**[7:42]** saving you some time for having to kind

**[7:44]** of recreates or rewrites those measures

**[7:47]** now I did Cover calculation groups in a

**[7:49]** separate video if you want to learn more

**[7:50]** about it but the point is take advantage

**[7:53]** of the calculation groups the one thing

**[7:55]** that you can already set up even before

**[7:57]** you start any reports is any time

**[7:59]** intelligence calculation groups that you

**[8:01]** might want to use so at the moment if we

**[8:04]** go to the model view under the model tab

**[8:07]** here if you look at my calculation items

**[8:10]** here I've only created a few but since

**[8:13]** we already have the calendar table set

**[8:15]** up you can immediately start creating a

**[8:18]** set of your calculation groups typically

**[8:20]** the ones that people might want to know

**[8:22]** are you know values last month last

**[8:24]** quarter last year year inear percentage

**[8:28]** maybe or versus same period last year a

**[8:31]** lot of these measures can be reusable

**[8:33]** depending on the context and the beauty

**[8:35]** with the calculation group is that if

**[8:36]** and when you want to use them they're

**[8:38]** already there for you to start utilizing

**[8:40]** so it's really I think it's one of the

**[8:43]** more key things that I think everyone

**[8:45]** should set up as part of their templates

**[8:47]** if you want to set one up just it just

**[8:50]** saves you a lot of time having to

**[8:52]** remember how to write certain things you

**[8:54]** can just use the calculation groups

**[8:56]** instead so the next thing that I

**[8:58]** typically make sure I check are The

**[9:01]** Styling options in the reports so what I

**[9:03]** mean by these are the the fonts the

**[9:05]** color schemes which you can actually

**[9:08]** change from The View ribbon here on the

**[9:10]** top as you can see you have a bunch of

**[9:13]** pre-created themes that you can use

**[9:16]** which you know has its own color schemes

**[9:19]** fonts but you can also customize your

**[9:21]** sort of current theme so you're able to

**[9:23]** change different things like colors

**[9:25]** different elements like text so what

**[9:27]** should it how should it show col cards

**[9:30]** how should it show visual should it show

**[9:31]** borders headers there a bunch of things

**[9:33]** that you can customize here what's super

**[9:35]** important here is if you're building

**[9:37]** reports for organizations where they're

**[9:39]** using certain branding guidelines you

**[9:42]** might want to make sure that you're

**[9:43]** using the right font uh type or maybe

**[9:46]** using the right color schemes so by

**[9:49]** creating and setting up a theme it just

**[9:51]** make sure that when you create new

**[9:53]** visuals in the page it automatically

**[9:55]** uses those certain settings when you

**[9:58]** bring up the color wheel it will start

**[10:00]** bringing up the color schemes of the

**[10:02]** company first which makes it easy or at

**[10:04]** least easier to build reports that

**[10:07]** automatically looks like you know what

**[10:09]** you want it to look like one trick that

**[10:11]** I incorporate in a lot of my parb

**[10:13]** reports is by using or incorporating

**[10:16]** static elements as part of the report

**[10:20]** background this way it saves powerbi

**[10:22]** some loading time it also gives me a lot

**[10:24]** more flexibility in what kind of shapes

**[10:27]** or elements that I want to to use in the

**[10:29]** page last year I was using PowerPoint

**[10:32]** just because it was one of the free

**[10:33]** tools that I like using but this year

**[10:36]** I've started to move more and more to

**[10:39]** towards like online services so I've

**[10:41]** been creating my backgrounds in canva

**[10:44]** just because it's really easy to use but

**[10:46]** it also gives you a lot of different

**[10:47]** features that PowerPoint doesn't so the

**[10:49]** access to a lot more icons and other

**[10:52]** tools like you know background erasers

**[10:55]** or you know adding borders and it just

**[10:57]** gives me a lot more utility and I also

**[10:59]** use it to edit my thumbnails for my

**[11:02]** YouTube videos so it's kind of a double

**[11:05]** Advantage for me but if you're starting

**[11:06]** out PowerPoint is definitely perfectly

**[11:09]** okay to use there are also other tools

**[11:11]** that I can see like a lot of other

**[11:13]** report developers use so figma but the

**[11:16]** overarching point is that you should be

**[11:17]** thinking about using backgrounds if you

**[11:20]** want to customize the look and feel of

**[11:22]** your reports the last thing that I add

**[11:24]** on my templates are the typical visual

**[11:26]** elements that I add in my reports by

**[11:29]** creating these at the beginning it just

**[11:31]** lets me use the format painter to just

**[11:34]** copy and paste those settings into my

**[11:37]** different visual elements so here I've

**[11:39]** created one as an example for a kpi card

**[11:42]** it's just an example but this is like

**[11:44]** maybe a styling choice that I chose for

**[11:46]** my template so I wanted to always have

**[11:49]** this B border with rounded Corners with

**[11:51]** this header with this specific color and

**[11:53]** what it does is if I create let's say a

**[11:56]** new card in this report

**[11:59]** as you can see it doesn't follow that

**[12:01]** but if I click and select format

**[12:04]** painter it will automatically apply all

**[12:07]** of those settings from those visuals to

**[12:10]** the one that I've just created saving me

**[12:11]** a lot of time of going through the

**[12:13]** format pane changing the colors adding

**[12:16]** the borders which adds up over time I

**[12:18]** don't try to overdo this though so I

**[12:21]** just create the ones that I would

**[12:23]** typically use so your cards your bar

**[12:25]** charts your line charts your tables and

**[12:28]** that way I can just pick and choose

**[12:30]** which ones I want to use and that's

**[12:32]** really it for this video I hope you now

**[12:34]** know how easy it is to create your

**[12:36]** powerbi templates to save you some time

**[12:39]** when it comes to your report development

**[12:41]** thanks for watching as usual give this

**[12:43]** video a like if you found it useful give

**[12:45]** it a dislike if you didn't so to do

**[12:47]** better for next time ask your questions

**[12:49]** in the comment section box below so I

**[12:50]** can help you and you can help others if

**[12:52]** you like this video we have a patron

**[12:54]** page where you can support the channel

**[12:56]** and get exclusive perks like Early

**[12:58]** Access that Mo files and credits at the

**[13:00]** end of these videos thanks again for

**[13:01]** watching and see you in the next one

**[13:03]** bye-bye