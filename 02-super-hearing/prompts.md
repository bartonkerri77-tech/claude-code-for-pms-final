# 02 · Super Hearing: prompts

**Context:** You joined Rook two weeks ago as PM on Dispatch.
Release 4.2 shipped on 12 August, just before you arrived, and
landed badly. Last session you built a context file and met the
company.

You still do not know what actually went wrong.

At the end of this session, type `wrap up`. Claude Code saves the
prompts you wrote yourself and, below, your main findings from what you
read in the qualitative data: the interviews, the tickets and the
comparison of the two. It then saves your work to GitHub.

---

### 1.

where do we have information about customer interviews?

### 2.

yes, how many interviews were there

### 3.

Add additional detail on what each person says

### 4.

Do we have any other data to pull from? What about data about whey we built 4.2 in the first place.

### 5.

No, I want to start with the interviews. Use the rook-wiki connector. Open the Customer interviews database with search_wiki, then read_database, and read_page for each interview. To better interpret the results, interview me on how to synthesize the data

### 6.

In this scenario define handlers and responders?

### 7.

This seems to be too much summary for example what did Kip mean about all the way to one side?

### 8.

are all of the interviews from the handler or are their ones directly from the responder?

### 9.

For each interview I want more detail like was in the above for Kip

### 10.

can you organize this into a table now

### 11.

Group the statements into specific categories like "Gone before..." Add counts

### 12.

Add some special formatting that groups things further into 4.2 feedback vs. design

### 13.

show this as an artifact

### 14.

Add priority Add severity

### 15.

Based on the interviews, the trouble with 4.2 is ___ what?

### 16.

Add that to the artifact, along with an executive summary

### 17.

Now I want to look at another data source. Before I do should i commit any of this interview syntesis to claude.md file

### 18.

Now let's Use the rook-database connector. Call describe_table on support_tickets, then run_query.

### 19.

Start to group the content with severity, priority, and pre 4.2 launch. Is there any more earlier data?

### 20.

what more do you know about the seasonality that might impact the surge in tickets

### 21.

let's go deeper. group all of the ticket data into tables like the interview synthesis artifact

### 22.

Layer in responder information to these tickets and a little more detail on what happened

### 23.

Yes ping the per responder queries

### 24.

What trends and timelines does this data show?

### 25.

Yes, I am module two, so make sure you commit to the correct folder

### 26.

show me a bar graph visualization of time

### 27.

Show me another visualization of who filed what and when

### 28.

I don't understand the table header "Pings a week before to after"

### 29.

If we were going back to looking at just the interview data vs the interview + support tickets data, how would the narrative change?

summarize in 3-4 sentences max

### 30.

Can you add the data points to that summary and add it to the Ticket Synthesis.

### 31.

Create a visualization of pings data

### 32.

Combine pings synthesis into ticket synthesis so i only have one artifact

### 33.

Layer in turned down call into the ping analysis

### 34.

Layer in location analysis with proximity details

### 35.

Put together a one-pager strategy doc. Within the one pager, let's keep things succinct, no more than 3 sentences per section

Sections:

1. Problem, current situation
2. How we know + Supporting Data
3. What we want to do about it (stack rank hypothesis)
4. Gaps in our Understanding
5. Next steps

### 36.

Before you write, interview me until you are confident

### 37.

Add header formatting, color coding, and chart visualization to the strategy one pager

### 38.

Add table to Next Steps

### 39.

Organize the third section as Bets grouped as unique tiles

### 40.

I like visualization like this
instead of the bar charts

### 41.

create a 45s hype video from this

### 42.

Add sound

### 43.

I can't hear the sound track

### 44.

If I needed to put together a 2 sentence pitch on what the data is telling us (interview, support tickets, pings), what could I say. What could we be able to glean from it?

### 45.

Reframe this as an understanding of two things

1. the change the users are feeling
2. the root of the issue


Add this to the one pager

---

## What I found

**Lab A, the interviews:** Based on the interviews, the trouble with 4.2 is callouts moving on before the responder can answer (3 of 4 handlers) and some responders' phones going quiet (2 of 4).

**Lab B, the tickets:** Based on the tickets, here is what we found: two complaints that did not exist before 12 August, callouts gone before responders can answer (15 tickets) and phones going quiet (32 tickets), with ticket volume about 3.6 times higher and the quiet-phone tickets coming from four handlers and naming only two of the four responders who lost pings (Farlight, The Undertow).

**Lab C, both piles:** The trouble with 4.2 is two different problems with different shapes: lost callouts that many handlers report, and quiet phones that the interviews could only hint at and the tickets and pings together showed were concentrated in four responders, with the cause still to be found.
