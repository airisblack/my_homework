e2f = {"dog": "chien", "cat": "chien", "walrus": "morse"}
print(e2f["walrus"])

f2e = {}
for english, french in e2f.items():
	f2e[french] = english
print(f2e["chien"])

print(e2f.keys())

life = {"animal": {"cats":["Henry", "Grumpy", "Licy"], "octopi" :{},"emus": {}}, "plants":{}, "other": {}}

print(life.keys())
print(life["animal"].keys())
print(life["animal"]["cats"])

squares = {number: number**2 for number in range(10) }

print(squares)

odd = set( n for n in range(10) if n %2 == 1)
print(odd)

n = ("optimist", "pissimist", "troll")
m =(" The glass is half full", "The Flass is half empty", "How did you get a glass?")

b = {a:g  for a,g  in zip(n,m)}
print(b)

titles = ["Creature of Habit", "Crewel Fate", "sharks ojn a plane"]
plots = ["a nun turns into a monster", "A haunted yarn shop", "Check your exits"]

movies = { i:l for i,l in zip(titles, plots)}
print(movies)
