# How to use CULTURES and USERCULTURE for AUTO TRANSLATIONS // Beginners Guide to Power BI in 2023

Video ID: aW6YLAyes7Y
Source: https://www.youtube.com/watch?v=aW6YLAyes7Y

---

**[0:00]** in this video I'm going to show you how

**[0:02]** you can use translations and cultures in

**[0:05]** parbi in order to translate your reports

**[0:08]** automatically I'm going to show you how

**[0:10]** you can customize it using tabular

**[0:12]** editor as well as how you can use Dax

**[0:14]** functions like user culture in order to

**[0:17]** dynamically change or add translations

**[0:19]** to your ports all of that and more so

**[0:22]** without further Ado let's get

**[0:26]** started hi my name is fernan and welcome

**[0:30]** the the solutions abroad YouTube channel

**[0:32]** where we cover tips tricks and best

**[0:34]** practices when working with harbi I

**[0:36]** upload new videos every week so make

**[0:38]** sure you hit that subscribe button and

**[0:39]** the bell icon to get notified when a new

**[0:41]** one is out so translated reports or

**[0:44]** multilingual reports is actually not a

**[0:47]** topic that is new to me and in fact I

**[0:49]** created a video in the past and in that

**[0:52]** video we covered essentially how you can

**[0:54]** convert the different rows of data that

**[0:57]** you have and create sort of translation

**[0:59]** tables so that when you want to

**[1:00]** visualize them in different languages

**[1:02]** the row data gets translated

**[1:05]** automatically however as part of the

**[1:07]** October 2023 feature for powerbi the

**[1:11]** model Explorer has come out which has

**[1:14]** exposed a lot of semantic model elements

**[1:16]** one of them is cultures which is to do

**[1:19]** with translation so I thought I'd cover

**[1:21]** and revisit this topic once again so

**[1:24]** what am I talking about so here I am in

**[1:27]** our sample report which I created for

**[1:29]** today it's just are typical North Wind

**[1:31]** data sets here and I've kind of created

**[1:33]** the data model already on the back and

**[1:35]** I'm already showing some report here the

**[1:38]** line chart of sales which is just the

**[1:40]** monthly sales for all of the different

**[1:42]** products that The North Wind Traders

**[1:44]** have sold now if you're using the

**[1:46]** October version and you've already

**[1:48]** enabled model Explorer you'll find that

**[1:51]** option under the model view and then on

**[1:53]** the model tab here you will see the

**[1:55]** semantic model which has a bunch of

**[1:57]** different features here that you can

**[1:59]** kind of of use or customize and one of

**[2:02]** them is cultures now if you expand that

**[2:04]** culture you will see there's only one

**[2:07]** there which is the default culture that

**[2:08]** you have set in your report now unlike

**[2:11]** the other features in the semantic model

**[2:14]** here you can't rightclick and create a

**[2:16]** new culture here and that's I'm not sure

**[2:19]** why but the only way that you can create

**[2:21]** new cultures or different translations

**[2:23]** is through the tabular editor so tabular

**[2:26]** editor is one of the external tools that

**[2:28]** you can use alongside powerbi to kind of

**[2:31]** explore the different properties of the

**[2:33]** data model that is not available in the

**[2:35]** front end of powerbi desktop now you'll

**[2:37]** find the external under external tools

**[2:40]** and I've already covered tabular editor

**[2:42]** and how to install it in the past

**[2:43]** tabular editor has a new version which I

**[2:46]** think you need to pay for so I haven't

**[2:48]** really upgraded to that version so I

**[2:50]** still have the old version which I just

**[2:53]** use for kind of simple means to explore

**[2:56]** my model so if you have this version you

**[2:58]** just simply click on it it will bring up

**[3:02]** this view here which is basically the

**[3:05]** tabular or or the view of your model now

**[3:07]** it looks very familiar because this is

**[3:09]** the kind of view that you get from the

**[3:11]** model Explorer one of them is the one

**[3:14]** that we are focusing on which is the

**[3:15]** translations we have currently English

**[3:18]** US translation and from here you can

**[3:21]** just simply create new translation files

**[3:24]** here or create a new translation so

**[3:26]** right click new

**[3:28]** translation and it will bring up this

**[3:30]** window so as you can see there are a

**[3:32]** bunch of different options for you to

**[3:33]** choose from so let's look for a pretty

**[3:37]** simple one let's look for Spanish in

**[3:40]** Spain so es right here so what it will

**[3:43]** do is it will just add a new translation

**[3:46]** here alongside our default one English

**[3:50]** and Spanish and what this does is it

**[3:52]** enables a new property on all of the

**[3:55]** model elements that you have to have a

**[3:57]** counterpart for this translation so what

**[4:00]** do I mean by that so if we go to the

**[4:01]** tables view here and uh let's go to one

**[4:04]** of these tables so let's go to the

**[4:07]** orders table so when we click that

**[4:09]** orders table you have your basic

