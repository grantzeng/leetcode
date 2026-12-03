# Tools for solving algorithm problems by hand

> General know-how things I've observed myself thinking about when trying to solve an algorithmic problem. Sometimes, I feel like I only have a teaspoon in the drawer. This is a list of all the other tools I've come across. 


### Teaspoons

Designing loop invariants, maintaining loop invariants
- Classic problem is looking at binary search and how tricky it is to actually get right.

Trace your code on a small example 
- (I _know_ you don't like doing this and wish for some theoretical hammer to crack a problem but this is _useful_)
- You want examples that are **simple, yet characteristic** i.e. on some input space, you have some representative inputs of the equivalance classes of inputs. 
- Everyone hates thinking about edge cases. (My mind tends to want to define them out of existence in the first place)

If it's an array, can you solve it in a single pass?


### Hammers 
> Basically this is the algorithm design patterns from 3121

Try a greedy algorithm first, try the dumbest algorithm you can think of

If's dynamic programming: `SRTBOT` 
- Typically I find myself having to design the top-down program first, before getting the faster bottom up (faster bottom up is just solving the problems in topological sorted order on the dependency graph of subproblems)



### Data structure tricks
If you have a frequency table use either `collections.Counter` or if only 26 letters, you can just use an array of size 26 (so it's `O(1)` in size)