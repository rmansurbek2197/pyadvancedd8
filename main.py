class Node:
    def __init__(self, name):
        self.name = name
        self.dependencies = []
        self.executed = False

class Graph:
    def __init__(self):
        self.nodes = {}

    def add_node(self, name):
        self.nodes[name] = Node(name)

    def add_dependency(self, node_name, dependency_name):
        if node_name in self.nodes and dependency_name in self.nodes:
            self.nodes[node_name].dependencies.append(self.nodes[dependency_name])

    def execute(self, node_name):
        if node_name in self.nodes:
            self._execute(self.nodes[node_name])

    def _execute(self, node):
        if not node.executed:
            for dependency in node.dependencies:
                self._execute(dependency)
            node.executed = True
            print(f"Node {node.name} executed")

class Executor:
    def __init__(self, graph):
        self.graph = graph

    def execute(self, node_name):
        self.graph.execute(node_name)

graph = Graph()
graph.add_node("A")
graph.add_node("B")
graph.add_node("C")
graph.add_node("D")
graph.add_dependency("A", "B")
graph.add_dependency("A", "C")
graph.add_dependency("B", "D")
graph.add_dependency("C", "D")
executor = Executor(graph)
executor.execute("A")