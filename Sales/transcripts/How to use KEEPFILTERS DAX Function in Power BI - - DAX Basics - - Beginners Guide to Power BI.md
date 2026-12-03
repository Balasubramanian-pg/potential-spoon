# How to use KEEPFILTERS DAX Function in Power BI // DAX Basics // Beginners Guide to Power BI

Video ID: M-a7sgpHaFE
Source: https://www.youtube.com/watch?v=M-a7sgpHaFE

---

**[0:00]** in this video I want to show you how you

**[0:01]** can use the keep filters Dax function in

**[0:05]** your par airports we're going to go

**[0:06]** through what it is and how you can use

**[0:08]** this to modify the results of your

**[0:11]** calculate function all of that and more

**[0:14]** so without further Ado let's get

**[0:18]** started hi my name is fernan and welcome

**[0:22]** to the solutions abroad YouTube channel

**[0:24]** where we cover tips tricks and best

**[0:26]** practices when working with powerbi I

**[0:28]** upload new videos every week so make

**[0:30]** sure you hit that subscribe button and

**[0:31]** the bell icon to get notified when a new

**[0:33]** one is out so key filters is a function

**[0:36]** in parbi that lets you modify the

**[0:38]** results of your calculate function so as

**[0:41]** I mentioned it's typically a function

**[0:43]** that you use in combination with the

**[0:45]** calculate or the calculate table

**[0:47]** function so keep filters is a function

**[0:49]** that you'd use if you want to add

**[0:52]** filters on top of any existing filters

**[0:56]** on the data that you're showing instead

**[0:58]** of overwriting them which which is what

**[1:00]** the calculate does and that sentence I

**[1:03]** understand can be a little bit difficult

**[1:04]** to understand it might sound gibberish

**[1:05]** to you without an example so let me go

**[1:08]** through an example of what it does so

**[1:11]** here we are going to use the north wind

**[1:13]** Traders data set which is the data set

**[1:15]** that we're typically using for these

**[1:17]** kind of demos so at the moment we have

**[1:19]** some charts here showing the total sales

**[1:22]** across different categories and across

**[1:24]** different months but we're going to go

**[1:26]** um even simpler here so we're going to

**[1:27]** go to page two here and I'm going to

**[1:29]** bring in category name and my measure

**[1:33]** here that I've created sales which is

**[1:35]** essentially just a calculation of the

**[1:38]** the sales by multiplying unit pricing

**[1:40]** quantity in our order details table so

**[1:43]** first of all very easy right so looking

**[1:45]** at this table by itself what it does is

**[1:47]** you have a measure that calculates all

**[1:50]** of the sales by multiplying the unit

**[1:53]** price and the quantity on a row by row

**[1:55]** basis and what it gives us is the 1.3

**[1:58]** million here here however in this table

**[2:01]** because we added the category name as a

**[2:04]** column what we've added is we've added a

**[2:06]** filter on this measure to say that okay

**[2:09]** now I want you to for each row just give

**[2:12]** me the sales for that context for that

**[2:15]** category that we've added so for each

**[2:17]** row there is a filter being applied to

**[2:20]** the measure saying okay give me sales

**[2:22]** where the category name is equals to

**[2:25]** beverages so on and so on hopefully you

**[2:28]** understand that but if you don't the

**[2:30]** relationship is what drives this

**[2:32]** understanding or this relationship

**[2:34]** between the order details table and the

**[2:37]** categories table

**[2:38]** so it's fairly basic here so you have

**[2:41]** your categories connecting to the

**[2:43]** products and then connecting to the

**[2:44]** order details so that's why we can use

**[2:46]** the category name as a filter context to

**[2:49]** our order details table because of this

**[2:51]** relationship so adding this category

**[2:54]** here on the table adds a separate filter

**[2:57]** on top of the sales men measure that

**[3:00]** we've just created so now let's do

**[3:01]** something different let's create another

**[3:04]** measure but instead of getting the just

**[3:07]** the sales we'll reuse the sales but

**[3:09]** instead we want to get the total sales

**[3:12]** for just the beverages category so to do

