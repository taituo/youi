# youi

Concepting chats and UIs as one thing.

**Demo:** https://taituo.github.io/youi/ (`docs/index.html`: one file, no build step)

[![Watch the 48-second intro](docs/media/youi-intro-poster.jpg)](https://taituo.github.io/youi/media/youi-intro.mp4)

**[Watch the intro (48 s)](https://taituo.github.io/youi/media/youi-intro.mp4)**. It's also behind the *Intro* button in the demo. The video's source is in [`marketing/`](marketing/).

## The idea

A chat app with a sidebar like ChatGPT, Claude or Grok, where some of the threads are real UIs. Chat and portal merge into one **UI bot**: you ask, and the answer is a page.

- **Any website can be a thread.** The demo has eight kinds of site, each in its own style: a SaaS portal (Halla), city services (Kaarna), a web shop (Norrvik), an OpenStreetMap-style map (Kartta), a pizzeria (Luna), a big landing page (Aero), an official tax tool (Tax Office) and a housing co-op (Birch Row).
- **Personalized landing.** Sites are built from templates. On your first visit a site asks, like a cookie notice: *"This site uses AI to help you."* Accept it, and your agent fills the templates with your context, such as "Welcome back, Anna, your usual for four?" at the pizzeria or "Use €41,000 from your Halla invoices" at the tax office. A note at the top says **Personalized for you**: *What changed* outlines what the agent added, *Why* shows which context it used, and *Show original* returns the plain template. Say no thanks, and you get the original page.
- **More than one assistant.** Your own agent sees every thread. Each site also has its own helper that only knows that site. Both show in the bubble as avatars, and you choose which one you're talking to.
- **A helper opens each page.** Like the old Office paperclip, but quieter: one short tip with at most one action. It shrinks to its avatar when you close it.
- **Agent notes on pages.** Your agent pins small numbered notes where they matter, such as "card failed 3 times" on an invoice. You can turn them off.
- **The bubble.** Your agent lives in a small floating bubble and tracks what you click. Only the last three lines show, and older lines fade out.
- **Navigation joins.** Moving around a site stays in one thread, so the app doesn't turn into another browser full of tabs. A page where you have typed something doesn't join: it's kept as its own thread.
- **A chat can turn into a UI.** "Open as UI →" turns the chat into a UI view in the same thread, and the chat stays as a small strip on top. A page the agent makes looks like the rest of the site, but the agent knows what is on it, so clicks there go to the agent.
- **Close and look back.** Any thread except the site can be closed. Closed threads go to History, where you can reopen them. The agent bubble also keeps its full log under History.
- **Reminders come from chats, not clocks.** A reminder opens the right page with what the agent already knew filled in, and you finish it.
- **Small tools.** Send a screenshot to the agent, double-click anything to ask about it, or fold the menu into a pill.

## The core idea

**Chat + portal = UI bot.** When you ask something, the answer isn't a wall of text. It's the page, built by the agent from the site's own parts, with your question kept as a strip on top.

![Chat + portal = UI bot](docs/concept/c1-idea.png)

**How it lands.** The site opens normally and works fully without AI. AI is offered like a cookie notice: *"This site uses AI to help you."* Accept it, and the site becomes a thread next to your chats and the bot can build pages for you. Say no thanks, and nothing changes.

![How it lands](docs/concept/c2-lands.png)

**The agent-made base.** The site brings its parts: components, data and tools. The bot puts them together for what you asked, so the page looks like the site, and clicks on it go back to the bot.

![The agent-made base](docs/concept/c3-base.png)

## More sketches

| | |
|---|---|
| ![youi at a glance](docs/concept/s1-glance.png) | ![Same page, two worlds](docs/concept/s2-detect.png) |
| **At a glance.** Sites and chats are threads, the site keeps its own look, and one agent is always there. | **Same page, two worlds.** Every page opens normally. If the site offers an agent card or WebMCP tools, your helper steps in. |
| ![Your helper travels with you](docs/concept/s3-travels.png) | ![Plain, agentic, stateful](docs/concept/s4-levels.png) |
| **Your helper travels with you.** One helper in your colour on every site that supports it. Sites lend it tools; they don't send their own character. | **Plain, agentic, stateful.** Every site works, and sites that offer more work better. |
| ![Extension first, own browser later](docs/concept/s5-shape.png) | ![It peeks out, you pick the edge](docs/concept/s6-peek.png) |
| **Extension first.** A browser extension can ship now. An own browser, where threads replace tabs, can come later. | **You pick the edge.** On an agentic site the helper peeks out from the left, right or bottom. The top is hard because it competes with the site's own header. |

## Related work

- **Intent over commands.** Jakob Nielsen calls AI the third UI paradigm: *intent-based outcome specification*. You say what outcome you want, not how to get there. youi keeps the GUI and puts intent next to it. [NN/g](https://www.nngroup.com/articles/ai-paradigm/)
- **Generative UI.** Google Research found that, leaving speed aside, people strongly prefer UIs generated per prompt over plain text answers. youi's sub UIs are a narrow version of this: they are generated inside an existing product. [Blog](https://research.google/blog/generative-ui-a-rich-custom-visual-interactive-user-experience-for-any-prompt/) · [Paper](https://arxiv.org/abs/2604.09577)
- **A2UI.** Google's open format for agents to send UI as declarative JSON, rendered from a client-side catalog of trusted components. It's a natural format for the agent-made pages. [Announcement](https://developers.googleblog.com/introducing-a2ui-an-open-project-for-agent-driven-interfaces/) · [Repo](https://github.com/google/A2UI)
- **AG-UI.** An open, event-based protocol for streaming an agent's text, tool calls and state changes to a frontend. It fits the always-present agent and the click tracking. [Repo](https://github.com/ag-ui-protocol/ag-ui)
- **WebMCP.** A proposed web API for pages to offer agent-specific paths through their own UI. It's in an early experiment in Chrome. [Explainer](https://github.com/webmachinelearning/webmcp)
- **A2A agent card.** A JSON file at `/.well-known/agent-card.json` that describes an agent's skills and endpoints, so a browser can tell whether a site is agentic. [A2A](https://a2a-protocol.org/)
- **Malleable software.** Ink & Switch on tools that users can reshape with little friction. A meta UI over existing sites is one way to get there without rewriting the sites. [Essay](https://www.inkandswitch.com/essay/malleable-software/)

## Status

This is a concept mock. All company names, people and numbers in the demo are made up.
