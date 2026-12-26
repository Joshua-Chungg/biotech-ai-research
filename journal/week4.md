# Week 4 journal: How LLMs actually work (14 to 21 Dec 2026)

Quiz: 10/15. Teach back: 7/10. Milestones: embedding search (Week 3) and gradient descent line fit (Week 4). Project: rNPV calculator for palazestrant.

---

## Mon 14 Dec: neural networks, weights and layers

**Key idea:** each cell of a matrix product is a dot product (row from the left × column from the right). A neural network layer is just `W @ x`: one row of weights per neuron, one output per row.

**What worked:** the shopping analogy (baskets × prices = bills) made matrix multiplication click after I was lost at first.

**What I got wrong:** for the dot product I multiplied every input by every weight. Rule: pair first with first, second with second, then add.

**My explanation of a weight:** in a risk score built from smoking, diet and exercise, each factor gets a weight: how much it pushes the score up or down. Smoking gets a big positive weight, exercise a negative one, and something irrelevant gets zero. In a neural network nobody chooses the weights; the network learns them from data.

---

## Tue 15 Dec: training, loss and overfitting

**Key idea:** the loss is one number for how wrong the model is. The slope says which way to turn each knob, and how hard, to reduce it. Gradient descent repeats `x = x − learning rate × slope`.

**What worked:** the "nudge x, how much does y change" table explained slopes better than the hill analogy.

**What I got wrong:** I said splitting data fixes overfitting. It only detects it. The cures are more varied data, a simpler model, or stopping earlier.

**Best observation:** my Teachable Machine model (mug vs phone) called a bottle of nail polish 93% "phone". It had no "neither" option, so it had to pick one of the two things it knew. High confidence is not the same as being right, which is the same reason a chatbot can confidently invent a citation.

---

## Thu 17 Dec: embeddings and cosine similarity

**Key idea (word for word):** an embedding is a list of numbers that places a word in space so that words with similar meanings sit close together.

**What worked:** my first embedding search. "Which company has a drug for eye cancer?" matched the Immunocore uveal melanoma sentence (0.406) even though no sentence contained the word "eye". It matched on meaning, not keywords.

**What I got wrong:** `1 − (−1)` is 2, not −3. Two minuses make a plus; check the number and the direction agree.

**Embedding Projector surprises:**
1. "Cancer" sits near "diabetes", because they fill the same slots in sentences ("patients with ___", "risk of ___"), not because of any medical link.
2. "Doctor" sits near "degree" and "villain", because one vector blends every meaning of the word (medic, PhD title, fictional characters). Attention fixes this.
3. "King" sits near "iii", "vi" and "vii", because monarchs are named with numerals in text ("Henry VIII").

---

## Fri 18 Dec: transformers and attention

**Key idea:** attention updates each word's vector using the words before it. Each word's query (its question) is dotted with every earlier word's key (what it offers). Softmax turns the scores into shares that add up to 100%, and the word blends in the others' values by those shares.

**My analogy (fixed):** picture every player on the pitch as a word, all scanning each other at the same moment. Each player has a question in mind: a striker asks "who can get the ball into the box?", and each teammate signals what they can offer, like a winger in space. The better a teammate's offer matches the striker's question, the higher the score, so the striker watches the winger far more than the goalkeeper. Those scores are split into shares of the striker's focus that add up to 100%. The striker then adjusts their run using a blend of what they saw, weighted by those shares, while every other player does the same with their own question.

**What I got wrong:** my first version gave attention to the most active players. Attention is about relevance to a specific question, not prominence.

---

## Sat 19 Dec: chain rule, gradient descent milestone, base model to assistant

**Milestone:** gradient descent fitted `y = 2x + 1` from scratch, finding w = 2.0 and b = 1.0. At a learning rate of 0.1 it overshot and exploded (overshooting, not overfitting).

**Chain rule:** like converting pounds to euros to dollars, multiply the rates along the chain. In `dw = 2 × error × x`, the x is there because w is multiplied by x.

**How a chatbot is made:**

| Stage | Data in | What it learns | What comes out |
|---|---|---|---|
| 1. Tokenisation | Internet text | Nothing yet, just preparation | The text as tokens |
| 2. Pretraining | Trillions of tokens | Predict the next token | Base model (internet autocomplete) |
| 3. Supervised fine tuning | Example conversations by labellers | Reply like a helpful assistant | Assistant model |
| 4. RLHF / Constitutional AI | Rankings of answer pairs, by humans or an AI using principles | Write the answers people prefer | Aligned assistant |
| 5. Reasoning RL | Maths and code problems with checkable answers | Working step by step and self checking get rewarded | Reasoning model |

**What I got wrong:** RLHF doesn't check each answer when you chat. It happens during training.

---

## Mon 21 Dec: rNPV project finished, Week 4 quiz 10/15

**Teach back: how a transformer works, for a CRA**

First, the text is chopped into tokens, small chunks of words, and each one is turned into a list of numbers called an embedding. Those numbers work like a postcode: words with similar meanings get addresses close together. Then comes attention: each word looks back at the words before it and scores how relevant each one is to it. So in "on her arm the doctor found a mole", "mole" pays most attention to "arm" and "doctor", and its meaning shifts from the animal to a mark on the skin. This happens again and again across many layers stacked on top of each other, so the meaning gets sharper each time. At the end, the model uses all that to predict the next word, and repeats this one word at a time to write a whole answer.

**Quiz misses to fix:** a negative weight drags the output down (it doesn't make it negative); `2 − (−2)` = 4; rows = outputs; RLHF happens in training; development cost isn't risk adjusted because it's spent either way.

**Lesson about how I learn:** topics drilled on three separate days stuck; topics corrected once didn't.
