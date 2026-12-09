# Video Script: 12A · Running Codex

Dec 9, 2026 · @Frank

## Before you record

Runs about seven minutes at a normal pace, once the waits on Codex are cut. Screen cues are in *italics*; everything else is narration. Bracketed values are what your deployment shows, so fill them in after a dry run.

- [ ] Run the whole notebook once off camera. Codex's wording, its approval prompts, and the exact diff vary by version and by run, so note what yours does and narrate what's on screen, not what's in this script.
- [ ] Launch with an approved LLM Gateway Profile. Don't select "I already have an API key in my Vault" or "Force direct OpenAI Service access." If Codex asks you to sign in on camera, stop and relaunch; don't add a personal credential.
- [ ] Have the two prompts from 12A.3 and 12A.4 ready to paste.
- [ ] Stay in one terminal from 12A.2 onward. The sample project is in a `mktemp` directory, and a new terminal won't know where it is.
- [ ] Bump the terminal font size. Most of this video is terminal text.
- [ ] Keep off screen: keys or tokens of any kind, other people's instances, and unrelated rows in App Insights or AI Usage.
- [ ] App Insights can lag behind the prompts. Leave a pause before Part 6, or record it as a separate take.
- [ ] Note the values to fill in: the three version strings, the profile name, the test counts before and after, and what App Insights showed.

## Cold open and intro

*Opening animation.*

A coding agent is easy to start and easy to over-trust. In this notebook, you run OpenAI's Codex CLI as a managed Klique app, have it make one small change, and then check that change yourself instead of taking its word for it.

*Notebook 12A, title cell.*

This is notebook 12A: Running Codex. Klique's Codex app gives you a browser-based VS Code session with the Codex CLI already installed and routed through the LLM Gateway. There's nothing to install, and no personal OpenAI key.

*Highlight "You will."*

The plan is four steps. Create a tiny throwaway Python project. Ask Codex to explain it without touching anything. Ask it to fix one edge case. Then verify the result with a test run and a Git diff. The notebook doesn't execute anything itself; every command runs in the remote terminal.

## Part 1: Launch the Codex app

*WebApp: Develop → Launch an app. Search "Codex," select the card.*

In Klique, go to Develop, then Launch an app, search for Codex, and select the card.

*Codex launch dialog, whole form in view.*

This is the launch form for the Codex app. It starts a remote VS Code session with OpenAI's Codex CLI, a coding agent you run from the terminal, already configured and ready as soon as the session starts.

*Point at the sliders icon, top left.*

The form opens in Simple mode, so you only see the common fields. The rest are hidden and use their defaults. This sliders icon shows or hides the advanced ones.

*Point at the three-dot menu, top right.*

The three-dot menu is for administrators. It can import a configuration, export one as JSON, or show the form spec.

*Session Name field.*

Session Name is what appears in the instance list. Leave it blank and one is generated for you.

*Compute Resource field.*

Compute Resource is the queue. The Klique Orchestrator serving that queue sets up the remote environment.

*Model section. Point at each option as you name it.*

Then Model, where you pick one approach. "I already have an API key in my Vault" calls OpenAI directly, using an OPENAI_API_KEY stored in your User Vault. If the key isn't there, the session fails at launch. "Force direct OpenAI Service access" also calls OpenAI directly, bypassing the LLM Gateway, with a key you enter in the OpenAI API Key field. And Profile routes Codex's model calls through an LLM Gateway Profile, using that Profile's default model. Profile is required unless you choose one of the direct options.

*Select the Profile. Hold.*

The gateway is the default, and it's what I'm using: [profile name]. Token usage is metered and shows in the instance dashboard. Through the gateway it also appears in the AI Usage Dashboard, and admins can enforce wallet budgets and rate limits.

*Click Launch. Cut to the instance dashboard: session ID and the Open Codex link.*

Click Launch. The instance dashboard shows the session ID and a link that opens VS Code with Codex ready to use.

So: name the session, pick a queue, choose how Codex reaches its model, and launch.

*Select Open Codex. Remote VS Code opens. Open a terminal. Point at the remote indicator.*

Open a terminal, and check that you're in the remote session, not on your own machine.

*Run `codex --version`, `git --version`, `python3 --version`.*

Three quick checks. Codex is [version], Git is [version], Python is [version]. All three are there, and I haven't logged in to anything. Leave the sandbox and approval settings as they are.

## Part 2: Create the sample project

*Scroll to 12A.2. Copy the block. Paste into the terminal.*

