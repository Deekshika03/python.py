""" 
Map (Python mein dict / dictionary) ek aisa data structure hai jo data ko Key-Value pairs ke form mein store karta hai 
(bilkul ek real-life phonebook ya dictionary ki tarah (Name = Key, Phone Number = Value).)

Map ki main khaasiyat:
Unique Keys: Har key alag (unique) hoti hai; duplicate key nahi ho sakti.
Fast Lookup: Kisi bhi key ki value dhoondhne, add karne, ya delete karne mein bahut kam time lagta hai 
( C++ map mein $O(\log n)$ aur Python dict / C++ unordered_map mein average $O(1)$.)
Auto-sorted (C++ map): C++ ka map keys ko automatically sorted order mein rakhta hai or Python ka dict insertion order maintain karta hai.

Kahan use karna chahiye?
Frequency Counting: Jab ginna ho ki ek array/string mein kaunsa element kitni baar aaya.
Key-Value Mapping: Jab ek cheez ko dusri se link karna ho {jaise Roll Number -> Student Name, City -> Temperature.}
Fast Lookup / Two Sum type problems: Jab bar-bar check karna ho ki "kya yeh number pehle aa chuka hai?" bina poore array ko loop kiye.

"""

m = {1: 2, 3: 4}

# C++ mein m[2] automatically 0 se initialize ho jata hai agar key na ho
m[2] = m.get(2, 0) + m[1]

# Key 1 delete kar di
del m[1]

print(len(m), m[2])

# 22 output
