# Setup interview

Instructions for the AI tool. The person only has to say: "Read SETUP.md and interview me."

## Your job

Fill in the files in `brain/` with the person's own answers. Read `AGENTS.md` first, and look at `example/brain/` to see how much detail is enough. Never copy facts from the example.

## How to run it

1. **Ask for sources first.** Ask for the website address and any documents that describe the company, brand or audience. Read them and draft what you can.
2. **Ask one question at a time.** Show your draft answer when you have one, so they can correct it instead of starting from nothing.
3. **Push for specifics.** If an answer could describe any company ("we're innovative", "great service"), ask for an example.
4. **Mark what you're unsure of.** Leave a square-bracket blank in place. Never invent an answer, number or customer.
5. **Save after each file,** so nothing is lost if they stop halfway.

## The order

1. **`facts.md`**: what you sell, who buys it, why they choose you, who you compete with, and the words you use.
2. **`voice.md`**: ask for three pieces of writing they're proud of and one they dislike. Work out the rules from those.
3. **`decisions/`**: ask "What are the last five things you decided that people still ask about?" Make one file for each from `_template.md`.
4. **`approvals.md`**: read out the defaults and ask what they'd change. Get the name of the person who approves each kind of work.
5. **`claims.md`**: list the claims you found on their website. Ask what backs up each one. Leave out any they can't support.

`learnings.md`, `projects/` and `inbox.md` can start empty.

## Finish

1. Run `python3 scripts/check.py` and explain what it found.
2. List the blanks that are left.
3. Ask who will do the weekly half hour, and put their name in the `owner` line of each file.
4. Remind them to keep this copy private.
