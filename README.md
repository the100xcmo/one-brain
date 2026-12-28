# One brain

**A shared memory for your marketing team and every AI tool it uses.**

Your AI tools each know a different version of your company. This is a small folder of plain text files that gives them one version: what you sell, how you sound, what you've decided, what you can claim, and what AI may do without asking.

There's nothing to install. It works with any AI tool that can read files.

Want the reasoning first? [Read the playbook](https://the100xcmo.com/playbooks/one-brain/).

> **Keep your copy private.** This template is public. Your filled-in version will hold company information, so put it in a private repository or a shared folder with limited access.

## Start here

1. **Make your own private copy.** On GitHub, choose **Use this template**, then **Private**. Or download the ZIP and put it in a shared folder.
2. **Open the folder in your AI tool** (Claude Code, Codex, Cursor or similar) and say:

   ```text
   Read SETUP.md and interview me.
   ```

3. **Check what it wrote.** Correct anything that sounds wrong. You own the facts, not the tool.

Prefer to do it by hand? Fill in [`brain/facts.md`](brain/facts.md) and [`brain/voice.md`](brain/voice.md) first. Those two do most of the work.

Want to see a finished one? Look in [`example/brain`](example/brain). The company in it is made up.

## What's inside

| File | The question it answers |
|---|---|
| [`facts.md`](brain/facts.md) | What do we sell, who buys it, and why do they choose us? |
| [`voice.md`](brain/voice.md) | How do we sound? |
| [`claims.md`](brain/claims.md) | What can we say in public, and what backs it up? |
| [`approvals.md`](brain/approvals.md) | What can AI do alone, and what needs a person? |
| [`decisions/`](brain/decisions) | What have we decided, and is it still current? |
| [`learnings.md`](brain/learnings.md) | What have we tested, and what happened? |
| [`projects/`](brain/projects) | Where does each piece of work stand? |
| [`inbox.md`](brain/inbox.md) | What's waiting for a person to check? |

[`AGENTS.md`](AGENTS.md) holds the rules every AI tool follows.

## Three rules

1. **Tools suggest, people decide.** New notes go to the inbox. A person moves them into the brain.
2. **Only keep what will still be true next week.**
3. **Leave out anything you wouldn't want shared.** No passwords, salaries or customers' private data.

## The weekly half hour

A brain nobody checks goes out of date, and old notes look just as reliable as new ones. Give one person the job. Each week they:

1. Run the check below, or ask an AI tool to run it.
2. Empty the inbox: move each note to the right file, or delete it.
3. Update any decision that has changed.

```bash
python3 scripts/check.py
```

The check looks for old inbox notes, facts due for a review, claims without a source, and decisions that contradict their own status. It only reads your files and never changes them. It needs Python 3.9 or later and nothing else.

## Use it from your other folders

AI tools read the rules when you open this folder. To use the brain while you work somewhere else, add one line to that tool's own instructions:

```text
Before any marketing work, read AGENTS.md in <full path to this folder> and follow it.
```

## When to use something else

- **You want AI to know how to do marketing jobs,** such as an SEO audit or a pricing page: use Corey Haines's [marketingskills](https://github.com/coreyhaines31/marketingskills). It works well alongside this.
- **You want a brain for the whole company,** including people, meetings and processes: use `company-brain` in his [makerskills](https://github.com/coreyhaines31/makerskills).
- **You work alone with one AI tool:** its built-in memory may be enough.

## Works well with

- [One loop](https://github.com/the100xcmo/one-loop) tests one change at a time and remembers what worked. One brain tells your AI tools what you know. One loop adds what you learn.
- [One check](https://github.com/the100xcmo/one-check) reads the same `claims.md` and catches claims you haven't approved before you publish.
- [One watch](https://github.com/the100xcmo/one-watch) tells you when competitors change something.

These three are early versions.

## Credits

The idea of recording evidence next to each learning comes from marketingskills. The idea of starting small and reviewing weekly is also in company-brain. The files here were written from scratch.

Made by [Jelle van Schaick](https://www.linkedin.com/in/jelle-van-schaick/) for [The 100x CMO](https://the100xcmo.com). Free to use and change under the [MIT licence](LICENSE).