**[3:15]** that is pretty simple we're going to

**[3:16]** create a new measure here going to call

**[3:19]** it sales beverages right then we're

**[3:21]** going to wrap it with calculate so we're

**[3:23]** going to use sales as our expression and

**[3:26]** on the filter context we're just going

**[3:27]** to say if the category name

**[3:30]** name is

**[3:34]** beverages so if I drag this table or

**[3:37]** this measure into the table you'll see

**[3:39]** where the difference lies what it does

**[3:41]** is if you pay attention to the total at

**[3:42]** the bottom here it gives you the right

**[3:44]** value which is beverages so total sales

**[3:47]** for beverages is £

**[3:49]** 286,000 which is exactly what you would

**[3:52]** expect however the interesting thing

**[3:55]** that happens is that on every single Row

**[3:58]** in this table it's it's the same it's

**[4:00]** giving us the same value for the

**[4:02]** Beverages and that's because the

**[4:03]** calculate filter here that we've added

**[4:06]** in our measure overrides what is the

**[4:09]** applied filter onto this table so

**[4:13]** instead of saying okay give me beverages

**[4:16]** here on the beverages line it does but

**[4:19]** when it gets to the second line where it

**[4:20]** looks at condiments so although there is

**[4:22]** a condiments filter here it ignores that

**[4:25]** and instead just looks at all of the

**[4:28]** sales and it just adds the filter for

**[4:30]** beverages so which is why you get this

**[4:32]** repeated value it ignores the already

**[4:34]** applied filters on that measure and

**[4:36]** instead just takes the filter context in

**[4:39]** the calculate if you have a scenario in

**[4:41]** which you want to use or keep the

**[4:44]** filters applied to your measures while

**[4:46]** at the same time adding another filter

**[4:49]** on top of it this is the perfect use

**[4:51]** case scenario for the keep filters

**[4:53]** function so let's see what the

**[4:55]** documentation says about the keep

**[4:56]** filters function so here we have a very

**[4:59]** short description here which is just

**[5:01]** saying that how it applies or changes

**[5:03]** how the filters are applied when you use

**[5:05]** it with a calculate or calculate table

**[5:07]** function there are some remarks here but

**[5:11]** if I'm being honest with you this didn't

**[5:13]** really help me understand what key

**[5:15]** filters function is U so I had to search

**[5:18]** on Google but I hope that my video is

**[5:21]** going to give you a little bit more

**[5:23]** understanding on what it is and kind of

**[5:25]** how it works right so instead of looking

**[5:27]** at this I want to show you how how you

**[5:30]** would use it here and how it differs so

**[5:33]** let's create a new measure here we're

**[5:36]** going to say

**[5:37]** sales keep

**[5:40]** filters

**[5:42]** beverages we're going to use the same

**[5:44]** syntax calculate sales now instead of

**[5:48]** just adding the beverages filter we're

**[5:50]** going to wrap it with the keep filters

**[5:52]** function so category

**[5:56]** name beverages something like this

**[6:00]** if you drag it in you will see where the

**[6:02]** difference lies so the total still shows

**[6:05]** the right total however the difference

**[6:07]** is that on the row by row basis on this

**[6:10]** table it now understands that not all of

**[6:13]** the rows are beverages so it understands

**[6:16]** that the beverages is not condiments so

**[6:20]** that is blank the only place where it

**[6:22]** shows up is in the beverages row where

**[6:26]** it's already got the same filter applied

**[6:28]** so it gives you that so total which is

**[6:30]** what You' normally expect so you're

**[6:31]** probably thinking to yourself well why

**[6:33]** does it matter then if the total value

**[6:36]** that I get is the same as what you would

**[6:38]** normally expect so like when would I or

**[6:41]** when is the right scenario in which this

**[6:44]** might be appropriate and uh maybe I can

**[6:46]** show you in an example so that you can

**[6:48]** understand where maybe this will be a

**[6:51]** powerful place to use so at the moment

**[6:54]** we have the category name the sales the

**[6:57]** sales Beverages and the key filters

