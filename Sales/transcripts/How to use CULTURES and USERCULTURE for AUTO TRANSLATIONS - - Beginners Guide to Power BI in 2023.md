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

**[4:11]** information here the different basic

**[4:13]** properties the metadata stuff all you'll

**[4:16]** see at the bottom is the translations

**[4:18]** perspectives and security and then under

**[4:20]** translated names or translated

**[4:23]** descriptions you will now have an option

**[4:24]** to update the translation for both of

**[4:28]** these so for English it will be the

**[4:31]** default so we just kind of leave it

**[4:32]** blank however when it's using the Spain

**[4:35]** you can add a different value here so

**[4:37]** that it translates the name of that

**[4:40]** table into Spanish when the user that's

**[4:43]** using it is using the Spanish culture so

**[4:46]** if their settings are set to be using

**[4:48]** the Spanish kind of settings it will use

**[4:51]** that translated version now these

**[4:54]** translations affect you know different

**[4:56]** elements within your model already so it

**[4:59]** affects as far as I've tested the tables

**[5:02]** columns and measures that you've already

**[5:05]** created you can update the translations

**[5:07]** and then that will just change

**[5:09]** accordingly so since our simple report

**[5:13]** the line chart if you remember is

**[5:14]** showing the sales by month I want to

**[5:16]** just change a few things here just so

**[5:18]** that we can preview how they would look

**[5:19]** like so first of all we you want to

**[5:21]** change the month so I'm going to go to

**[5:23]** the calendar table here I'm going to

**[5:25]** click the month calculated column here

**[5:28]** and then under transl

**[5:30]** displays we're going to go to the

**[5:32]** Spanish version and we're going to call

**[5:34]** this one mess which I I believe that is

**[5:36]** the that is the Spanish version of the

**[5:39]** month and then we're going to go to the

**[5:41]** calculations and we're going to look for

**[5:43]** the sales measure which I have created

**[5:45]** and again here we're going to change the

**[5:48]** Spanish translated name into ventas

**[5:52]** which is again I believe is the right

**[5:54]** term for it in Spanish so now that we're

**[5:57]** done we're just going to make sure that

**[5:58]** we save the the changes that we've made

**[6:00]** into this model we'll click X for now so

**[6:04]** just we'll go back to the powerbi

**[6:06]** desktop here and as you can see nothing

**[6:08]** is nothing will change here at the

**[6:10]** moment because we are by default using

**[6:13]** the English culture so what I'm going to

**[6:16]** do is I'm going to publish this in

**[6:17]** powerbi just so that we can preview how

**[6:19]** that would look like so I'm going to hit

**[6:21]** publish here I'm going to publish it in

**[6:24]** one of these

**[6:28]** workspaces Okay so now that that's

**[6:30]** published let's go and have a look

**[6:34]** at that reports now so here it is now in

**[6:39]** the powerbi

**[6:44]** service so again nothing has changed yet

**[6:46]** because in our parb service the setting

**[6:49]** is still using the English culture now

**[6:52]** if we want to see how this would look

**[6:54]** like in a culture where it's using the

**[6:56]** Spanish setting we're going to go to

**[6:58]** settings

**[7:00]** hit General and then under select

**[7:02]** displayed language you want to select

**[7:05]** Spanish

**[7:06]** so we'll select that one and hit

**[7:09]** okay so now we're going to go back to

**[7:12]** our reports and as you can see a few

**[7:15]** things have changed so the labels on the

**[7:18]** axis have changed but that's to be

**[7:21]** expected because you know it's now kind

**[7:23]** of using the culture but not just that

**[7:26]** but as you can see like the titles for

**[7:28]** the X and Y have changed to the

**[7:30]** translated names that we've set along

**[7:33]** with the title now the title changed or

**[7:35]** translated automatically that's because

**[7:37]** we didn't really customize the title um

**[7:40]** when you create reports or visuals in

**[7:42]** powerbi depending on what columns or

**[7:45]** measures you put in that visual powerbi

**[7:48]** automatically creates a title for you

**[7:51]** now if you don't customize that title it

**[7:53]** will automatically take in or it will

**[7:55]** automatically fill that part for you so

**[7:58]** that means that we got the added benefit

**[8:01]** of the changing of the cultures because

**[8:03]** it just automatically translated the

**[8:05]** title for us into Spanish so just one

**[8:08]** thing to be careful of which is that if

**[8:11]** you are creating new translations in the

**[8:15]** tabular editor you noticed and if I just

**[8:17]** show it to you quickly that there are a

**[8:19]** lot of options for you or available for

**[8:22]** you when you add a new translation so

**[8:25]** when I create a new translation here

**[8:28]** this option gives you a ton of options

**[8:31]** however when you go to the powerbi

**[8:32]** service and you select a different

**[8:34]** language not all of these are available

**[8:36]** so for example I was testing out adding

**[8:38]** Filipino which is going to be or would

**[8:40]** have been an interesting view to see

**[8:42]** however when you go to the di