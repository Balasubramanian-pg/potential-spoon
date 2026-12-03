# WAYS to set ALERTS in Power BI// Dashboard Alerts, Power Automate, Data Activator

Video ID: B1JSEh30J1c
Source: https://www.youtube.com/watch?v=B1JSEh30J1c

---

**[0:00]** in this video we're going to go through

**[0:01]** a couple different ways that you can set

**[0:03]** up alerts in your parb airports we're

**[0:05]** going to go through how you can add some

**[0:07]** simple alerts for data changes and we're

**[0:10]** also going to have a brief look at some

**[0:12]** of the other more configurable tools

**[0:14]** like the power automate or the data

**[0:17]** activator all of that and more so

**[0:19]** without further Ado let's get

**[0:23]** started hi my name is fernan and welcome

**[0:27]** to the solutions abroad YouTube channel

**[0:29]** where we cover tip tricks and best

**[0:31]** practices when working with powerbi I

**[0:33]** upload new videos every week so make

**[0:35]** sure you hit that subscribe button and

**[0:36]** the bell icon to get notified when a new

**[0:39]** one is out so setting data alerts is a

**[0:41]** good way to notify your users when your

**[0:44]** data or your reports reach a certain

**[0:46]** threshold that they might have set so

**[0:49]** setting up data alerts is a pretty good

**[0:51]** way to notify your users if the data

**[0:53]** that you have in your dashboards have

**[0:55]** reached certain thresholds so for

**[0:57]** example you may want to notify your user

**[1:00]** for example if your sales targets have

**[1:02]** been reached or maybe when your reports

**[1:04]** have been refreshed Barb provides a

**[1:06]** couple of different ways that you can

**[1:08]** set this up so if you work with a

**[1:10]** powerbi service you might have noticed

**[1:12]** this button here set alerts which is

**[1:14]** probably the most obvious place where

**[1:16]** you might think you can set up alerts

**[1:18]** easily in powerbi the limitation with

**[1:20]** this current feature however is that it

**[1:22]** only works for premium or fabric

**[1:25]** capacity license users so we're going to

**[1:27]** go through it again later and the

**[1:29]** limitation with this feature is the fact

**[1:31]** that it's limited to fabric capacity

**[1:33]** users at the moment so we're going to

**[1:36]** cover this towards the end of this video

**[1:38]** and I want to go through an option with

**[1:39]** you guys that you can use without having

**[1:41]** to have this fabric capacity license and

**[1:44]** this feature is the alerts feature that

**[1:47]** you can find in the dashboards part of

**[1:49]** the powerbi service now dashboards is

**[1:52]** not very well named and it's a separate

**[1:55]** thing from the reports which is what we

**[1:57]** commonly refer to as dashboards but that

**[1:59]** dashboards is a separate thing that you

**[2:02]** use in the powerbi service and for some

**[2:05]** reason it's the only place where you can

**[2:07]** create sort of these types of alerts and

**[2:09]** I'm going to show you how you can do

**[2:11]** that and customize it further so just

**[2:13]** going through this demo here so we have

**[2:15]** a report with a bunch of visuals here a

**[2:18]** card visual Matrix and a list of months

**[2:22]** and sales in tables and at the moment we

**[2:25]** are in what we call a parb report so

**[2:28]** this is what You' be using to where

**[2:30]** you're creating it in parba desktop

**[2:32]** publishing it into the service and it

**[2:34]** becomes a report so let's say we have

**[2:36]** the scenario of the sales and we want to

**[2:38]** track the the sales value as it data

**[2:41]** changes and we might want to notify our

**[2:44]** users or we want to be notified when

**[2:47]** this value changes over time so to do

**[2:50]** that is very simple the first thing that

**[2:52]** you need to do is pin this visual into a

**[2:55]** dashboard now I have videos in the past

**[2:57]** covering what dashboards are so I'm not

**[2:59]** going to go go too deep into it but you

**[3:01]** just click the pin icon on top of the

**[3:04]** visual itself you can either pin it to

**[3:06]** an existing dashboard or a new dashboard

**[3:08]** we'll just pin it to an existing

**[3:10]** dashboard it's it's going to be the same

**[3:11]** thing and we'll hit pin and let's hit go

**[3:14]** to dashboard and this is what a sort of

**[3:18]** a dashboard looks like so from here as

**[3:20]** far as I know alerts only work with card

**[3:23]** visuals so you won't find this option on

**[3:25]** the other visual types like table for

**[3:27]** example so the if you click on the

**[3:30]** ellipses icon on the card that you just

**[3:33]** pinned you will see this option manage

**[3:35]** alerts but uh just to show you it if you

**[3:38]** go to any other visuals that is not a

**[3:40]** card visual you won't get that option so

**[3:42]** that's only for card type visuals when

**[3:45]** you click manage alerts you'll see that

**[3:47]** it will let you create alerts or rules

**[3:50]** for those alerts so if you click the

**[3:52]** plus icon here you'll see that it gives

**[3:54]** you a few different options here not too

