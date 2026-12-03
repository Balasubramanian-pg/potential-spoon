# PROGRESS GAUGE BARS using NO CUSTOM VISUALS in Power BI // Customisable Ranges and Slices

Video ID: PrAeLyQzSUc
Source: https://www.youtube.com/watch?v=PrAeLyQzSUc

---

**[0:00]** in this video I'm going to show you how

**[0:01]** you can create a progress gauge bar that

**[0:04]** lets you see your progress against rag

**[0:07]** values we're going to go through this

**[0:09]** step by step together so you can follow

**[0:11]** along and do it for yourself all of that

**[0:13]** and more so without further Ado let's

**[0:15]** get

**[0:18]** started hi my name is fernan and welcome

**[0:21]** to the solutions abroad YouTube channel

**[0:23]** where we over tips tricks and best

**[0:25]** practices when working with RBI I upload

**[0:28]** new videos every week so make sure you

**[0:29]** hit that subscribe button and the bell

**[0:31]** icon to get notified when a new one is

**[0:33]** out so not so long ago I created a video

**[0:36]** that lets you create progress bars using

**[0:38]** some simple tricks with the default line

**[0:41]** chart in powerbi so that lets you see

**[0:43]** the progress of your value against the

**[0:46]** maximum in a Target so if you haven't

**[0:49]** really seen that video and you are

**[0:51]** interested go check out that video and

**[0:53]** actually before we start I just wanted

**[0:54]** to give a huge shout out to Gerard Dugan

**[0:58]** because this is actually his genius

**[1:00]** solution so because I really found it

**[1:03]** super flexible and really interesting to

**[1:04]** implement so I thought I'd cover it in a

**[1:06]** video so you can find out for yourself

**[1:09]** how you can use it so I'll leave a link

**[1:10]** to his original solution in the

**[1:12]** description box below so you can check

**[1:14]** it out yourself so basically I had this

**[1:16]** situation at work I had a list of values

**[1:20]** that I was given at the moment we are

**[1:22]** using you know total sales across the

**[1:25]** different months within the company and

**[1:26]** for each of those months there is a

**[1:28]** target monthly value now what I wanted

**[1:31]** to do was to show the progress of the

**[1:34]** sales for that month against the target

**[1:37]** monthly in a kind of progress gauge bar

**[1:39]** and the extra requirement for this is

**[1:41]** that they want to be able to see the

**[1:43]** progress against some rag values so rag

**[1:47]** means red Amber and green at least in

**[1:50]** the business sense and basically it

**[1:52]** gives your business users other a glance

**[1:54]** if that progress is you know good or not

**[1:58]** and the visual that we're going to use

**[2:00]** for at least in this case is the Stacked

**[2:02]** bar charts so let's just get started

**[2:04]** with the demo here so I'm just going to

**[2:06]** make a space somewhere here for my table

**[2:09]** so we can refer to it later and in fact

**[2:11]** we're going to change it into a slicer

**[2:13]** anyway so we're going to just add a few

**[2:16]** things here so as you can see we already

**[2:18]** have the sales and the target monthly

**[2:20]** measures we're just going to create a

**[2:22]** few more measures for our rag values so

**[2:26]** we're going to use add red

**[2:28]** 0.33

**[2:31]** change it into a

**[2:33]** percentage add Amber is also

**[2:42]** 0.33 and then green 0.33 and the reason

**[2:45]** why we're creating these partitions is

**[2:47]** so that they are evenly distributed in a

**[2:50]** bar chart when we visualize them they're

**[2:52]** also separated so that we can creates

**[2:54]** different colors for each of these

**[2:56]** different areas and they will serve as

**[2:58]** sort of the the background to show the

**[3:01]** progress and where that progress fits in

**[3:03]** this rag gauge so we're going to choose

**[3:06]** the Stacked bar chart here and then

**[3:09]** we're just going to 