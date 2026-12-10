# Video Script: 13A · Running OpenCode on Klique

Dec 10, 2026 · @Frank

## Before you record

The script follows the 12A recording beat for beat, with OpenCode in place of Codex. Screen cues are in *italics*; everything else is narration. Bracketed values are what your deployment shows, so fill them in after a dry run.

- [ ] Token counts, cost, profile name and project name are bracketed. Read them off the screen; the 12A numbers do not carry over.
- [ ] The prime counts are fixed: 168 under 1,000 ending at 997, and 303 under 2,000 ending at 1,999. Say them only if the script prints a count.
- [ ] Check off camera whether the terminal opens with OpenCode already running, as Codex did. If not, type `opencode` and drop "already running" from the line.
- [ ] Use Build mode for both prompts. Plan mode will not write the file.
- [ ] The earlier reference run took about a minute and a half for the first prompt. Plan to cut that wait.
- [ ] On Relaunch, the restore field is prefilled with the stopped session's ID. Leave it, or the new session starts empty.
- [ ] Start from a workspace with no `primes` folder, so the file on camera is the one OpenCode just wrote.
- [ ] Keep keys, other people's instances and unrelated AI Usage rows out of frame. The OpenCode side panel shows session cost and model; decide whether you want it in frame.
- [ ] The 13A notebook has the same exercise with a longer prompt, a `~/primes-demo` Git folder and an independent count check. The video uses the shorter spoken prompts, as 12A did.

## Opening

Imagine an open-source coding agent with no API key of your own that you have to manage, that you can stop and pick back up later at any time. In this video, we'll run OpenCode as a managed Klique app, have it write a small script, see what that cost in tokens, then stop the session and carry on again in a new session.

This is Notebook 13a, Running OpenCode.

OpenCode is an open-source coding agent, not a model. Klique's OpenCode app gives you a browser-based VS Code session with the OpenCode CLI already installed and routed through the LLM Gateway. There's nothing to install and no provider key of your own.

Okay, here's the plan. We're going to ask OpenCode to generate a script that finds prime numbers under 1,000, check the answers, then use the dashboard to see how many tokens that took. We'll stop the instance, restore the workspace in a new session, and then ask OpenCode to take the same script and modify it to look for prime numbers up to 2,000.

## Launch the app

*Klique web app: Apps, All apps, OpenCode card.*

From the Klique web app, I'm going to click on Apps, All apps, and I see OpenCode. I'm going to click on that card, and I'm presented with the usual dialog. For the session name, I'll say OpenCode-Primes.

*Compute Resource: default. Expand the Model section.*

For compute resource, I'm going to choose default, and I'm going to expand the Model section.

The settings here are fairly straightforward. Notice that we have the option of using an API key that I have set up in my vault. I can also force direct OpenCode service access with an API key. I'm going to leave both of those unchecked, and notice that they're unchecked by default. I'll also leave Update OpenCode at Session Start off, so we get the version that ships with the app. For the profile, I'm going to choose [rate limit fallback], and I'll click Launch.

*Cut the wait. Instance dashboard: Open OpenCode, in a new tab.*

Now that this is up and running, we'll click Open OpenCode and open it in a new tab.

## First prompt: primes up to 1,000

*Remote VS Code, terminal panel. [If OpenCode isn't already running in the terminal, type `opencode`.]*

When we open it up, we see that we have an instance of VS Code running in the browser, with a terminal that has OpenCode [already running]. It's using the model from the profile, so there's nothing to connect. [This version has a Plan mode and a Build mode. I'm in Build, because I want it to write a file.]

*Type the prompt slowly enough to read.*

So in the prompt here, I'll say: "Please make a Python script to find prime numbers up to 1,000, place it in a primes subdirectory."

*Enter. Cut the wait. Hold on the result.*

All right, I hit Enter, and as you can see, it's created the subdirectory and find_primes.py, and it's already done. So let's test it out.

*Plus sign in the terminal panel: new Bash terminal. `ls`, `cd primes`, `ls`, `python3 find_primes.py`.*

Next to the plus sign, I'm going to create a new terminal instance, this time in Bash. I'll do an ls to take a look at the directories, go into primes, and I see that my script is there. So I'll type python3 find_primes.py, hit Enter, and there we go. We have all the prime numbers up to 1,000, [168 of them, ending at 997].

*Double-click find_primes.py in the Explorer.*

I can double-click find_primes.py to take a look at the file, and this is the code that OpenCode has created for me.

## What that cost

*Instance dashboard. Hold on the token chart, then change the filter to cost.*

Let's go back to the dashboard to see our usage. We'll see that the token usage spiked when we asked that question, to about [N] tokens. We can change the filter to get an idea of how much that cost, and generating that script cost us approximately [N] cents.

*Scroll: input tokens, output tokens, requests, latency, CPU, GPU.*

Let's scroll down and see our number of input tokens, number of output tokens, and the number of requests that we made to the LLM, along with latency and other metrics regarding CPU usage. I want to point out that the queue I have this running on does not have a GPU, so that chart is going to be blank.

## Stop and relaunch

*Stop. Stop again in the confirmation dialog. Wait for Stopped.*

I'm going to stop this, and I'm going to click Stop once again in the confirmation dialog.

*Three dots, upper right: Relaunch. Keep everything the same. Relaunch.*

Now that it's stopped, let's relaunch the instance. We'll click on these three dots in the upper right corner and choose Relaunch. We'll keep everything the same, click Relaunch to confirm, and wait for it to start up.

*Cut the wait. Open OpenCode in a new tab. Show primes/find_primes.py in the Explorer.*

Now that it's up and running, we'll open it in a new tab. And once again, we see that our file is here, just the same way as we left it.

## Second prompt: extend to 2,000

*OpenCode prompt.*

So now I'm going to ask it: "Can you please extend the search to prime numbers up to 2,000?" Hit Enter.

*Cut the wait. New Bash terminal: `cd primes`, `python3 find_primes.py`.*

And it says the updated script is ready. So we'll add a new Bash session in the terminal, go to primes, and type python3 find_primes.py. And we'll see that now we go all the way up to 2,000. [That's 303 primes, ending at 1,999.]

## Total usage

*Instance dashboard, then Overview, AI Usage. Crop to your own project.*

We'll go back to the dashboard, and we'll see that we've used [N] tokens this session.

To get a better view of what our total usage is, we go to Overview, AI Usage. On the overall AI usage dashboard, we get a rough idea of how many tokens were used, [N], but that may not be just from this particular project. We can click through to see that our [project name] project, which is where this OpenCode instance is running, used about [N] tokens with about [N] invocations.

*Back to the instance. Stop. Wait for Stopped.*

We'll go back to our application and stop it.

## Close

So that's OpenCode on Klique.

You launched it using a gateway profile without providing a key, got a working script from one prompt, and ran it to see that it did indeed work. We went back and saw what it cost to run that query.

We then stopped the session, restarted the session, and picked up right back where we left off. We then made a modification to the script, and again, we saw how many tokens were used in making that modification.

Thank you for watching, and I'll see you in the next video.