**[3:56]** complicated but fairly simple the first

**[3:59]** few things is you can toggle the alerts

**[4:02]** set it a title that's because you can

**[4:04]** create multiple alerts across you know

**[4:06]** different reports across different cards

**[4:08]** you can set the rules for you know it's

**[4:11]** for that measure and you can change the

**[4:13]** condition if it's above or below you

**[4:15]** just set the value here under the

**[4:16]** threshold and then how often you want to

**[4:19]** get notified so either at most every 24

**[4:22]** hours or at most once an hour so

**[4:24]** basically what this means is that when

**[4:26]** your data gets refreshed how often do

**[4:29]** you want to get notified now it's

**[4:32]** especially useful if you're using sort

**[4:33]** of direct query reports where your data

**[4:37]** updates regularly so that's when you

**[4:39]** would use at most once an hour but for

**[4:41]** everyone else you probably would want to

**[4:43]** just use at most every 24 hours you can

**[4:47]** probably just set it by default but just

**[4:48]** bear in mind the sort of timings of when

**[4:51]** you want to get notified based on these

**[4:53]** settings then at the bottom here you can

**[4:55]** see there is takebox here send me an

**[4:57]** email too along with a notification I

**[5:00]** always just leave this tick box ticked

**[5:02]** and that's because that sends me an

**[5:04]** email as well the notification that they

**[5:07]** send you is the notification in here the

**[5:09]** notification center which usually I

**[5:12]** don't pay attention to this so is

**[5:14]** actually much better if it's through

**[5:16]** email so that's a lot more visible now

**[5:19]** as you can see the options here are

**[5:21]** fairly simple but at the same time

**[5:23]** fairly limited because you cannot add

**[5:26]** some more conditions or maybe just chain

**[5:28]** up some more action based on you know

**[5:31]** the the alerts that you've set up so if

**[5:32]** you want to have a bit more

**[5:34]** customization you will see this button

**[5:36]** use Microsoft power automate to trigger

**[5:38]** additional actions to add some more

**[5:40]** customization elements into your alerts

**[5:43]** so let's click that button and let's go

**[5:45]** to Power automate and see what we can

**[5:47]** set up with this feature so clicking the

**[5:49]** button takes us to the power automate

**[5:52]** which is one of the tools in the sort of

**[5:55]** power Suite I guess that's what what

**[5:57]** it's called it's completely free as as

**[5:59]** far as I've used it for the majority of

**[6:02]** things that you use and um it's pretty

**[6:04]** handy so I'm going to show you very

**[6:06]** briefly how how you work with it but I

**[6:08]** did cover it already in previous videos

**[6:10]** so if you have watched my videos for a

**[6:12]** long time I'm sure you'll be familiar

**[6:13]** with this tool so clicking that button

**[6:16]** from powerbi automatically brings us to

**[6:18]** this section of power automate which

**[6:20]** creates a uh a flow for us automatically

**[6:24]** where we can link up custom actions that

**[6:26]** will be triggered based on the alerts

**[6:28]** that we've set up so so we're just going

**[6:30]** to click continue from here and it will

**[6:32]** take us to this this view now I'm just

**[6:35]** going to switch it back to the old

**[6:37]** designer just because I'm more familiar

**[6:39]** with uh with with the old designer here

**[6:41]** but the idea here is that you have a

**[6:44]** trigger and then you have an action and

**[6:46]** power automate lets you customize all of

**[6:49]** that in a visual manner so that means

**[6:51]** that setting all of these up is very

**[6:53]** easy even for business users so the

**[6:56]** first thing that we're going to do from

**[6:57]** here is we're going to

**[6:59]** bring up the alert ID here which is

**[7:01]** which alert to is to be triggered now

**[7:04]** nothing is showing up here because we

**[7:05]** didn't actually save the alert that

**[7:07]** we've created so let's say I'm just

**[7:09]** going to create an example alert here so

**[7:12]** let's just say we want to get notified

**[7:14]** if it reaches for for 1.4

**[7:19]** million we'll just hit

**[7:22]** save and let's see if it's going to I

**[7:25]** think we just need to refresh this all

**[7:28]** let let's close CL this and let's go

**[7:30]** back to the alerts part so again manage

**[7:33]** alerts let's follow that link let's

**[7:36]** click continue from

**[7:38]** here go back to the old designer and

**[7:41]** from here when we click the drop down it

**[7:43]** should hopefully show up here the the

**[7:45]** trigger name is called sales so that's

**[7:47]** the first step so we are now monitoring

**[7:50]** for a trigger so when a trigger happens

**[7:52]** what do we want it to do so as an

**[7:54]** example let's just keep it simple for

**[7:56]** now let's say we just want it to send an

**[7:58]** email so here uh when I click the plus

**[8:00]** button it asks me to choose an operation

**[8:03]** which is basically what the action uh

**[8:05]** what action needs to happen so we're

**[8:07]** going to look for send an email which is

**[8:11]** either of these so you just simply click

**[8:13]** one of them and here you go so as you

