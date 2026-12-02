class MindMapLeaf:
    # step 1: Write the __init__ method
    # - Define an __init__ method that takes two parameters: name and shape.
    # - Assign these parameters to the instance variables self.name and self.shape.
    def __init__(self, name, shape):
        self.name = name
        self.shape = shape
    # step 4: Write the get_shape_representation method
    def get_shapes_representation(self):
        shapes = {
            "circle": "(({}))",
            "oval": "({})",
            "square": "[{}]",
            "cloud": "){}(",
            "hexagon": "{{{{{}}}}}",
            "bang": ")){}(("
        }
        return shapes.get(self.shape, '{}')
    # step 3: Write display method
    def display(self, indent=0):
        print(' ' * indent + str(self))
    # step 2: Write __str__ method
    def __str__(self):
        return self.get_shapes_representation().format(self.name)

