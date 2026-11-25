# How Tools Connect (MCP)

## The problem

Before an agent can send an email or search the web, it needs a way to talk to those tools. Every app, website, and service has its own way of working. If an agent wanted to use ten different tools, its creator would have to write ten different custom connectors. That's slow, fragile, and hard to share.

## The solution: MCP

**MCP** stands for **Model Context Protocol**. Think of it like a universal plug.

- Your laptop has many kinds of ports (USB, HDMI, headphone jack). Each port follows a standard, so any device with a matching plug can connect.
- MCP is a standard "port" for AI agents. Any tool that speaks MCP can plug into any agent that speaks MCP. No custom wiring needed.

## The analogy

| Real world | MCP world |
|------------|-----------|
| Wall outlet | Agent (the AI) |
| Lamp, toaster, charger | Tool (email, web search, calendar) |
| Standard plug shape | MCP |
| Electricity | Information and actions |

With MCP, you don't need a different outlet for every appliance. One standard, many devices.

## How it works (plain English)

1. **The agent is the host.** It's the AI that wants to get things done.
2. **The tool is the server.** It offers a specific capability (like "search the web" or "read a file").
3. **MCP is the connection.** It lets the agent ask the tool what it can do, and then ask it to do it.

When an agent connects to an MCP tool, it asks: *"What can you do?"* The tool replies with a list of capabilities. The agent then picks one and says: *"Please do this."*

## A concrete example

You have a local MCP server that can read files on your computer. You tell your agent:

> "Summarize the notes in my Meetings folder."

The agent:

1. Connects to the MCP file tool.
2. Asks what it can do → it can list files and read files.
3. Lists the files in your Meetings folder.
4. Reads the most recent meeting notes.
5. Summarizes them and sends the summary back to you.

All of this happens through MCP — the agent doesn't need special code just for your file system.

## Where MCP tools live

MCP tools can run:

- **Locally** on your own computer (best for privacy — your data never leaves your machine)
- **Remotely** on a server (convenient, but your data goes over the internet)

For beginners, we recommend starting local. It's private, free, and you stay in control.

## MCP vs. APIs

You might hear about "APIs" (Application Programming Interfaces). APIs are how programs talk to each other in general. MCP is specifically designed for AI agents to discover and use tools safely. You can think of MCP as an API *for AI agents*.

## Safety first

Because agents can take actions, MCP connections should be treated with care:

- Only connect tools you trust.
- Review what an agent plans to do before it acts, especially with email, money, or files.
- Local tools keep your data on your machine — a good default for sensitive stuff.

## Next step

Now that you know how tools connect, let's run your first local agent. Read [Your first local agent](your-first-local-agent.md).

---

Credit: Asdale Dynamics, LLC. License: MIT. Copyright (c) 2026 Asdale Dynamics, LLC.