**[8:15]** can see already it gives me a lot more

**[8:17]** customizability even just through

**[8:19]** sending email because one it lets me

**[8:22]** choose multiple recipients which the

**[8:24]** previous alert didn't allow us to do uh

**[8:26]** you can choose a subject and a body to

**[8:29]** give your notifications a lot more

**[8:32]** flavor so now that you know how to use

**[8:34]** the simple alerts using dashboards and

**[8:36]** using power automates to create some

**[8:39]** more customizable actions based on those

**[8:41]** triggers let's Now cover this feature

**[8:44]** the set alerts feature that you would

**[8:46]** normally see in powerb reports so just

**[8:49]** going back to our report here I'm just

**[8:52]** going to go back by clicking on the card

**[8:56]** it will take us to a report here in our

**[8:59]** workspace and you'll notice that when I

**[9:02]** click set alerts the first thing that

**[9:04]** you'll notice is that it will select one

**[9:06]** of the visuals in the report itself

**[9:10]** you'll know that it's selected because

**[9:11]** it's highlighted so as I click on other

**[9:14]** visuals it gets kind of focused on with

**[9:17]** this feature as you'll notice data

**[9:19]** activator is currently in preview so if

**[9:22]** you're going to use it just be aware

**[9:23]** that it is a preview feature at the

**[9:25]** moment so let's use one of these ones so

**[9:29]** this this one is a card for example as

**[9:30]** you can see you can choose which measure

**[9:33]** you want to set an alert to you can

**[9:35]** choose the condition which is similar to

**[9:37]** before with a little bit more control

**[9:39]** over what conditions there are and the

**[9:41]** notification type so a new one here is

**[9:43]** the teams and then at the bottom here

**[9:45]** you can choose where you want to save

**[9:47]** your alert so which workspace you want

**[9:49]** the the item to be saved now it saves a

**[9:52]** reflex item which is basically what the

**[9:54]** alert system is powered by so you just

**[9:56]** need to choose which workspace you want

**[9:58]** to store that in now this is the

**[10:00]** limitation of the current data activator

**[10:03]** is the fact that you need to have a

**[10:06]** fabric free trial or fabric capacity in

**[10:09]** order to take advantage of this feature

**[10:12]** which not a lot of people will have you

**[10:14]** might have if you have signed up for

**[10:16]** that fabric free trial which is a

**[10:18]** Perpetual license at the moment that

**[10:20]** renews every 60 days or so but I don't

**[10:23]** have that anymore I am a premium per

**[10:25]** user so if you want to use this you need

**[10:27]** to make sure that you have a pre premium

**[10:29]** workspace with a fabric capacity license

**[10:32]** to create something using this feature

**[10:35]** so I've switched to another tenant here

**[10:38]** with a fabric license or fabric free

**[10:41]** trial with a workspace that is premium

**[10:44]** or or and a trial version so we should

**[10:46]** be able to use the data alerts SE part

**[10:50]** here so let's click set alerts once more

**[10:52]** as you can see doesn't give me a u a

**[10:54]** warning anymore so we're just going to

**[10:56]** set up something here so let's say yeah

**[10:59]** so let's apply a filter or an alert

**[11:03]** there let's say let's start an alert so

**[11:06]** we're going to choose the workspace and

**[11:09]** we're going to choose to create a new

**[11:11]** reflex item in this workspace we're just

**[11:14]** going to call it cells template and I'm

**[11:15]** just going to show you quickly what it

**[11:17]** creates so let's creates the alert let's

**[11:20]** wait for the reflex to be created for

**[11:27]** us okay so now here we are in the actual

**[11:32]** workspace and as you can see we have one

**[11:34]** of the reports that I've published and

**[11:36]** the reflex item that we've created which

**[11:38]** houses the alerts that we have just set

**[11:40]** up now the reflex item is a byproduct of

**[11:44]** the data activator feature and it's

**[11:46]** something that I mean to cover at some

**[11:49]** point in the future but for now um you

**[11:51]** just need to understand that the reflex

**[11:53]** item lets you or at least from what I

**[11:56]** understand it lets you monitor things

**[11:57]** about your alerts how many times it's

**[11:59]** been triggered and and I believe you can

**[12:02]** also set up sort of custom triggers and

**[12:05]** use it with power ultimate similar to

**[12:07]** how we use the dashboards before and

**[12:10]** that's really it for this video I hope

**[12:12]** that's given you some options on how you

**[12:14]** can set up alerts in powerbi thanks for

**[12:17]** watching as usual give this video a like

**[12:19]** if you found it easeful give it a

**[12:20]** dislike if you didn't s to do better for

**[12:22]** next time ask your questions in the

**[12:24]** comment section box below so I can help

**[12:26]** you and you can help others if you like

**[12:28]** this video we have a patreon page where

**[12:30]** you can support the channel and get

**[12:31]** exclusive perks like Early Access demo

**[12:33]** files and credits at the end of these

**[12:35]** videos thanks again for watching and see

**[12:37]** you in the next one bye-bye