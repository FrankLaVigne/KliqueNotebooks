# Video Script: 2B · Configure the LLM Gateway with Simple Setup

Nov 24, 2026 · @Frank

## Before you record

Runs about seven minutes at a normal pace. Screen cues are in *italics*; everything else is narration. Bracketed values are what your deployment shows, so fill them in after a dry run.

- [ ] Run the whole notebook once off camera, including the 2B.5 burst. Then wait at least a minute before recording, so Haiku's rate-limit window has reset. If it hasn't, the 2B.5 cell stops with "Haiku isn't serving yet."
- [ ] Use a test workspace or a profile no one else depends on. The burst uses up the profile's shared rate limit.
- [ ] Put `KLIQUE_GATEWAY_TOKEN` in `.env` and leave `simpleKey` empty on camera, so no token ever appears on screen.
- [ ] Keep off screen: the Anthropic API key field, the gateway token, and unrelated rows or identifiers in AI Usage.
- [ ] Note the values to fill in: request time, total tokens, the 2B.5 split, and the first fallback request number.

Reference values from the Nov 20 run: one request served by `claude-haiku` with 59 of 60 left and 61 total tokens; the burst split 58 Haiku / 12 Sonnet, first fallback at #59.

## Cold open and intro

*Opening animation.*

In the last notebook, you called a gateway profile that someone else built. In this one, you build your own with a wizard, and then you push it past its rate limit on purpose to watch it fall back to a second model.

*Notebook 2B, title cell.*

This is notebook 2B: Configure the LLM Gateway with Simple Setup. Simple Setup is a wizard in the Klique WebApp. You pick a preset, and it creates a profile and the routing configuration behind it, so you don't configure the upstream models and routing objects by hand.

*Highlight "What to look for."*

By the end you'll have a new profile, one chat completion through it, a burst of requests that overflows from Claude Haiku to Claude Sonnet, and all of it showing up in AI Usage.

## Part 1: Create a profile from a preset

*Scroll to "Before you start."*

You need a Klique workspace with the LLM Gateway and Simple Setup enabled, permission to configure it or an administrator who can help, and Python 3 with requests installed. Use a test workspace, or at least a separate profile. Don't change a shared production profile for this exercise.

*WebApp: Control → AI Resources → LLM Gateway.*

In the WebApp, go to Control, then AI Resources, then LLM Gateway. Next to "Resources, routing & profiles," click Simple Setup.

*Preset list. Select Rate limit fallback.*

The wizard offers a set of presets. I'm choosing Rate limit fallback. It sends requests to Claude Haiku first, and when Haiku's gateway rate limit is used up, it overflows to Sonnet. I'm naming the profile `rate-limit-fallback`. These are real provider models, so usage may incur charges.

*Hover the other presets; don't select.*

The others route on different signals. Quality first sends everything to Claude Opus. Cost first sends tool-using requests to Sonnet and everything else to Haiku. Long context, Vision, and Coding route on prompt length, images, and recognized coding agents. Whatever you pick, you can edit the configuration afterward.

*AI resource configuration. Cut or blur before the key field is filled.*

Next is AI resource configuration. If the wizard asks for an Anthropic API key, enter it here. If the resources it needs already exist, it tells you no key is needed. Either way, the provider key stays in the WebApp. It never goes in the notebook.

*Finish. Back on the LLM Gateway page; point at each new object.*

Finish the wizard and look at what it made: a profile, a routed resource, and the upstream resources behind it, one for Haiku and one for Sonnet. Those are the objects you would otherwise create one at a time.

*My Setup → Profile → Your AI Endpoints.*

Now check what callers see. Go to My Setup, then Profile, then Your AI Endpoints. Find the new profile and its model alias. Simple Setup presets use the alias `auto`.

The alias is what goes in the model field of your request. Not the profile name, not the routed resource name, and not the upstream model.

## Part 2: Enter the endpoint, token, and profile

*Notebook: 2B.2, the settings cell.*

Back in the notebook, the settings cell has three values.

*Type `endpoint`.*

`endpoint` is the shared gateway URL from 02a, the one that ends in `/llm`. Just the base URL; the notebook adds `/v1/chat/completions` for you.

*Leave `simpleKey` empty.*

`simpleKey` is for your AI Application Gateway token, the same one from Section 1. Not the Anthropic key. I'm leaving it empty, so the notebook falls back to `KLIQUE_GATEWAY_TOKEN` in my `.env` file, and only then to a masked prompt. You can paste a token here to keep a demo short, but then anyone who sees the notebook can use it.

*Point at `profile`.*

