# Mood-based reply selection — plan
Use two disjoint sets and a dictionary of tone lists. Count repeated words. Mixed words cancel individually; an overlapping word would add and subtract. Check rules first. For unmatched messages, combine mood_reply(score) with generate_reply using the chosen bigram/trigram setting. The generated part is at most 15 words; the introduction is extra.
