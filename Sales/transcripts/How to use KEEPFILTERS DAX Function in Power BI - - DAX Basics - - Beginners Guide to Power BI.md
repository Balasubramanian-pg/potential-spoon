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

**[3:21]** going to wrap it 