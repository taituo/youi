# youi

Concepting chats and UIs as one thing.

**Demo:** https://taituo.github.io/youi/ (`docs/index.html`: one file, no build step)

## The idea

A chat app with a sidebar like ChatGPT, Claude or Grok, where some of the threads are real UIs.

- **Any website can be a thread.** The demo has three typical kinds of site: a SaaS portal (Halla), an official city services site (Kaarna) and a web shop (Norrvik). Each keeps its own look.
- **More than one assistant.** Your own agent sees every thread. Each site also has its own helper that only knows that site. Both show in the bubble as avatars, and you choose which one you're talking to.
- **A helper opens each page.** Like the old Office paperclip, but quieter: one short tip with at most one action. It shrinks to its avatar when you close it.
- **Agent notes on pages.** Your agent pins small numbered notes where they matter, such as "card failed 3 times" on an invoice. You can turn them off.
- **The bubble.** Your agent lives in a small floating bubble and tracks what you click. Only the last three lines show, and older lines fade out.
- **Navigation joins.** Moving around a site stays in one thread, so the app doesn't turn into another browser full of tabs. A page where you have typed something doesn't join: it's kept as its own thread.
- **A chat can turn into a UI.** "Open as UI →" turns the chat into a UI view in the same thread, and the chat stays as a small strip on top. A page the agent makes looks like the rest of the site, but the agent knows what is on it, so clicks there go to the agent.
- **Close and look back.** Any thread except the site can be closed. Closed threads go to History, where you can reopen them. The agent bubble also keeps its full log under History.
- **Reminders come from chats, not clocks.** A reminder opens the right page with what the agent already knew filled in, and you finish it.
- **Small tools.** Send a screenshot to the agent, double-click anything to ask about it, or fold the menu into a pill.

## Related work

- **Intent over commands.** Jakob Nielsen calls AI the third UI paradigm: *intent-based outcome specification*. You say what outcome you want, not how to get there. youi keeps the GUI and puts intent next to it. [NN/g](https://www.nngroup.com/articles/ai-paradigm/)
- **Generative UI.** Google Research found that, leaving speed aside, people strongly prefer UIs generated per prompt over plain text answers. youi's sub UIs are a narrow version of this: they are generated inside an existing product. [Blog](https://research.google/blog/generative-ui-a-rich-custom-visual-interactive-user-experience-for-any-prompt/) · [Paper](https://arxiv.org/abs/2604.09577)
- **A2UI.** Google's open format for agents to send UI as declarative JSON, rendered from a client-side catalog of trusted components. It's a natural format for the agent-made pages. [Announcement](https://developers.googleblog.com/introducing-a2ui-an-open-project-for-agent-driven-interfaces/) · [Repo](https://github.com/google/A2UI)
- **AG-UI.** An open, event-based protocol for streaming an agent's text, tool calls and state changes to a frontend. It fits the always-present agent and the click tracking. [Repo](https://github.com/ag-ui-protocol/ag-ui)
- **Malleable software.** Ink & Switch on tools that users can reshape with little friction. A meta UI over existing sites is one way to get there without rewriting the sites. [Essay](https://www.inkandswitch.com/essay/malleable-software/)

## Status

This is a concept mock. All company names, people and numbers in the demo are made up.
