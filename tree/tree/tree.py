from nltk.tree import Tree

t = Tree('A', [
    Tree('B', [
        Tree('E', []),
        Tree('F', [])
    ]),
    Tree('C', []),
    Tree('D', [])
])

t.draw()