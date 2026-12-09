# Video Script: 13A · Running OpenCode on Klique

Dec 9, 2026 · @Frank

## Before you record

Runs about five minutes at a normal pace, once the wait on OpenCode is cut. Screen cues are in *italics*; everything else is narration. Bracketed values are what your deployment shows, so fill them in after a dry run.

- [ ] This script uses the prime-numbers sample, not the `slug.py` exercise that notebook sections 13A.2 to 13A.4 currently describe. Update the notebook before publishing, or viewers following along will see different steps.
- [ ] Run the sample once off camera. The reference run took about a minute and a half in Build mode; plan to cut that wait.
- [ ] The generated code varies from run to run. The bracketed walkthrough in Part 3 matches the reference run, so narrate what's on screen if yours differs.
- [ ] Start from a workspace with no `find_primes.py` in it, so the file on camera is the one OpenCode just wrote.
- [ ] Launch with an approved LLM Gateway profile, direct OpenCode service access off, and no direct API key. Leave "Update OpenCode at Session Start" off.
- [ ] Bump the terminal font size. The list of primes wraps across several lines and needs to be readable.
- [ ] Keep off screen: keys or tokens of any kind, other people's instances, and unrelated rows in App Insights or AI Usage. The OpenCode side panel shows session cost and model; decide whether you want it in frame.
- [ ] App Insights can lag behind the prompt. Leave a pause before Part 5, or record it as a separate take.
- [ ] Note the values to fill in: the OpenCode version, the profile name, the model shown in the session, and what App Insights showed.

Reference values from the sample run: prompt "make a python script that finds prime numbers under 1000"; OpenCode wrote `find_primes.py` in `/root/workspace`, ran it, and reported 168 primes, ending at 997; Build mode, 1m 30s.

## Cold open and intro

*Opening animation.*

In the last notebook you ran Codex as a managed app. This one is OpenCode, an open-source coding agent, run the same way. You give it one sentence, it writes a script and runs it, and then you check the result yourself.

*Notebook 13A, title cell.*

This is notebook 13A: Running OpenCode on Klique. OpenCode is an agent, not a model. Klique runs its CLI inside a remote VS Code session, and the LLM Gateway profile you pick decides which model it talks to. You don't need a provider key or a model deployment of your own.

*Highlight "Purpose."*

Three things in this video. Launch the app, have OpenCode write and run a small Python script, and find that session's usage on the instance dashboard.

## Part 1: Launch the managed app

*WebApp: Develop → OpenCode. Open the launch form.*

In Klique, open Develop and find OpenCode. If your workspace uses the Apps catalog, it's under Agentic-AI.

*Launch form: queue, project, session name.*

Choose an approved queue and project, and give the session a name you'll recognize. I'm using `opencode-first-run`.

*Model section: Profile. Point at the direct-access toggle and the update toggle.*

Under Model, choose the approved profile. I'm using [profile name]. Leave direct OpenCode service access off and the API key empty, so requests go through the gateway. And leave Update OpenCode at Session Start off, so you get the version that ships with the app.

*Workspace restore empty. Glance at idle shutdown and sharing. Launch.*

Leave workspace restore empty for a fresh session, check the idle shutdown and sharing settings, and launch. Your form may label some of these differently.

*Cut to ready. Instance dashboard → Open OpenCode.*

When the instance is ready, select Open OpenCode on its dashboard. That opens remote VS Code.

## Part 2: Start OpenCode

*Remote VS Code. Open a terminal. Run `opencode --version`.*

Open a terminal in the remote editor and check the CLI. OpenCode is [version], already installed.

*Run `pwd`, then `ls`.*

I'm in the session's workspace folder, [`/root/workspace`], and there's no primes script here yet.

*Run `opencode`. Wait for the prompt. Point at the mode indicator.*

Start OpenCode. It comes up with the model from the profile, [model name], so there's nothing to connect. This version has a Plan mode and a Build mode. I'm in Build, because I want it to write a file.

## Part 3: One prompt

*Type the prompt slowly enough to read.*

The prompt is one line: make a Python script that finds prime numbers under 1000.

*Send. Cut the wait. Hold on "Wrote find_primes.py."*

OpenCode writes a file called `find_primes.py` and shows it to me.

*Scroll the code. Highlight `is_prime`.*

[There's an `is_prime` function. It rules out anything below 2, handles 2 and the even numbers, then tries odd divisors up to the square root.]

*Highlight the last three lines.*

[Then it builds the list for everything under 1000 and prints the count and the list.]

*Hold on the "Now run it" step and the command.*

I asked for a script, and OpenCode also ran it. Here's the command, in the workspace folder. [In this session it ran without asking. If yours asks for permission, read the command before you allow it.]

*Hold on the output.*

Found 168 prime numbers under 1000, from 2 up to 997. And OpenCode's summary says the same thing.

## Part 4: Verify it yourself

*Exit OpenCode. Same terminal.*

That's the agent's account. Now I check it. Exit OpenCode, back to the shell.

*Run `ls`.*

One new file, `find_primes.py`. Nothing else was added.

*Run `cat find_primes.py`. Or open it in the editor.*

Read the file. It's the same code OpenCode showed me, and it's short enough to follow line by line. No imports, no network calls, no file writes.

*Run `python3 find_primes.py`. Hold on the output.*

Run it myself. 168 primes, ending at 997. That count is the known number of primes below 1000, so the output is right, and I didn't have to take the agent's word for it.

*Hold.*

This was a new file, so the check is reading it and running it. When an agent changes existing code in a Git repository, the diff is where you look.

## Part 5: Check usage and stop

*WebApp: instance dashboard → App Insights. Crop to your instance.*

Back on the instance dashboard, open App Insights. [There are the LLM requests from that prompt, with input and output tokens.] One prompt was more than one model call: the agent wrote the file, ran it, and summarized.

*Hold on the chart.*

The instance's metering proxy reports this usage to the session, and because it went through the LLM Gateway, it's also in the AI Usage dashboard. If the charts are empty, don't read that as zero usage. Check the instance console, or ask your workspace owner.

*Instance list → Stop. Wait for stopped status.*

Then stop the instance from Klique and wait until it shows as stopped. Closing the browser tab doesn't stop it.

## Close

*Back to the notebook, title cell.*

So that's OpenCode on Klique. You launched it against a gateway profile with no provider key, gave it one sentence, and got a working script. You read the file, ran it yourself, and saw the requests metered in App Insights.

*Scroll to the README index.*

OpenCode is the last of the developer-session apps in this series. The README has the full index if you want to go back to the gateway and governance labs.

The notebook is in the KliqueNotebooks repo, linked in the description. See you in the next one.

*Closing animation.*
