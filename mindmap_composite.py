import os
# Define the Composite class
# step 1: open and start defining class
class MindMapComposite:
    def __init__(self, name, shapes):
        self.name = name
        self.shapes = shapes
        self.children = []
# step 2:
    def add(self, child):
        self.children.append(child)

    def remove(self, child):
        self.children.remove(child)
# step 5:
    def get_shapes_representation(self):
        shapes = {
            "circle": "(({}))",
            "oval": "({})",
            "square": "[{}]",
            "cloud": "){}(",
            "hexagon": "{{{{{}}}}}",
            "bang": ")){}(("
        }
        return shapes.get(self.shapes, '{}')
# step 4:
    def display(self, indent=0):
        if indent == 0:
            print('mindmap'+os.linesep+' root', end='')
            print(' ' * indent + str(self))
            indent += 2
        else:
            print(' ' * indent + str(self))

        for child in self.children:
            child.display(indent + 2)
# step 3:
    def __str__(self):
        return self.get_shapes_representation().format(self.name)