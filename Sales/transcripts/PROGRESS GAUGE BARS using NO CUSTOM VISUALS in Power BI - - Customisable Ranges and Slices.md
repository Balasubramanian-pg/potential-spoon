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

**[3:09]** we're just going to start adding some of

**[3:10]** these calculations in this so we'll

**[3:12]** start with the red Amber and green I'm

**[3:17]** just going to make some space here and

**[3:20]** uh okay so it doesn't quite look like

**[3:22]** progress gauge yet so we're going to

**[3:24]** just do a few formatting things here so

**[3:27]** we're going to remove a few things like

**[3:28]** the titles the

**[3:31]** Legends remove the axes because those

**[3:34]** are sort of irrelevant for us we're

**[3:37]** going to also change or reduce the

**[3:39]** paddings just to make some more space

**[3:42]** for the bars

**[3:45]** so yeah so just remove the paddings on

**[3:47]** the top and the bottom so that way you

**[3:49]** can kind of reduce the size of this

**[3:53]** progress gauge and kind of maximize the

**[3:56]** space that you're using in it and then

**[3:58]** the next thing we are just going to

**[4:00]** start changing the colors for each of

**[4:03]** these areas now we for each of these

**[4:06]** measures is 0.33 because we want it to

**[4:09]** add up to 100% so what we're going to do

**[4:12]** is we're going to go to the bars going

**[4:14]** to change the colors to the right colors

**[4:17]** that we expect so red Amber and green

**[4:23]** something like this so now we've created

**[4:26]** the sort of the the rag part now we want

**[4:29]** toate creates the progress so where the

**[4:32]** progress lies in this gauge so we're

**[4:34]** going to do that by creating it into a

**[4:36]** measure and then putting it as part of

**[4:38]** the chart so we're going to start by

**[4:40]** creating a new measure here I'm going to

**[4:42]** call it progress and uh what we're going

**[4:45]** to do is start with a variable because I

**[4:46]** want to just store the percentage here

**[4:48]** we're going to use it in an if statement

**[4:50]** so it's much more efficient this way so

**[4:52]** we're going to get the calculation here

**[4:55]** for the progress so sales against Target

**[4:58]** monthly

**[5:00]** and the reason why we want to wrap it

**[5:02]** into an if statement is because you will

**[5:04]** have instances where the months will

**[5:07]** have more sales significantly more sales

**[5:09]** than what is in the Target monthly so in

**[5:12]** those cases we just want to make sure

**[5:13]** that if it does exceed the target

**[5:15]** monthly value that we just want to put

**[5:18]** the the progress on the very highest

**[5:20]** parts of our bar chart so in this if

**[5:23]** statement we're going to say if the

**[5:25]** value is greater than

**[5:27]** one that's not greater greater than one

**[5:30]** then leave it to one

**[5:32]** else give me the

**[5:34]** percentage so now that that is done

**[5:37]** let's just test and see if that is

**[5:40]** showing or should be showing the right

**[5:42]** value so let's put it into a table let's

**[5:46]** just change it into a

**[5:51]** percentage and then let's bring

**[5:55]** in the

**[5:57]** monthly slicer so this is is the slicer

**[6:00]** that lets you select the

**[6:01]** month and change it into a vertical list

**[6:06]** so if we choose let's say a good one

**[6:08]** would

**[6:09]** be this one March 1997 so £

**[6:14]** 39,000 in sales is 57% against the

**[6:17]** target which is 70,000 so I think it's

**[6:19]** working as expected I just want to see

**[6:21]** how it works on sales with a super high

**[6:26]** sales than the target so let me just

**[6:29]** check which one here we go so this has a

**[6:33]** bit little bit more than what is in the

**[6:35]** Target and it's the Target or the

**[6:37]** progress is showing 100% regardless so

**[6:39]** this is the behavior that we want so now

**[6:41]** that we've done that we simply just go

**[6:43]** back to this stacked bar chart and we're

**[6:46]** going to go to the reference line we're

**[6:48]** going to add the line 