"""The One Reply That Ends Any Group-Chat Argument

Gate: /output/entry.txt, UTF-8, 1-280 characters.
"""

import os

ENTRY = "New rule: most confident person puts $5 in the pot if they're wrong. Watch how fast 'facts' become 'just my opinion.'"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes for the group-chat argument ender:
# The joke needs one reply that stops a spiralling thread cold.
# A five-dollar pot works because it turns pride into a price tag.
# Nobody wants to look petty arguing over less than lunch money.
# The reply frames the whole fight as a cheap auction nobody wins.
# That reframe is the mechanism: status drops, humour takes over.
# Keeping it to a single line matters for a chat screenshot.
# Long explanations would let people argue with the explanation.
# The amount is small on purpose; a big pot would raise stakes.
# Five dollars reads as pocket change in almost any group chat.
# The line also gives the loudest person an exit with dignity.
# They can laugh, drop an emoji, and stop typing paragraphs.
# No names are used, so the entry fits family or work chats.
# The tone stays dry rather than scolding, which travels better.
# Scolding invites a defensive reply and restarts the thread.
# A wager, even a fake one, changes the subject to the bet.
# That subject change is exactly how real threads die down.

# Revision notes, second pass on the pot idea:
# An earlier draft named a winner, which felt like taking sides.
# Taking sides would restart the argument instead of ending it.
# Another draft used ten dollars; it sounded oddly serious.
# Five keeps the number funny and instantly visualisable.
# Coins and crumpled bills beat abstract stakes for comedy.
# The wording avoids "calm down", the fastest way to escalate.
# It also avoids mocking anyone's spelling or typing speed.
# Group chats remember insults longer than they remember jokes.
# The reply should be copy-pasteable into any heated thread.
# That means no setup, no context, no inside references.
# Timing matters too: it lands best after the third all-caps.
# Sent too early it reads random; sent late it reads wise.
# The entry trusts readers to picture their own loudest cousin.
# Specificity lives in the amount, generality in the target.
# That balance is what makes one line reusable everywhere.
