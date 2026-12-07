# `leetcode`

_Objective_: to solve the Neetcode 150 as drills for algorithmic problem solving for interviews, and for when I do COMP3821 and possibly get involved with competitive programming; and coding/reasoning skills I need for doing systems programming. 

(I have to say, in 2026 this seems rather quaint and old-fashioned to code by hand but I think even if I _were_ to get a LLM to generate code, I'd still need some way of quickly tellng if it was wrong, right? )

Main skills I am trying to drill 
1. Knowhow + heuristics of coming up with something that _might_ work. 
2. Can you prove your algorithm's correctness? 
3. (Eventually we need to move on to knowing about C++/implementation on hardware, but this is a separate issue, so I am just doing things in Python)

We'll come back to the original list. 

(See also separate document for recurring list of cutlery I find myself thinking about when solving these problems)

# Week 1: Sliding window 

| Problem | How to solve it | How to prove it | Timing | 
| --- | --- | --- | --- |
| `https://leetcode.com/problems/longest-repeating-character-replacement/description/`| Greedily try to extend the window to `s[i:j+1]`, without violating the invariant on it. <br><br>If adding `s[j]`, then the naive greedy solution is just to keep evicting at `i` until the invariant is recovered. <br><br> The invariant is that the window only requires $\leq k$ replacements. (EDIT: this is not greedy, you are bruteforcing endpoints) | `TODO: It's not apparent to me why this works` | ? |
|https://leetcode.com/problems/permutation-in-string/description/| Test every window end point. $O(1)$ hashtable trick with a `[0] * 26` array and using `ord()`||First pass incorrect algorithm: ~50mins (ran into indexing issues)| 


### General comments 
~~I think some of this is actually a greedy algorithm.~~ It's not really greedy. What you're often doing is bruteforcing every possible window end, so this turns out to be $O(n)$ because there are $n$ end points. (Oddly enough this is actually how the proofs of correctness work)


You'll probably want to think about invariants you maintain on the window. 