Now the sample project. This block creates a fresh temporary directory, so it isn't inside any repository you care about.

*Highlight `labels.py` in the pasted block.*

It writes two files. `labels.py` has one function, `display_labels`, which trims each string and title-cases it.

*Highlight `test_labels.py`.*

And `test_labels.py` has one test for it. Notice the expected value: "AI operations" becomes "Ai Operations," with a lowercase i. That's what title-casing does, and the test locks it in. We're not fixing that today, and Codex shouldn't either.

*Run. Hold on the output.*

[Ran 1 test, OK.] The block commits both files with a throwaway identity, and `git status --short` prints nothing. One passing test and a clean working tree. That clean tree matters later: anything Codex changes will show up in the diff.

## Part 3: Ask Codex to inspect before editing

*Type `codex`. Wait for the prompt.*

Start Codex in this directory. No sign-in screen, because the managed app is already pointed at the gateway profile.

*Paste the 12A.3 prompt. Highlight "Do not edit files."*

The first prompt is read-only on purpose. I'm asking it to read both files, explain what `display_labels` does, and tell me what happens for a list with one real label, an empty string, and a string that's only spaces. And I'm telling it what not to do: no edits, no network, no Klique platform tools.

*Send. If Codex asks to run a read-only command, approve it. Hold on the answer.*

[Codex reads the two files and explains the function.] The part I'm looking for is here. The blank inputs come back as empty strings in the output. So you'd get "Data Platform," followed by two empty labels. That's the edge case.

*Hold.*

If Codex had proposed a write on this turn, I'd decline it. Understanding first, changes second.

## Part 4: Ask for one small change

*Paste the 12A.4 prompt. Highlight the constraints as you read them.*

Same session, second prompt. Skip empty and whitespace-only strings. Keep the order, the trimming, and the existing title-case behavior. Add a regression test with a mix of blank and nonblank values. Edit only these two files, run the tests, and summarize. And again the limits: no installing dependencies, no platform tools, no network calls, no commit, no push.

*Send. Approval prompts appear. Read each one on camera before approving.*

Codex asks before it [edits files / runs the test command]. Read each request before you approve it. This one stays inside the sample directory, so I'm allowing it.

*Hold on Codex's summary.*

[Codex reports that it changed `labels.py`, added a test, and that the tests pass.] That's its account of what happened. Next, I check it myself.

## Part 5: Verify the result yourself

*Exit Codex. Same terminal, same directory.*

Exit Codex. You're back in the shell, still in the sample directory.

*Run `git status --short`.*

Git status shows two modified files, `labels.py` and `test_labels.py`, and nothing else. That's the scope I asked for.

*Run `git diff --check`.*

`git diff --check` prints nothing, so there are no whitespace errors.

*Run `git diff -- labels.py test_labels.py`. Scroll slowly.*

Now the diff. In `labels.py`, [the comprehension now skips values that are empty after stripping]. In `test_labels.py`, the original test is untouched, and there's a new one that [passes a mix of blank and nonblank strings and expects only the nonblank labels back].

*Run `python3 -B -m unittest -v`.*

And the tests, run by me this time. [Ran 2 tests, OK.]

*Hold.*

If either file had unrelated edits, I'd go back into Codex, ask it to narrow the change, and rerun these four commands. There's no commit and no push. Keeping the change is my decision, and for this exercise there's nothing to keep.

## Part 6: Check usage and stop

*WebApp: instance dashboard → App Insights. Crop to your instance.*

Last step. Back on the instance dashboard, open App Insights. [There are the LLM requests from the two prompts, with input and output tokens.] The app reports usage to its parent task through a metering proxy, and because this ran through the LLM Gateway, it can also show up in the AI Usage dashboard.

*Hold on the chart.*

If a point is missing, don't read that as zero usage. Check the console log, and check which profile you selected. Write down the profile name and whether you saw usage.

*Instance dashboard → Stop.*

Then stop your instance. The sample project is in a temporary directory, so don't expect it to be there in a later session.

## Close

*Back to the notebook, 12A.5 "Done."*

So that's Codex as a managed app. You launched it against a gateway profile with no key of your own, had it explain the code before changing it, asked for one scoped fix, and confirmed that fix with Git and the test suite. Then you saw the requests metered in App Insights.

*Scroll to the "Next" link.*

Next is 13A, Running OpenCode, a second managed coding client with the same prompt, verify, and inspect-usage pattern.

The notebook is in the KliqueNotebooks repo, linked in the description. See you in the next one.

*Closing animation.*