**[6:59]** version of it in the same table here the

**[7:01]** totals are correct which is fine but the

**[7:04]** only kind of unpredictable one is the

**[7:06]** sales beverages here with the calculate

**[7:08]** function where it doesn't have the

**[7:10]** filter the keepy filter filter context

**[7:13]** so let's do something else here so let's

**[7:15]** add the product name as another filter

**[7:19]** uh external filter on this table here so

**[7:22]** now you can see it's returning us

**[7:24]** something a little bit interesting uh

**[7:27]** with some interesting results is what I

**[7:29]** meant to say

**[7:30]** so first of all you will see that

**[7:33]** obviously we have some sales here we

**[7:35]** have some combinations here that doesn't

**[7:38]** exist in our in our database so

**[7:40]** condiments can't be chai but it's still

**[7:43]** showing us value But Why Chai is is not

**[7:45]** a condiments as far as I know and it

**[7:49]** becomes a little bit more clear if you

**[7:52]** sort this by just the ones that has

**[7:54]** values in them so as you can see this is

**[7:56]** what's happening so it's trying to

**[7:58]** generate the value on each of the row of

**[8:02]** that context that you've applied so

**[8:04]** you've applied a a category in a product

**[8:07]** but because it doesn't and know

**[8:08]** overrides what that value is it doesn't

**[8:11]** respect what the external filter is it

**[8:14]** just gives you the value of the

**[8:16]** beverages for that group even though

**[8:18]** it's not appropriate it's not correct

**[8:20]** value so in this sense it gives you the

**[8:23]** same total but the road filter context

**[8:27]** is completely ignored by just using the

**[8:29]** calculate function whereas if you look

**[8:31]** at the keep filters function you'll see

**[8:34]** that it understands that it needs to

**[8:36]** only apply the the total or the sum of

**[8:39]** sales across all the products that are

**[8:42]** in the beverages category it understands

**[8:45]** the row filter context so it adds the

**[8:48]** filter barriers on top of it and that's

**[8:50]** the only value that it shows which is

**[8:52]** what you would expect so if you use

**[8:54]** calculate a lot this function or this

**[8:57]** kind of pattern might look very very

**[8:59]** familiar to you and if you use powerbi

**[9:01]** and Dax for a little while now you might

**[9:04]** find this pattern Vaguely Familiar and

**[9:06]** that's because it works very similarly

**[9:09]** with the filter function which

**[9:11]** essentially does the same thing so you

**[9:13]** add the filter function instead of just

**[9:15]** saying the the filter that you want to

**[9:17]** use in the calculate function and it

**[9:19]** will basically do just this so you might

**[9:24]** have a question of what is the

**[9:26]** difference between keep filters and the

**[9:28]** filter function

**[9:29]** and after some research I don't think

**[9:32]** that there is a difference in them at

**[9:35]** least in a practical sense so sure I've

**[9:37]** seen some blogs talking about maybe some

**[9:41]** performance or some best practices

**[9:42]** issues of using keep filters and how

**[9:45]** it's better than the filter function but

**[9:47]** at the end of the day if you are using

**[9:49]** it for general practice and you don't

**[9:51]** have such a large model where the

**[9:53]** performance is you know is going to be

**[9:55]** significant keep filters or the filter

**[9:57]** function will always return return the

**[9:59]** same result and that's really it for

**[10:01]** this video I hope you now understand

**[10:03]** what the key filters function is and how

**[10:06]** you can use this to change the behavior

**[10:08]** of your calculate functions in your

**[10:10]** measures thanks for watching as usual

**[10:13]** give this video a like if you found it

**[10:14]** useful give it a dislike if you didn't

**[10:16]** so not to do better for next time ask

**[10:18]** your questions in the comment section

**[10:19]** box below so I can help you and you can

**[10:21]** help others if you like this video we

**[10:23]** have a patreon page where you can

**[10:24]** support the channel and get exclusive

**[10:26]** perks like Early Access demo files andit

**[10:29]** at the end of these videos thanks again

**[10:30]** for watching and see you in the next one

**[10:32]** bye-bye