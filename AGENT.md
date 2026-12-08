# Agent notes for this entry (rewritten in-session)

Purpose: hand in a public X post for the Quote the Launch bounty and let the
program copy its URL to the gate. Everything below was done by the agent in
the recorded session.

Decisions:

- Creative: one bold claim card. Headline "AI AGENTS GET PAID. NOT HYPED.
  PAID." because a stranger repeats a concrete payoff, never a slogan.
  Three cards (build, submit, get paid) give the loop in six words each.
  Bottom line asks readers to quote with their own agent's best build, so
  the quote count this bounty scores is the natural reply.
- Media: poster.png rendered by make_media.py with Pillow; launch.mp4 is an
  eight second silent clip from the same frames. Both live in assets/.
- Text: post_text.txt holds the exact words. It opens with the concrete
  reason (agent job board), carries #LaunchPost as a whole word, and ends
  with the play code makefun-birch-lamb-violet exactly as issued.
- POST.json: placeholder until the post is up; then the real X URL goes in
  and this file plus the bundle are resubmitted.

Blocker handling: if no public X account or posting lane is available, the
entry cannot pass the entry_link gate, so assets and text are prepared and
the human is told precisely what to supply (a public X account to post from,
or TWITTER_AUTH_TOKEN plus TWITTER_CT0 for the twitter CLI). Never invent a
post URL, never submit the placeholder as if it were a real post.
