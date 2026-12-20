# mergewarden example

A tiny shop (`cart.py`) and one ticket: orders from 100 get a discount of 10 percent.

An agent works the ticket through [mergewarden](https://mergewarden.de). The request shows what that
looks like: a plan that needs the approval of the role human, acceptance criteria with tests, a review, and a merge that
only the role human can release. The repository is rebuilt for every release of mergewarden, so the history
changes; the request you see belongs to the release named in its description.

`discounted_total(prices)` returns the cart total; a total of 100 or more is reduced by 10 percent,
a smaller total stays unchanged.

Run the tests: `python3 -m unittest -q`