`profile` is the exact name Simple Setup created, `rate-limit-fallback`.

*Scroll to "Build the request settings." Run the import cell and the settings cell.*

The next cell builds what the request needs. The chat URL, the alias `auto`, and the profile, which goes in the `X-ClearML-Profile` header. The shared URL serves every profile, so that header is how the gateway knows which one you mean.

*2B.3. Run the cell. Output: "Gateway token loaded (not shown)."*

This cell checks that you have an HTTPS chat completions URL and an alias, loads the token, and confirms without printing it.

## Part 3: Send one chat request

*2B.4. Highlight the JSON body.*

Now the request. It's a standard OpenAI-compatible chat completion: a bearer token, the profile header, the alias in the model field, one user message, and a cap of 256 output tokens. The prompt is "Explain an LLM gateway in one sentence."

*Run the cell. Hold on the output.*

You get seven lines back: the request time in UTC, the alias you asked for, the model the response reports, the resource that served it, how much rate limit is left, total tokens, and the reply.

*Highlight "Requested alias" and "Reported model."*

Notice these two match. I asked for `auto`, and the response's model field just says `auto` back. That field doesn't tell you which model answered.

*Highlight "Served by resource" and "Rate limit left."*

This line does. It comes from the gateway's `X-ClearML-Resource` header: [claude-haiku]. And the rate-limit headers say [59] of [60] requests are left in this window. Remember that 60. It's the limit we're about to go over.

*Highlight "Request time (UTC)" and "Total tokens."*

Keep the time and the token count in view. You'll need them in AI Usage.

*Scroll to the error handling.*

One design note. If the request fails, this cell prints only the HTTP status. No headers, no credentials, no raw upstream error text. That's deliberate, so nothing sensitive lands in your notebook output. The troubleshooting table at the bottom maps each status to what to check.

## Part 4: Trigger the fallback

*2B.5. Scroll through the intro and the "Before you run it" list.*

One request shows the normal path: Haiku answers. To see Rate limit fallback do its job, we go over Haiku's limit on purpose.

The next cell sends a burst of 70 tiny requests, 10 at a time, a little over the limit of 60. Each asks for at most 5 output tokens, so the cost is small. But the limit is shared by everyone using this profile, so don't run this against a profile other people depend on.

*Highlight the probe request in the code.*

Before the burst, the cell sends one check request. If Haiku is still used up from an earlier run, the cell stops and tells you how long to wait, instead of spending the whole burst on Sonnet.

*Run the cell. Hold on the output.*

[Haiku has capacity: 58 of 60 left.] Then the burst. Seventy requests, all HTTP 200. [58] went to Claude Haiku, and [12] to Claude Sonnet. The first one served by the fallback was number [59].

*Highlight the two rows.*

That's the fallback. The caller never saw an error. It kept sending the same alias, and once Haiku's limit was used up, the gateway moved the overflow to the next resource. Requests run in parallel, so your split and that first fallback number can be off by a request or two.

*Scroll to "Read the result."*

If yours didn't fall back, the notes under the cell cover why. Usually the burst was smaller than the limit, or the window reset partway through. An HTTP 429 means Sonnet ran out too, or the profile has no fallback configured.

## Part 5: Verify in AI Usage

*WebApp: Overview → AI Usage. Filter or crop to hide unrelated rows.*

A reply in a notebook proves the call worked. It doesn't prove the gateway recorded it. So go to Overview, then AI Usage. If you don't have access, ask an administrator to check for you.

*Point at the matching row: time, user, profile or alias, tokens.*

Match the single request from Part 3 on the UTC time, your user, the profile or alias, and the token count.

*Scroll to the burst.*

And the burst shows up as a run of short requests, mostly on Haiku, with the overflow on Sonnet. Same requests, now metered and attributed to each model.

*Hold.*

Be clear about what this does and doesn't show. You've seen the profile work and the fallback work. You haven't tested budgets, or how the gateway handles an unknown alias or an unauthorized user. Limits and budgets are Section 3.

## Close

*Back to the notebook, Wrap-Up.*

So that's Simple Setup. You picked a preset, and the wizard built the profile, the routed resource, and the upstream resources. You called it with one alias and the gateway token you already had, then pushed it past Haiku's limit and watched Sonnet take the overflow. The provider key never left the WebApp.

*Scroll to the "Next" link.*

Next is 02c, Models and Routed Resources, where you compare models and route on request attributes. Follow its own setup instructions. The Rate limit fallback profile from this video doesn't give you the multi-model configuration that lab uses.

The notebook is in the KliqueNotebooks repo, linked in the description. See you in the next one.

*Closing animation.*
